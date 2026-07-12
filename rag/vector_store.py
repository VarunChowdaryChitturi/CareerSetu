import chromadb
from sentence_transformers import SentenceTransformer
from app.config import CHROMA_DIR, CHROMA_COLLECTION, EMBEDDING_MODEL


class PolicyVectorStore:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        client = chromadb.PersistentClient(path=CHROMA_DIR)
        self.collection = client.get_collection(CHROMA_COLLECTION)

    def query(self, query_text, top_k=3):
        query_embedding = self.model.encode([query_text]).tolist()
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )
        matches = []
        for i in range(len(results["ids"][0])):
            matches.append({
                "id": results["ids"][0][i],
                "title": results["metadatas"][0][i]["title"],
                "distance": results["distances"][0][i]
            })
        return matches