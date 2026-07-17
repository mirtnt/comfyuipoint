# Prompt Aggregator - ComfyUI 自定义节点

将多个提示词输入聚合后编码为 CONDITIONING，连入 KSampler 等生图模型节点。

## 包含节点

### 节点 A: Prompt Input
单个提示词输入节点。提供多行文本框，输出 STRING 类型端口可连线到聚合节点。

### 节点 B: Prompt Aggregator
提示词聚合节点。接收多个 Prompt Input 的 STRING 输出 + CLIP 模型，
将提示词拼接后编码为 CONDITIONING，输出到 KSampler 等节点。

## 安装方式

### 方法一：通过 ComfyUI Manager
1. 打开 ComfyUI
2. 点击 Manager → "Install Custom Nodes" → 搜索 "Prompt Aggregator"
3. 点击 Install

### 方法二：手动安装
将 `comfyui-prompt-aggregator` 文件夹复制到 ComfyUI 的 `custom_nodes/` 目录下：

```
ComfyUI/
└── custom_nodes/
    └── comfyui-prompt-aggregator/
        ├── __init__.py
        ├── nodes/
        │   ├── prompt_input.py
        │   └── prompt_aggregator.py
        ├── README.md
        └── requirements.txt
```

安装后重启 ComfyUI 即可。

## 节点参数

### Prompt Input

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `text` | STRING (multiline) | `""` | 输入提示词 |

**输出：** `text` (STRING) — 提示词文本，可连线到 Prompt Aggregator

### Prompt Aggregator

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `clip` | CLIP | - | CLIP 模型（必填，连线 CLIP Loader） |
| `prompt_1` ~ `prompt_5` | STRING | `""` | 5 个提示词输入端口（连线 Prompt Input） |
| `separator` | STRING | `", "` | 提示词之间的分隔符 |
| `mode` | COMBO | `positive` | positive / negative |

**输出：** `conditioning` (CONDITIONING) — 编码后的条件，连入 KSampler

## 工作流示例

```
CLIP Loader
    │
    ├── clip ───────────────────────┐
    │                               │
Prompt Input          Prompt Input   │
[beautiful lake]      [sunset]       │
    │                     │          │
    └─── prompt_1 ──┬────┘          │
                    │               │
              Prompt Aggregator ◄───┘
              (mode: positive)
                    │
                    │ conditioning
                    │
              ┌─────┴─────┐
              │  KSampler  │
              └───────────┘
```

## 依赖

- ComfyUI（核心依赖）
- torch（ComfyUI 已自带）