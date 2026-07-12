import chromadb
from sentence_transformers import SentenceTransformer
from recommendation.config import EMBEDDING_MODEL, CHROMA_DIR


class AttributeVectorStore:
    def __init__(self, attribute_name):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        client = chromadb.PersistentClient(path=CHROMA_DIR)
        self.collection = client.get_collection(attribute_name)

    def query(self, query_text, top_k=5):
        query_embedding = self.model.encode([query_text]).tolist()
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )
        matches = []
        for i in range(len(results["ids"][0])):
            matches.append({
                "pathway": results["metadatas"][0][i]["pathway"],
                "value": results["metadatas"][0][i]["value"],
                "distance": results["distances"][0][i]
            })
        return matches