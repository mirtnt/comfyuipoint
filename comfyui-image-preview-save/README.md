# Image Preview & Save - ComfyUI 自定义节点

预览并保存生图模型输出的图片到指定文件夹。

## 功能

- 将生图模型的输出图片保存到用户指定的目录
- 支持 PNG / JPEG / WebP 三种格式
- 支持三种模式：仅保存、仅预览、保存+预览
- 图片原图透传，确保 ComfyUI 界面预览正常
- 自动创建不存在的目录

## 安装方式

### 方法一：通过 ComfyUI Manager（推荐）

1. 打开 ComfyUI
2. 点击 Manager → "Install Custom Nodes" → 搜索 "Image Preview & Save"
3. 点击 Install 即可

### 方法二：Git Clone 手动安装

```bash
cd custom_nodes/
git clone https://github.com/your-username/comfyui-image-preview-save.git
```

### 方法三：手动复制

将 `comfyui-image-preview-save` 文件夹复制到 ComfyUI 的 `custom_nodes/` 目录下：

```
ComfyUI/
└── custom_nodes/
    └── comfyui-image-preview-save/
        ├── __init__.py
        ├── nodes/
        │   └── image_preview_save.py
        ├── README.md
        └── requirements.txt
```

安装后重启 ComfyUI 即可在节点列表中找到 "Image Preview & Save" 节点。

## 节点参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `images` | IMAGE | - | 生图模型的输出图片（必填输入） |
| `save_path` | STRING | "" | 图片保存目录；留空则使用 ComfyUI 默认输出目录 |
| `filename_prefix` | STRING | "ComfyUI_" | 文件名前缀 |
| `file_format` | COMBO | "png" | 保存格式：png / jpeg / webp |
| `save_mode` | COMBO | "save_and_preview" | 保存模式：save_only / preview_only / save_and_preview |

### 输出

| 输出 | 类型 | 说明 |
|------|------|------|
| `images` | IMAGE | 原图透传，可继续连接其他节点 |

## 示例工作流

```
Load Checkpoint → KSampler → VAE Decode → Image Preview & Save
                                           ↓
                                         [保存到指定目录] + [界面预览]
```

## 依赖

- ComfyUI（核心依赖）
- Pillow（图片处理）
- numpy（张量处理）