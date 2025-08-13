"""
SEO优化模块 - 为文章提供搜索引擎优化功能

此模块提供了针对中文搜索引擎(百度、搜狗、360搜索等)的SEO优化功能，
包括关键词密度分析、标题优化、内容结构优化等。
"""

from src.services.generator.seo.seo_analyzer import ChineseSEOAnalyzer, SEOScore, SEOSuggestion
from src.services.generator.seo.seo_manager import SEOManager

__all__ = ['SEOManager', 'ChineseSEOAnalyzer', 'SEOScore', 'SEOSuggestion'] 