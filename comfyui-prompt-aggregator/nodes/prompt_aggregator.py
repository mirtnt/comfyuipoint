import torch

class PromptAggregator:
    """
    ComfyUI 节点 B：提示词聚合节点。
    接收多个 Prompt Input 节点的 STRING 输出 + CLIP 模型，
    将提示词拼接后编码为 CONDITIONING，连入 KSampler 等生图节点。
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clip": ("CLIP",),
                "prompt_1": ("STRING", {
                    "forceInput": True,
                    "multiline": True,
                    "default": "",
                }),
                "prompt_2": ("STRING", {
                    "forceInput": True,
                    "multiline": True,
                    "default": "",
                }),
                "prompt_3": ("STRING", {
                    "forceInput": True,
                    "multiline": True,
                    "default": "",
                }),
                "prompt_4": ("STRING", {
                    "forceInput": True,
                    "multiline": True,
                    "default": "",
                }),
                "prompt_5": ("STRING", {
                    "forceInput": True,
                    "multiline": True,
                    "default": "",
                }),
                "separator": ("STRING", {
                    "default": ", ",
                    "multiline": False,
                    "placeholder": "提示词之间的分隔符"
                }),
                "mode": (["positive", "negative"], {
                    "default": "positive"
                }),
            },
        }

    RETURN_TYPES = ("CONDITIONING",)
    RETURN_NAMES = ("conditioning",)
    FUNCTION = "aggregate"
    CATEGORY = "conditioning"

    def aggregate(self, clip, prompt_1="", prompt_2="", prompt_3="", prompt_4="", prompt_5="", separator=", ", mode="positive"):
        """
        聚合多个提示词输入，使用 CLIP 编码为 CONDITIONING。
        
        Args:
            clip: CLIP 模型
            prompt_1~5: 来自 Prompt Input 节点的文本
            separator: 拼接分隔符
            mode: positive / negative（仅影响编码方式）
            
        Returns:
            (CONDITIONING,) 编码后的条件
        """
        # 收集所有非空提示词
        prompts = []
        for p in [prompt_1, prompt_2, prompt_3, prompt_4, prompt_5]:
            if p and p.strip():
                prompts.append(p.strip())
        
        # 拼接完整提示词
        if prompts:
            full_text = separator.join(prompts)
        else:
            full_text = ""
        
        print(f"[PromptAggregator] ({mode}) 聚合提示词: {full_text}")
        
        # 使用 CLIP 编码
        if full_text:
            tokens = clip.tokenize(full_text)
            cond, pooled = clip.encode_from_tokens(tokens, return_pooled=True)
        else:
            # 空提示词时返回空条件
            cond = torch.zeros([1, 77, 768])
            pooled = torch.zeros([1, 768])
        
        # 构建 CONDITIONING 格式
        # CONDITIONING 是列表，每个元素是 (tensor, dict) 元组
        conditioning = [[cond, {"pooled_output": pooled}]]
        
        return (conditioning,)