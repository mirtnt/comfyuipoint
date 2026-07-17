class PromptInput:
    """
    ComfyUI 节点 A：单个提示词输入节点。
    提供多行文本框输入提示词，输出 STRING 类型端口，
    可连线到 Prompt Aggregator 节点。
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "placeholder": "输入提示词..."
                }),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)
    FUNCTION = "get_text"
    CATEGORY = "conditioning"

    def get_text(self, text):
        return (text,)