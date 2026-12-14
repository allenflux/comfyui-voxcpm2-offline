<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="VoxCPM2 · 参考样本音色，将文字合成为语音"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/107-audio-training-config.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

VoxCPM2 支持文字转语音和参考音频驱动的音色克隆。需要定制声音时，可以从样本制作、训练配置一路接到 LoRA 训练。

## 使用示例

![输入待朗读文本 → 描述目标音色 → 设置推理步数 → 合成并试听语音](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **0.3.7**　·　**5** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-voxcpm2-offline@0.3.7 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **VoxCPM TTS**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VoxCPM TTS](docs-cn/ports-01.md#node-1) | `VoxCPM2_TTS` | 13 / 0 | `AUDIO` |
| [VoxCPM Voice Clone](docs-cn/ports-01.md#node-2) | `VoxCPM2_Clone` | 19 / 0 | `AUDIO` |
| [VoxCPM2 Dataset Maker](docs-cn/ports-01.md#node-3) | `VoxCPM2_DatasetMaker` | 2 / 0 | `STRING` |
| [VoxCPM2 LoRA Trainer](docs-cn/ports-01.md#node-4) | `VoxCPM2_LoraTrainer` | 7 / 0 | `STRING` |
| [VoxCPM2 Train Config](docs-cn/ports-01.md#node-5) | `VoxCPM2_TrainConfig` | 12 / 0 | `*` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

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


</details>
