import json
from app.config import POLICIES_PATH
from rag.vector_store import PolicyVectorStore

SITUATION_SENTENCES = {
    "normal_answer": "The student is answering the question normally with relevant information.",
    "refusal": "The student is refusing to answer or does not want to share this information.",
    "uncertain": "The student is unsure, confused, or gives a vague answer about themselves.",
    "correction": "The student is correcting or changing something they said earlier.",
    "off_topic": "The student has drifted off-topic and is talking about something unrelated, instead of answering the bot's question.",
    "confused": "The student seems confused about what the system is asking or why.",
    "greeting": "The student is just greeting or starting the conversation.",
    "closing_signal": "The student seems ready to end or wrap up the conversation.",
}


def build_software_query(state, situation, user_message):
    known = ", ".join(state["known_fields"]) or "none"
    missing = ", ".join(state["missing_fields"]) or "none"
    refused = ", ".join(state["refused_fields"]) or "none"
    priority = state["priority_field"] or "none"

    situation_sentence = SITUATION_SENTENCES.get(situation, f"Situation: {situation}.")

    query_text = (
        f"{situation_sentence} "
        f"Known fields: {known}. "
        f"Missing fields: {missing}. "
        f"Refused fields: {refused}. "
        f"Field to explore next: {priority}. "
        f"User message: {user_message}"
    )
    return query_text


class PolicyRetriever:
    def __init__(self):
        self.store = PolicyVectorStore()
        with open(POLICIES_PATH, "r") as f:
            policies = json.load(f)
        self.by_title = {p["title"]: p for p in policies}

    def retrieve(self, state, situation, user_message, top_k=3):
        query_text = build_software_query(state, situation, user_message)
        matches = self.store.query(query_text, top_k=top_k)
        return query_text, matches

    def get_best_policy(self, state, situation, user_message):
        """Returns the full policy object (not just title/distance) for the top match."""
        _, matches = self.retrieve(state, situation, user_message, top_k=1)
        top_title = matches[0]["title"]
        return self.by_title.get(top_title)
    
#Build a query by taking the state,situation sentence,,and user msg and sents it to vector store to embed it,,and searches the chroma db with that the exisiting embedding of user msg from vectore store,,returns the top matches to the retriever