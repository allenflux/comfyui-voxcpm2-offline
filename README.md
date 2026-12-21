# VoxCPM2

简体中文 · [English](README.en.md)

## 简介

VoxCPM2 支持文字转语音和参考音频驱动的音色克隆。

**主要功能**

- 通过 `voice_description` 描述目标音色
- 用 `reference_audio` 提供声音样本，复现参考音色
- 支持准备语音数据集和训练 LoRA

<a name="catalog"></a>

[查看全部 5 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>按音色描述合成旁白</summary>

用一段文字描述音色，再输入台词合成语音。也可以提供参考录音来匹配音色，或将多条样本整理成数据集，用于训练定制语音模型。

相关节点　[VoxCPM TTS](docs-cn/ports-01.md#node-1)

![按音色描述合成旁白](docs-cn/art/workflow.svg)

![VoxCPM TTS 接线图](docs-cn/art/node-001.svg)

</details>

<details>
<summary>配置音频微调参数</summary>

为语言模型和扩散模型启用 LoRA，设置 `0.0001` 的学习率与 `100` 步预热。

示例节点　[VoxCPM2 Train Config](docs-cn/ports-01.md#node-5)

![配置音频微调参数](docs-cn/art/node-005.svg)

</details>

<details>
<summary>对比文本配音与参考音频克隆</summary>

![对比文本配音与参考音频克隆](example_workflows/VoxCPM2-example.png)

</details>

## ComfyUI 工作流

[配置音频微调参数 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/107-audio-training-config.json)

预览文本应包含 `"lora_rank": 12`。

[对比文本配音与参考音频克隆 · JSON](example_workflows/VoxCPM2-example.json)

## 离线包的模型管理 · 0.3.8

VoxCPM2_Clone 使用 ComfyUI 的模型管理接口。成功时遵循 force_offload，取消、校验或 LoRA 加载失败时清理临时 WAV 和本次已申请的模型。

离线包可直接读取 16 位 PCM 参考音频。缺少 librosa 时使用 SciPy 重采样，结果可能与 soxr 有细微差异。验证范围包括真实模型装卸，未执行声音克隆。

[PR #1](https://github.com/allenflux/comfyui-voxcpm2-offline/pull/1)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-voxcpm2-offline@0.3.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `VoxCPM TTS`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.49.0。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
