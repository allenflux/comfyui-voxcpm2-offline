# VoxCPM2

[简体中文](README.md) · English

## About

Generate speech from text and a voice description, or match a reference recording. Additional nodes prepare datasets and train voice LoRAs.

**Features**

- Voice design from a text description
- Voice cloning from a `reference_audio` sample
- Speech dataset preparation and LoRA training

<a name="catalog"></a>

[Browse all 5 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Narrate text with a voice description</summary>

1. Enter the spoken text.
2. Describe the desired voice.
3. Set the inference steps.
4. Generate and audition the speech.

Nodes · [VoxCPM TTS](docs-en/ports-01.md#node-1)

![Narrate text with a voice description (Chinese diagram)](docs-cn/art/workflow.svg)

![VoxCPM TTS wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Configure audio fine-tuning</summary>

Enable LoRA for the language model and DiT with a learning rate of `0.0001` and `100` warmup steps.

Example node · [VoxCPM2 Train Config](docs-en/ports-01.md#node-5)

![Configure audio fine-tuning](docs-cn/art/node-005.svg)

</details>

<details>
<summary>Compare text-to-speech and reference voice cloning</summary>

![Compare text-to-speech and reference voice cloning](example_workflows/VoxCPM2-example.png)

</details>

## ComfyUI workflow

[Configure audio fine-tuning · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/107-audio-training-config.json)

The preview should contain `"lora_rank": 12`.

[Compare text-to-speech and reference voice cloning · JSON](example_workflows/VoxCPM2-example.json)

## Model management in the offline package · 0.3.8

VoxCPM2_Clone uses the ComfyUI model manager. Successful runs honor force_offload. Cancellation and errors during validation or LoRA loading clean up the temporary WAV and any model acquired by the request.

The offline package reads 16-bit PCM references. If librosa is unavailable, it resamples with SciPy, which can differ slightly from soxr. Validation covered model loading and eviction without cloning any voice.

[PR #1](https://github.com/allenflux/comfyui-voxcpm2-offline/pull/1)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-voxcpm2-offline@0.3.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `VoxCPM TTS`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.49.0

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
