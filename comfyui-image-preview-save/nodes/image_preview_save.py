import os
import time
import numpy as np
from PIL import Image
import folder_paths

class ImagePreviewAndSave:
    """
    ComfyUI 节点：预览并保存生图模型输出的图片到指定文件夹。
    """
    
    def __init__(self):
        self.output_dir = folder_paths.get_output_directory()
        self.type = "output"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "save_path": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "留空则使用 ComfyUI 默认输出目录（如 output/）"
                }),
                "filename_prefix": ("STRING", {
                    "default": "ComfyUI_",
                    "multiline": False
                }),
                "file_format": (["png", "jpeg", "webp"], {
                    "default": "png"
                }),
                "save_mode": (["save_only", "preview_only", "save_and_preview"], {
                    "default": "save_and_preview"
                }),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("images",)
    FUNCTION = "save_images"
    CATEGORY = "image"
    OUTPUT_NODE = True

    def save_images(self, images, save_path="", filename_prefix="ComfyUI_", file_format="png", save_mode="save_and_preview"):
        """
        保存图片到指定路径。
        
        Args:
            images: ComfyUI IMAGE 张量 (batch, height, width, 3)，float32 [0, 1]
            save_path: 自定义保存目录，空字符串则使用 ComfyUI 默认输出目录
            filename_prefix: 文件名前缀
            file_format: 图片格式 png/jpeg/webp
            save_mode: save_only / preview_only / save_and_preview
        
        Returns:
            (images,) 原图透传，确保预览功能
        """
        # 确定保存目录
        if save_path and save_path.strip():
            output_dir = save_path.strip()
            # 确保目录存在
            if not os.path.exists(output_dir):
                try:
                    os.makedirs(output_dir, exist_ok=True)
                except Exception as e:
                    print(f"[ImagePreviewAndSave] 无法创建目录 {output_dir}: {e}")
                    output_dir = self.output_dir
        else:
            output_dir = self.output_dir
        
        # 确定输出格式
        fmt = file_format.lower().strip()
        if fmt not in ("png", "jpeg", "webp"):
            fmt = "png"
        
        # 确定保存模式
        should_save = save_mode in ("save_only", "save_and_preview")
        
        timestamp = int(time.time() * 1000)
        
        saved_paths = []
        
        if should_save:
            for i, image_tensor in enumerate(images):
                # 转换 ComfyUI IMAGE 张量 (C, H, W) 为 PIL Image
                img_array = image_tensor.cpu().numpy()  # (H, W, 3) float32 [0, 1]
                img_array = (img_array * 255).astype(np.uint8)
                pil_image = Image.fromarray(img_array, mode="RGB")
                
                # 构造文件名
                filename = f"{filename_prefix}{timestamp}_{i:05d}.{fmt}"
                filepath = os.path.join(output_dir, filename)
                
                # 保存
                save_kwargs = {}
                if fmt == "jpeg":
                    save_kwargs["quality"] = 95
                elif fmt == "webp":
                    save_kwargs["quality"] = 90
                
                try:
                    pil_image.save(filepath, format=fmt.upper(), **save_kwargs)
                    saved_paths.append(filepath)
                    print(f"[ImagePreviewAndSave] 图片已保存: {filepath}")
                except Exception as e:
                    print(f"[ImagePreviewAndSave] 保存图片失败 {filepath}: {e}")
        
        if saved_paths:
            print(f"[ImagePreviewAndSave] 共保存 {len(saved_paths)} 张图片到: {output_dir}")
        
        # 透传原图，确保预览
        return (images,)