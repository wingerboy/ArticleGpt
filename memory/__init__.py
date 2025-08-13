"""记忆管理器模块 - 提供长期记忆和对话历史管理功能

该模块提供了管理文章生成过程中的记忆和对话历史的功能，包括：
1. 状态和上下文跟踪
2. 对话历史压缩和检索
3. 长期记忆存储和查询
"""

from src.services.generator.memory.memory_manager import MemoryManager

__all__ = ['MemoryManager'] 