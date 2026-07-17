import os
import tempfile
import numpy as np
from PIL import Image
import torch

# 模块级缓存：模型只加载一次
_ocr_model = None
_ocr_tokenizer = None

def _load_ocr_model():
    """加载 baidu/Unlimited-OCR 模型（首次调用时加载，后续复用）"""
    global _ocr_model, _ocr_tokenizer
    if _ocr_model is not None:
        return _ocr_model, _ocr_tokenizer

    from transformers import AutoModel, AutoTokenizer

    model_name = 'baidu/Unlimited-OCR'
    print("[UnlimitedOCR] 正在加载模型，首次下载可能需要数分钟...")
    
    _ocr_tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    _ocr_model = AutoModel.from_pretrained(
        model_name,
        trust_remote_code=True,
        use_safetensors=True,
        torch_dtype=torch.bfloat16,
    )
    _ocr_model = _ocr_model.eval().cuda()
    
    print("[UnlimitedOCR] 模型加载完成")
    return _ocr_model, _ocr_tokenizer


class UnlimitedOCR:
    """
    ComfyUI 节点：使用 baidu/Unlimited-OCR 模型进行文字识别。
    接收图片输入（IMAGE 端口或本地文件路径），输出识别文本。
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mode": (["gundam", "base"], {
                    "default": "gundam"
                }),
                "prompt": ("STRING", {
                    "default": "<image>document parsing.",
                    "multiline": False,
                }),
                "max_length": ("INT", {
                    "default": 32768,
                    "min": 1024,
                    "max": 131072,
                    "step": 1024,
                }),
                "no_repeat_ngram_size": ("INT", {
                    "default": 35,
                    "min": 0,
                    "max": 128,
                    "step": 1,
                }),
                "ngram_window": ("INT", {
                    "default": 128,
                    "min": 0,
                    "max": 1024,
                    "step": 1,
                }),
            },
            "optional": {
                "images": ("IMAGE",),
                "image_path": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "图片文件路径（填入后将忽略 IMAGE 端口输入）"
                }),
                "save_results": ("BOOLEAN", {
                    "default": False,
                }),
                "output_path": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "结果保存目录（需启用 save_results）"
                }),
            },
        }

    RETURN_TYPES = ("STRING", "IMAGE",)
    RETURN_NAMES = ("ocr_text", "images",)
    FUNCTION = "ocr_infer"
    CATEGORY = "image"
    OUTPUT_NODE = True

    def ocr_infer(self, mode="gundam", prompt="<image>document parsing.",
                  max_length=32768, no_repeat_ngram_size=35, ngram_window=128,
                  images=None, image_path="", save_results=False, output_path=""):
        """
        执行 OCR 识别。
        
        优先级：image_path > images
        """
        # 确定要识别的图片文件路径
        target_file = None
        temp_files = []

        if image_path and image_path.strip():
            # 使用本地文件路径
            target_file = image_path.strip()
            if not os.path.isfile(target_file):
                return (f"[错误] 文件不存在: {target_file}", images if images is not None else torch.zeros([1, 64, 64, 3]))
        elif images is not None:
            # 将 IMAGE tensor 保存为临时图片
            img_tensor = images[0]  # 取 batch 中第一张
            img_array = img_tensor.cpu().numpy()  # (H, W, 3) float32 [0, 1]
            img_array = (img_array * 255).astype(np.uint8)
            pil_image = Image.fromarray(img_array, mode="RGB")
            
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
            pil_image.save(tmp, format="PNG")
            tmp.close()
            target_file = tmp.name
            temp_files.append(target_file)
        else:
            return ("[错误] 请提供图片输入（IMAGE 端口或 image_path）", torch.zeros([1, 64, 64, 3]))

        # 加载模型
        try:
            model, tokenizer = _load_ocr_model()
        except Exception as e:
            # 清理临时文件
            for f in temp_files:
                try: os.unlink(f)
                except: pass
            return (f"[错误] 模型加载失败: {e}", images if images is not None else torch.zeros([1, 64, 64, 3]))

        # 配置推理参数
        infer_kwargs = {
            "tokenizer": tokenizer,
            "prompt": prompt,
            "image_file": target_file,
            "max_length": max_length,
            "no_repeat_ngram_size": no_repeat_ngram_size,
            "ngram_window": ngram_window,
        }

        if mode == "gundam":
            infer_kwargs["base_size"] = 1024
            infer_kwargs["image_size"] = 640
            infer_kwargs["crop_mode"] = True
        else:  # base
            infer_kwargs["base_size"] = 1024
            infer_kwargs["image_size"] = 1024
            infer_kwargs["crop_mode"] = False

        if save_results and output_path and output_path.strip():
            infer_kwargs["save_results"] = True
            infer_kwargs["output_path"] = output_path.strip()
            os.makedirs(output_path.strip(), exist_ok=True)

        # 执行推理
        ocr_text = ""
        try:
            result = model.infer(**infer_kwargs)
            if result is not None:
                ocr_text = str(result)
            else:
                ocr_text = f"[识别完成] 结果已保存到: {output_path}" if save_results else "[识别完成]"
        except Exception as e:
            ocr_text = f"[推理错误] {e}"
        
        # 清理临时文件
        for f in temp_files:
            try: os.unlink(f)
            except: pass

        print(f"[UnlimitedOCR] OCR 结果:\n{ocr_text}")
        
        # 返回识别文本和原图
        return (ocr_text, images if images is not None else torch.zeros([1, 64, 64, 3]))