# Packaging & Hardening Summary — `comfyui-voxcpm2-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-voxcpm2-offline` |
| Version | `0.3.3` |
| PublisherId | `thirdparty` |
| Python Files Modified | `6` / `42` |
| OOM Preflight Call Sites Guarded | `0` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `5` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `1` |
| Public Sanitization | 公开化元数据脱敏 |
| Non-Runtime Bloat / Venv Files Stripped | `3` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled) |
| Strict Public Safety Scan (text + binary) | **PASS** (0 internal domains/IPs/secrets) |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZipEnhancer 仅在启用时加载，从本地模型加载并限制远程回退。
- ZIP 候选版本为 `0.3.3`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
