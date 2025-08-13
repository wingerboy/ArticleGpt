"""
文本生成器包
"""

from src.services.generator.text_generator.text_manager import TextManager
from src.services.generator.text_generator.base import (
    TextGenerationModel, TextGenerationProvider, TextGenerationConfig, TextGenerationResult,
    WritingStyle, WritingTone, ContentType, ContentStructure, HumanizationLevel
)
from src.services.generator.text_generator.llm_adapter import LLMAdapter, LLMRole

__all__ = [
    'TextManager',
    'TextGenerationModel',
    'TextGenerationProvider',
    'TextGenerationConfig',
    'TextGenerationResult',
    'WritingStyle',
    'WritingTone',
    'ContentType',
    'ContentStructure',
    'HumanizationLevel',
    'LLMAdapter',
    'LLMRole',
] 