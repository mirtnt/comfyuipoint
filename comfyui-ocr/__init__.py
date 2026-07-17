from .nodes.unlimited_ocr import UnlimitedOCR

# 节点注册映射
NODE_CLASS_MAPPINGS = {
    "UnlimitedOCR": UnlimitedOCR,
}

# 节点显示名称映射
NODE_DISPLAY_NAME_MAPPINGS = {
    "UnlimitedOCR": "Unlimited OCR",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]