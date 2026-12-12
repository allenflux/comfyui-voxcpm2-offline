"""Load the optional ZipEnhancer denoiser from local ModelScope files."""

import os
import tempfile
from pathlib import Path
from typing import Optional

import torchaudio
from modelscope.pipelines import pipeline
from modelscope.utils.constant import Tasks


_DEFAULT_MODEL_ID = "iic/speech_zipenhancer_ans_multiloss_16k_base"


def _resolve_denoiser_path(model_path: str = None, *, local_files_only: bool = False) -> str:
    """Find an extracted model before considering an explicit online download."""
    configured = model_path or os.environ.get("ZIPENHANCER_MODEL_PATH")
    if configured:
        direct = Path(configured).expanduser()
        if (direct / "configuration.json").is_file():
            return str(direct.resolve())
        if direct.is_absolute() or direct.exists() or os.fspath(configured).startswith(("./", "../")):
            raise FileNotFoundError(
                f"[VoxCPM2] 降噪模型目录 `{direct}` 缺少 ModelScope 配置 `configuration.json`。"
                "请将 `ZIPENHANCER_MODEL_PATH`（CLI `--zipenhancer-path`）设为完整模型目录。"
            )

    model_id = os.fspath(configured) if configured else _DEFAULT_MODEL_ID
    try:
        import folder_paths
    except ImportError:
        denoiser_dir = Path.home() / ".cache" / "voxcpm" / "denoiser" / "zipenhancer"
    else:
        denoiser_dir = Path(folder_paths.models_dir) / "denoiser" / "zipenhancer"

    model_cache = Path(os.environ.get("MODELSCOPE_CACHE") or Path.home() / ".cache" / "modelscope" / "hub").expanduser()
    model_folder = model_id.split("/")[-1]
    candidates = [denoiser_dir / model_id, denoiser_dir / model_folder,
                  model_cache / "models" / model_id, model_cache / model_id]
    if model_id == _DEFAULT_MODEL_ID:
        candidates.insert(0, denoiser_dir)
    for candidate in candidates:
        if (candidate / "configuration.json").is_file():
            return str(candidate.resolve())

    if not local_files_only and os.environ.get("COMFYUI_OFFLINE_ALLOW_DOWNLOAD") == "1":
        from modelscope.hub.snapshot_download import snapshot_download

        downloaded = Path(snapshot_download(model_id=model_id, cache_dir=str(denoiser_dir)))
        if (downloaded / "configuration.json").is_file():
            return str(downloaded.resolve())

    raise FileNotFoundError(
        f"[VoxCPM2] 已开启 `enable_denoiser`，但找不到 `{model_id}` 的本地模型文件。"
        f"请将包含 `configuration.json` 及权重的完整目录放在 `{denoiser_dir}`，"
        "或设置 `ZIPENHANCER_MODEL_PATH` 指向该目录（例如 `/models/denoiser/zipenhancer`）。"
    )


class ZipEnhancer:
    """ZipEnhancer Audio Denoising Enhancer"""

    def __init__(self, model_path: str = None, *, local_files_only: bool = False):
        self.model_path = _resolve_denoiser_path(model_path, local_files_only=local_files_only)
        try:
            self._pipeline = pipeline(Tasks.acoustic_noise_suppression, model=self.model_path)
        except FileNotFoundError as exc:
            raise FileNotFoundError(
                f"[VoxCPM2] 无法在 `{self.model_path}` 加载 ZipEnhancer。请补齐模型配置和权重，"
                "或将 `ZIPENHANCER_MODEL_PATH` 指向完整的模型目录。"
            ) from exc

    def _normalize_loudness(self, wav_path: str):
        """
        Audio loudness normalization
        
        Args:
            wav_path: Audio file path
        """
        audio, sr = torchaudio.load(wav_path)
        loudness = torchaudio.functional.loudness(audio, sr)
        normalized_audio = torchaudio.functional.gain(audio, -20-loudness)
        torchaudio.save(wav_path, normalized_audio, sr)
    
    def enhance(self, input_path: str, output_path: Optional[str] = None, 
                normalize_loudness: bool = True) -> str:
        """
        Audio denoising enhancement
        Args:
            input_path: Input audio file path
            output_path: Output audio file path (optional, creates temp file by default)
            normalize_loudness: Whether to perform loudness normalization
        Returns:
            str: Output audio file path
        Raises:
            RuntimeError: If pipeline is not initialized or processing fails
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input audio file does not exist: {input_path}")
        # Create temporary file if no output path is specified
        if output_path is None:
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                output_path = tmp_file.name
        try:
            # Perform denoising processing
            self._pipeline(input_path, output_path=output_path)
            # Loudness normalization
            if normalize_loudness:
                self._normalize_loudness(output_path)
            return output_path
        except Exception as e:
            # Clean up possibly created temporary files
            if output_path and os.path.exists(output_path):
                try:
                    os.unlink(output_path)
                except OSError:
                    pass
            raise RuntimeError(f"Audio denoising processing failed: {e}")
