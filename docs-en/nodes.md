# VoxCPM2 · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### audio/tts

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VoxCPM TTS](ports-01.md#node-1) | `VoxCPM2_TTS` | 13 / 0 | `AUDIO` |
| [VoxCPM Voice Clone](ports-01.md#node-2) | `VoxCPM2_Clone` | 19 / 0 | `AUDIO` |

<a name="group-2"></a>

### audio/tts/training

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VoxCPM2 Dataset Maker](ports-01.md#node-3) | `VoxCPM2_DatasetMaker` | 2 / 0 | `STRING` |
| [VoxCPM2 LoRA Trainer](ports-01.md#node-4) | `VoxCPM2_LoraTrainer` | 7 / 0 | `STRING` |
| [VoxCPM2 Train Config](ports-01.md#node-5) | `VoxCPM2_TrainConfig` | 12 / 0 | `*` |
