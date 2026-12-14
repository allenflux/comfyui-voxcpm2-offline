# ComfyUI-VoxCPM2 · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VoxCPM TTS](#node-1) | `VoxCPM2_TTS` | 13 / 0 | `AUDIO` |
| [VoxCPM Voice Clone](#node-2) | `VoxCPM2_Clone` | 19 / 0 | `AUDIO` |
| [VoxCPM2 Dataset Maker](#node-3) | `VoxCPM2_DatasetMaker` | 2 / 0 | `STRING` |
| [VoxCPM2 LoRA Trainer](#node-4) | `VoxCPM2_LoraTrainer` | 7 / 0 | `STRING` |
| [VoxCPM2 Train Config](#node-5) | `VoxCPM2_TrainConfig` | 12 / 0 | `*` |

<a name="node-1"></a>

### VoxCPM TTS

工作流标识 `VoxCPM2_TTS`　·　菜单 `audio/tts`

```mermaid
flowchart LR
    N["VoxCPM TTS"]
    A["cfg_value · FLOAT<br/>device · COMBO<br/>dtype · COMBO<br/>force_offload · BOOLEAN<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["Generated Audio · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cfg_value` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `inference_timesteps` | `INT` | 1 ～ 100 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `max_tokens` | `INT` | 64 ～ 8192 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `normalize_text` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `torch_compile` | `BOOLEAN` | 布尔值 |
| 必填 | `voice_description` | `STRING` | 文本 |
| 输出 1 | `Generated Audio` | `AUDIO` | 音频 |

<a name="node-2"></a>

### VoxCPM Voice Clone

工作流标识 `VoxCPM2_Clone`　·　菜单 `audio/tts`

```mermaid
flowchart LR
    N["VoxCPM Voice Clone"]
    A["cfg_value · FLOAT<br/>device · COMBO<br/>dtype · COMBO<br/>enable_asr · BOOLEAN<br/>另有 15 项"] -->|必填| N
    N -->|输出| Z["Cloned Audio · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cfg_value` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable_asr` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_denoiser` | `BOOLEAN` | 布尔值 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `inference_timesteps` | `INT` | 1 ～ 100 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `max_tokens` | `INT` | 64 ～ 8192 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `normalize_text` | `BOOLEAN` | 布尔值 |
| 必填 | `prompt_text` | `STRING` | 文本 |
| 必填 | `reference_audio` | `AUDIO` | 音频 |
| 必填 | `retry_max_attempts` | `INT` | 0 ～ 10 |
| 必填 | `retry_threshold` | `FLOAT` | 2.0 ～ 20.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `torch_compile` | `BOOLEAN` | 布尔值 |
| 必填 | `voice_description` | `STRING` | 文本 |
| 输出 1 | `Cloned Audio` | `AUDIO` | 音频 |

<a name="node-3"></a>

### VoxCPM2 Dataset Maker

工作流标识 `VoxCPM2_DatasetMaker`　·　菜单 `audio/tts/training`

```mermaid
flowchart LR
    N["VoxCPM2 Dataset Maker"]
    A["audio_directory · STRING<br/>output_filename · STRING"] -->|必填| N
    N -->|输出| Z["Dataset Path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_directory` | `STRING` | 文本 |
| 必填 | `output_filename` | `STRING` | 文本 |
| 输出 1 | `Dataset Path` | `STRING` | 文本 |

<a name="node-4"></a>

### VoxCPM2 LoRA Trainer

工作流标识 `VoxCPM2_LoraTrainer`　·　菜单 `audio/tts/training`

```mermaid
flowchart LR
    N["VoxCPM2 LoRA Trainer"]
    A["base_model_name · COMBO<br/>dataset_path · STRING<br/>max_steps · INT<br/>num_workers · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["LoRA Output Path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model_name` | `COMBO` | 下拉选项 |
| 必填 | `dataset_path` | `STRING` | 文本 |
| 必填 | `max_steps` | `INT` | 100 ～ 100000 |
| 必填 | `num_workers` | `INT` | 0 ～ 8 |
| 必填 | `output_name` | `STRING` | 文本 |
| 必填 | `save_every_steps` | `INT` | 50 ～ 5000 |
| 必填 | `train_config` | `*` | 通配类型 |
| 输出 1 | `LoRA Output Path` | `STRING` | 文本 |

<a name="node-5"></a>

### VoxCPM2 Train Config

工作流标识 `VoxCPM2_TrainConfig`　·　菜单 `audio/tts/training`

```mermaid
flowchart LR
    N["VoxCPM2 Train Config"]
    A["enable_dit_lora · BOOLEAN<br/>enable_lm_lora · BOOLEAN<br/>enable_proj_lora · BOOLEAN<br/>grad_accum_steps · INT<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["Train Config · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enable_dit_lora` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_lm_lora` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_proj_lora` | `BOOLEAN` | 布尔值 |
| 必填 | `grad_accum_steps` | `INT` | 1 ～ 64 |
| 必填 | `learning_rate` | `FLOAT` | 1e-06 ～ 0.01 |
| 必填 | `lora_alpha` | `INT` | 1 ～ 128 |
| 必填 | `lora_dropout` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `lora_rank` | `INT` | 4 ～ 128 |
| 必填 | `max_batch_tokens` | `INT` | 1024 ～ 32768 |
| 必填 | `sample_rate` | `INT` | 16000 ～ 48000 |
| 必填 | `warmup_steps` | `INT` | 0 ～ 1000 |
| 必填 | `weight_decay` | `FLOAT` | 0.0 ～ 0.1 |
| 输出 1 | `Train Config` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)
