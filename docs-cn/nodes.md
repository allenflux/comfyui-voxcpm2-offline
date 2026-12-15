# VoxCPM2 · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### audio/tts

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VoxCPM TTS](ports-01.md#node-1) | `VoxCPM2_TTS` | 13 / 0 | `AUDIO` |
| [VoxCPM Voice Clone](ports-01.md#node-2) | `VoxCPM2_Clone` | 19 / 0 | `AUDIO` |

<a name="group-2"></a>

### audio/tts/training

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VoxCPM2 Dataset Maker](ports-01.md#node-3) | `VoxCPM2_DatasetMaker` | 2 / 0 | `STRING` |
| [VoxCPM2 LoRA Trainer](ports-01.md#node-4) | `VoxCPM2_LoraTrainer` | 7 / 0 | `STRING` |
| [VoxCPM2 Train Config](ports-01.md#node-5) | `VoxCPM2_TrainConfig` | 12 / 0 | `*` |
