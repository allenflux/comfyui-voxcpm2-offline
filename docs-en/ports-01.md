# VoxCPM2 · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VoxCPM TTS](#node-1) | `VoxCPM2_TTS` | 13 / 0 | `AUDIO` |
| [VoxCPM Voice Clone](#node-2) | `VoxCPM2_Clone` | 19 / 0 | `AUDIO` |
| [VoxCPM2 Dataset Maker](#node-3) | `VoxCPM2_DatasetMaker` | 2 / 0 | `STRING` |
| [VoxCPM2 LoRA Trainer](#node-4) | `VoxCPM2_LoraTrainer` | 7 / 0 | `STRING` |
| [VoxCPM2 Train Config](#node-5) | `VoxCPM2_TrainConfig` | 12 / 0 | `*` |

<a name="node-1"></a>

### VoxCPM TTS

Workflow ID `VoxCPM2_TTS` · Menu `audio/tts`

![VoxCPM TTS · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cfg_value` | `FLOAT` | 1.0 to 10.0 |
| Required | `device` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `inference_timesteps` | `INT` | 1 to 100 |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `max_tokens` | `INT` | 64 to 8192 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `normalize_text` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Required | `text` | `STRING` | Text |
| Required | `torch_compile` | `BOOLEAN` | Boolean |
| Required | `voice_description` | `STRING` | Text |
| Output 1 | `Generated Audio` | `AUDIO` | Audio |

<a name="node-2"></a>

### VoxCPM Voice Clone

Workflow ID `VoxCPM2_Clone` · Menu `audio/tts`

![VoxCPM Voice Clone · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cfg_value` | `FLOAT` | 1.0 to 10.0 |
| Required | `device` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `enable_asr` | `BOOLEAN` | Boolean |
| Required | `enable_denoiser` | `BOOLEAN` | Boolean |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `inference_timesteps` | `INT` | 1 to 100 |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `max_tokens` | `INT` | 64 to 8192 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `normalize_text` | `BOOLEAN` | Boolean |
| Required | `prompt_text` | `STRING` | Text |
| Required | `reference_audio` | `AUDIO` | Audio |
| Required | `retry_max_attempts` | `INT` | 0 to 10 |
| Required | `retry_threshold` | `FLOAT` | 2.0 to 20.0 |
| Required | `seed` | `INT` | Integer |
| Required | `text` | `STRING` | Text |
| Required | `torch_compile` | `BOOLEAN` | Boolean |
| Required | `voice_description` | `STRING` | Text |
| Output 1 | `Cloned Audio` | `AUDIO` | Audio |

<a name="node-3"></a>

### VoxCPM2 Dataset Maker

Workflow ID `VoxCPM2_DatasetMaker` · Menu `audio/tts/training`

![VoxCPM2 Dataset Maker · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_directory` | `STRING` | Text |
| Required | `output_filename` | `STRING` | Text |
| Output 1 | `Dataset Path` | `STRING` | Text |

<a name="node-4"></a>

### VoxCPM2 LoRA Trainer

Workflow ID `VoxCPM2_LoraTrainer` · Menu `audio/tts/training`

![VoxCPM2 LoRA Trainer · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model_name` | `COMBO` | Dropdown |
| Required | `dataset_path` | `STRING` | Text |
| Required | `max_steps` | `INT` | 100 to 100000 |
| Required | `num_workers` | `INT` | 0 to 8 |
| Required | `output_name` | `STRING` | Text |
| Required | `save_every_steps` | `INT` | 50 to 5000 |
| Required | `train_config` | `*` | Wildcard |
| Output 1 | `LoRA Output Path` | `STRING` | Text |

<a name="node-5"></a>

### VoxCPM2 Train Config

Workflow ID `VoxCPM2_TrainConfig` · Menu `audio/tts/training`

![VoxCPM2 Train Config · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enable_dit_lora` | `BOOLEAN` | Boolean |
| Required | `enable_lm_lora` | `BOOLEAN` | Boolean |
| Required | `enable_proj_lora` | `BOOLEAN` | Boolean |
| Required | `grad_accum_steps` | `INT` | 1 to 64 |
| Required | `learning_rate` | `FLOAT` | 1e-06 to 0.01 |
| Required | `lora_alpha` | `INT` | 1 to 128 |
| Required | `lora_dropout` | `FLOAT` | 0.0 to 0.5 |
| Required | `lora_rank` | `INT` | 4 to 128 |
| Required | `max_batch_tokens` | `INT` | 1024 to 32768 |
| Required | `sample_rate` | `INT` | 16000 to 48000 |
| Required | `warmup_steps` | `INT` | 0 to 1000 |
| Required | `weight_decay` | `FLOAT` | 0.0 to 0.1 |
| Output 1 | `Train Config` | `*` | Wildcard |

[Node index](nodes.md)
