import chromadb
from sentence_transformers import SentenceTransformer
from recommendation.config import EMBEDDING_MODEL, CHROMA_DIR, EMBED_SHEETS
from recommendation.excel_loader import load_pairs


def build():
    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=CHROMA_DIR)

    for attribute_name, filepath in EMBED_SHEETS.items():
        pairs = load_pairs(filepath)

        # fresh build every time for this attribute's collection
        try:
            client.delete_collection(attribute_name)
        except Exception:
            pass
        collection = client.create_collection(attribute_name)

        ids, texts, metadatas = [], [], []
        for i, pair in enumerate(pairs):
            ids.append(f"{attribute_name}_{i}")
            texts.append(pair["value"])  # embed only the value (e.g. "coding", "physics")
            metadatas.append({"pathway": pair["pathway"], "value": pair["value"]})

        if not texts:
            print(f"WARNING: no data found for '{attribute_name}' sheet, skipping.")
            continue

        embeddings = model.encode(texts).tolist()
        collection.add(ids=ids, embeddings=embeddings, documents=texts, metadatas=metadatas)
        print(f"Built '{attribute_name}' collection with {len(ids)} rows.")


if __name__ == "__main__":
    build()