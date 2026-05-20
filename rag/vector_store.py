import chromadb

from sentence_transformers import SentenceTransformer


# ===== 初始化模型 =====

model = SentenceTransformer("all-MiniLM-L6-v2")


# ===== 初始化数据库 =====

client = chromadb.PersistentClient(path="./rag_database")

collection = client.get_or_create_collection(name="novel_memory")


# ===== 添加记忆 =====


def add_memory(text, memory_id):

    embedding = model.encode(text).tolist()

    collection.add(documents=[text], embeddings=[embedding], ids=[memory_id])


# ===== 搜索记忆 =====


def search_memory(query, top_k=3):

    query_embedding = model.encode(query).tolist()

    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)

    return results["documents"][0]
