"""Run with ComfyUI on PYTHONPATH. No model weights or downloads required."""
import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import numpy as np
import torch
from comfy import model_management as mm
from comfy.model_patcher import ModelPatcher


ROOT = Path(__file__).resolve().parents[1]


def package(name, path):
    module = ModuleType(name)
    module.__path__ = [str(path)]
    return module


class CloneTest(unittest.TestCase):
    def setUp(self):
        # Isolate the V3 node from UI, training, codecs and checkpoint files.
        api = SimpleNamespace(
            ComfyExtension=object,
            io=SimpleNamespace(ComfyNode=object, Schema=object, NodeOutput=lambda audio, **kw: audio),
            ui=SimpleNamespace(PreviewAudio=Mock()),
        )
        imports = patch.dict(sys.modules, {
            "_vox": package("_vox", ROOT),
            "_vox.modules": package("_vox.modules", ROOT / "modules"),
            "_vox.voxcpm2_train_nodes": Mock(),
            "torchaudio": ModuleType("torchaudio"),
            "comfy_api.latest": api,
        })
        imports.start()
        self.addCleanup(imports.stop)
        n = self.nodes = importlib.import_module("_vox.voxcpm2_nodes")
        loader = importlib.import_module("_vox.modules.loader")
        self.model = SimpleNamespace(
            tts_model=torch.nn.Linear(2, 2), _is_v2=True,
            set_lora_enabled=Mock(), generate=Mock(return_value=np.zeros(12)),
        )
        self.model.tts_model.sample_rate = 24000
        self.load = loader.load_model = Mock(return_value=self.model)
        self.save_wav = n._save_audio_to_temp
        n._save_audio_to_temp = Mock(return_value="synthetic.wav")
        n._remove_temp = Mock()
        n._validate_reference_audio_duration = Mock()
        self.clone = n.VoxCPM2CloneNode.execute
        self.kwargs = dict(
            model_name="VoxCPM2", lora_name="None", device="cuda", text="test",
            cfg_value=1, inference_timesteps=1, max_tokens=100, normalize_text=False,
            enable_denoiser=False, seed=42, enable_asr=False, retry_max_attempts=0,
            retry_threshold=2, torch_compile=False,
            reference_audio={"waveform": torch.zeros(1, 1, 4), "sample_rate": 24000},
        )
        self.before = mm.loaded_models()

    def test_explicit_cpu_never_registers_an_accelerator_model(self):
        self.kwargs["device"] = "cpu"
        self.clone(**self.kwargs, force_offload=True)
        self.assertEqual(mm.loaded_models(), self.before)
        self.assertFalse(self.nodes.VOXCPM_PATCHER_CACHE)

    def test_interrupted_write_removes_partial_file(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder, patch.object(tempfile, "tempdir", folder):
            with patch.object(self.nodes.torchaudio, "save", create=True, side_effect=KeyboardInterrupt):
                with self.assertRaises(KeyboardInterrupt):
                    self.save_wav(torch.zeros(1, 1, 1600), 16000)
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_lora_failure_does_not_preserve_cache(self):
        self.kwargs["lora_name"] = "missing"
        with patch.object(self.nodes.folder_paths, "get_full_path", return_value=None):
            with self.assertRaises(FileNotFoundError):
                self.clone(**self.kwargs, force_offload=False)
        self.assertFalse(self.nodes.VOXCPM_PATCHER_CACHE)
        self.nodes._remove_temp.assert_called_once_with("synthetic.wav")
        self.assertEqual(mm.loaded_models(), self.before)

    def test_auto_reuse_then_force(self):
        for _ in range(2):
            result = self.clone(**self.kwargs, force_offload=False)
            self.assertEqual(result["waveform"].device.type, "cpu")
            extra = int(mm.get_torch_device().type != "cpu")
            self.assertEqual(len(mm.loaded_models()), len(self.before) + extra)
        self.clone(**self.kwargs, force_offload=True)
        self.load.assert_called_once()
        self.assertEqual(mm.loaded_models(), self.before)
        self.assertFalse(self.nodes.VOXCPM_PATCHER_CACHE)

    def test_cancel_and_retry(self):
        self.model.generate.side_effect = KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.clone(**self.kwargs, force_offload=False)
        self.assertEqual(mm.loaded_models(), self.before)
        self.assertFalse(self.nodes.VOXCPM_PATCHER_CACHE)
        self.nodes._remove_temp.assert_called_once_with("synthetic.wav")
        self.model.generate.side_effect = None
        self.clone(**self.kwargs, force_offload=True)
        self.assertEqual(mm.loaded_models(), self.before)

    def test_bad_audio_and_failed_load(self):
        self.nodes._validate_reference_audio_duration.side_effect = ValueError("length")
        with self.assertRaisesRegex(ValueError, "length"):
            self.clone(**self.kwargs, force_offload=False)
        self.nodes._validate_reference_audio_duration.side_effect = None
        self.load.side_effect = RuntimeError("load failed")
        with self.assertRaisesRegex(RuntimeError, "load failed"):
            self.clone(**self.kwargs, force_offload=True)
        self.assertEqual(self.nodes._remove_temp.call_count, 2)
        self.assertEqual(mm.loaded_models(), self.before)
        self.assertFalse(self.nodes.VOXCPM_PATCHER_CACHE)

    def test_core_eviction_and_reload(self):
        self.clone(**self.kwargs, force_offload=False)
        patcher, = self.nodes.VOXCPM_PATCHER_CACHE.values()
        self.assertIsInstance(patcher, ModelPatcher)
        if patcher.load_device.type == "cpu":
            patcher.force_unload()
        else:
            mm.unload_model_and_clones(patcher)
        self.assertFalse(patcher.is_loaded)
        self.clone(**self.kwargs, force_offload=True)
        self.assertEqual(self.load.call_count, 2)
        self.assertEqual(mm.loaded_models(), self.before)


if __name__ == "__main__":
    unittest.main()
