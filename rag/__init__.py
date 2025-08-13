"""RAG(检索增强生成)模块 - 提供基于检索的生成增强功能

该模块实现了检索增强生成(Retrieval-Augmented Generation)功能，通过结合外部知识库和本地向量数据库，
增强生成内容的准确性和相关性。主要功能包括：
1. 文档加载和向量化
2. 相似度搜索和检索
3. 上下文集成和增强生成
4. 领域特定知识集成
"""

from src.services.generator.rag.rag_manager import RAGManager, DocumentRetriever

__all__ = ['RAGManager', 'DocumentRetriever'] 