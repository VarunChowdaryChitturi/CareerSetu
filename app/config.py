import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Free models on OpenRouter (swap freely; keep :free suffix for zero-cost tier)
MODEL_EXTRACT ="qwen/qwen3-235b-a22b-2507"
MODEL_CLASSIFY ="qwen/qwen3-235b-a22b-2507"
MODEL_GENERATE = "qwen/qwen3-235b-a22b-2507"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
CHROMA_DIR = "rag/chroma_store"
CHROMA_COLLECTION = "conversation_policies"
MEMORY_PATH = "memory/student_memory.json"
POLICIES_PATH = "data/conversation_policies.json"

# Order in which the software decides what to explore next.
# This drives state_manager's priority_field logic.
FIELD_PRIORITY = ["class", "interests", "subjects", "outside_activities", "aspirations"]

#contains all constant values like open router api key,url from env,and model names(to extract,classify and generate resp),Embedding Model(BAAI/bge-small),

#extraction->does extraction of fields from user input through llm,,,(raw msg+curr profile)->->Updates student memory.json

# Classification->Classifies situation based on prev i/p and student memory->After mem is updated,before retrieval this is done,with the help of users msg+bots last msg ->So that it helps the retirevr to get good policy

#Generation->i/p for this is retrieved policy+curr profile+last bots message

#Retrival of policy->Checking similarity with (profile state+situation word+last user message)


#BAAI/bge-small-en-v1.5 Converts text(sentences,paragraphs) into dense numerical vectors->Light weight

#Memory Path is like studentmemory.json file,where the studet profile is stored after extracting from the LLM

#Policies Path->conversation_policies.json->used by build_vector_db to get all embeddings and then used by retriever to get the best matching policy

#CHROMA_DIR->rag/chroma_store->vector db files are stored here,auto created after running build_vector_db.py

#CHROMA_COLLECTION->
