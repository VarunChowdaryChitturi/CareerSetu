# CareerSetu

AI-assisted educational pathway guidance chatbot for school students (Classes VI–XII).

The project consists of three modules:

- Conversation Module
- Career Recommendation Module
- Scholarship Finder Module

---

# Setup

## 1. Clone the repository

```bash
git clone <repository-url>
cd CareerSetu
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root.

```text
OPENROUTER_API_KEY=your_api_key_here
GROQ_API_KEY=your_api_key_here
```

---

# Conversation Module

## Build Conversation Vector Database

Run this whenever `data/conversation_policies.json` is updated.

```bash
python -m rag.build_vector_db
```

## Test Policy Retrieval

```bash
python -m app.test_retriever
```

## Run the Chatbot

```bash
python -m app.main
```

## Reset Conversation Memory

```bash
del memory\student_memory.json
```

---

# Career Recommendation Module

## Build Recommendation Vector Database

Run this whenever the Excel files inside `recommendation/data/` are updated.

```bash
python -m recommendation.build_vector_db
```

## Test Recommendation Module

```bash
python -m recommendation.test_recommender
```

---

# Scholarship Finder Module

Move into the scholarship module.

```bash
cd Scholarship_Module
```

## Run the Scholarship Finder

```bash
python app.py
```

## Dataset Utilities

```bash
python clean_dataset.py
python format_llm.py
python manual_extract.py
```

---

# Streamlit Prototype

Before running the Streamlit application, make sure both vector databases have been built.

Run the application:

```bash
streamlit run streamlit_app.py
```

---

# Project Structure

```
app/                    Main application
conversation/           Conversation pipeline
data/                   Conversation policies
memory/                 Student memory
rag/                    RAG-based policy retrieval
recommendation/         Career recommendation engine
Scholarship_Module/     Scholarship finder
utils/                  Shared utilities
streamlit_app.py        Streamlit prototype interface
```

---

# Tech Stack

- Python
- Streamlit
- ChromaDB
- Sentence Transformers
- OpenRouter
- Groq
- Flask
- Pandas
- OpenPyXL