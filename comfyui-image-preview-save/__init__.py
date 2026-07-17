from .nodes.image_preview_save import ImagePreviewAndSave

# 节点注册映射
NODE_CLASS_MAPPINGS = {
    "ImagePreviewAndSave": ImagePreviewAndSave,
}

# 节点显示名称映射
NODE_DISPLAY_NAME_MAPPINGS = {
    "ImagePreviewAndSave": "Image Preview & Save",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]