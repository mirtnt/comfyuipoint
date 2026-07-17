# Unlimited OCR - ComfyUI 自定义节点

使用百度 `baidu/Unlimited-OCR` 模型进行图片文字识别（OCR）。

## 功能

- 接收 ComfyUI IMAGE 端口输入的图片进行 OCR 识别
- 支持直接传入本地图片文件路径
- 支持两种推理模式：`gundam`（文档/表格，推荐）和 `base`（通用）
- 输出识别文本（STRING 端口）和原图透传（IMAGE 端口）
- 模型首次加载后缓存，后续复用

## 安装

### 依赖安装

```bash
pip install transformers Pillow numpy torch
```

**注意：** `baidu/Unlimited-OCR` 模型从 HuggingFace Hub 自动下载（首次约 2GB），需要 GPU 运行。

### 节点安装

将 `comfyui-ocr` 文件夹复制到 ComfyUI 的 `custom_nodes/` 目录下，重启 ComfyUI。

```
ComfyUI/
└── custom_nodes/
    └── comfyui-ocr/
        ├── __init__.py
        ├── nodes/
        │   └── unlimited_ocr.py
        ├── README.md
        └── requirements.txt
```

## 节点参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `mode` | COMBO | `gundam` | `gundam`（文档专用, 640px）/ `base`（通用, 1024px） |
| `prompt` | STRING | `<image>document parsing.` | 推理 prompt |
| `max_length` | INT | 32768 | 最大生成长度 |
| `no_repeat_ngram_size` | INT | 35 | 去重 ngram |
| `ngram_window` | INT | 128 | ngram 窗口 |
| `images` | IMAGE | - | 图片输入（可选端口连线） |
| `image_path` | STRING | `""` | 本地图片路径（填入后忽略 IMAGE 端口） |
| `save_results` | BOOLEAN | False | 是否保存结果到文件 |
| `output_path` | STRING | `""` | 结果保存目录 |

### 输出

| 输出 | 类型 | 说明 |
|------|------|------|
| `ocr_text` | STRING | OCR 识别文字 |
| `images` | IMAGE | 原图透传 |

## 工作流示例

```
Load Image → Unlimited OCR → Show Text (PreviewText)
                 ↓
           [识别结果文本]
```

## 模型信息

- 模型：`baidu/Unlimited-OCR`
- 类型：Transformers (AutoModel)
- 精度：bfloat16
- 设备：CUDA (GPU)