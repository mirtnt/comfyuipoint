from .nodes.prompt_input import PromptInput
from .nodes.prompt_aggregator import PromptAggregator

# 节点注册映射
NODE_CLASS_MAPPINGS = {
    "PromptInput": PromptInput,
    "PromptAggregator": PromptAggregator,
}

# 节点显示名称映射
NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptInput": "Prompt Input",
    "PromptAggregator": "Prompt Aggregator",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]