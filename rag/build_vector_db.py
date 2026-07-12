import json
import chromadb
from sentence_transformers import SentenceTransformer
from app.config import POLICIES_PATH, CHROMA_DIR, CHROMA_COLLECTION, EMBEDDING_MODEL


def build():
    with open(POLICIES_PATH, "r") as f:
        policies = json.load(f)

    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=CHROMA_DIR)

    # fresh build every time
    try:
        client.delete_collection(CHROMA_COLLECTION)
    except Exception:
        pass
    collection = client.create_collection(CHROMA_COLLECTION)

    ids, texts, metadatas = [], [], []
    for p in policies:
        combined_text = (
            f"{p['title']}. "
            f"{p['situation']} "
            f"Examples of when this applies: {' | '.join(p['trigger_examples'])} "
            f"Objective: {p['objective']}"
        )
        ids.append(str(p["id"]))
        texts.append(combined_text)
        metadatas.append({"title": p["title"]})

    embeddings = model.encode(texts).tolist()

    collection.add(ids=ids, embeddings=embeddings, documents=texts, metadatas=metadatas)
    print(f"Built vector DB with {len(ids)} policies.")


if __name__ == "__main__":
    build()