# comfyui-voxcpm2-offline

Offline-ready, memory-guarded ComfyUI custom node pack (`ComfyUI-VoxCPM2`) prepared for air-gapped deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats (`0` call sites) via ComfyUI `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM checks.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced `local_files_only=True` on `5` HuggingFace loader/download call(s) (overridable via `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Public sanitization**: 公开化元数据脱敏.
- **Built-in offline fallbacks**: none required.

## 离线模型配置

- **VoxCPM**：把模型配置、词表和权重放入 ComfyUI 的 `models/tts/VoxCPM/<模型名>`。命令行可用 `--model-path` 指定完整模型目录。
- **ZipEnhancer**：开启节点参数 `enable_denoiser` 后，需要在镜像中预装 `modelscope` 的音频依赖，并将 `iic/speech_zipenhancer_ans_multiloss_16k_base` 的完整快照放入 `models/denoiser/zipenhancer`。也可用 `ZIPENHANCER_MODEL_PATH` 或 `--zipenhancer-path` 指定本地目录，其中应包含 `configuration.json` 和权重。
- **SenseVoiceSmall**：开启 `enable_asr` 且没有填写 `prompt_text` 时，需要在镜像中预装 `funasr` 并准备 `models/audio_encoders/SenseVoiceSmall/` 中的模型文件。

仓库默认从本地加载模型。需要联网准备缓存时显式设置 `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`。CLI 的 `--local-files-only` 会强制保持离线。
