EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

DATA_DIR = "recommendation/data"
CHROMA_DIR = "recommendation/chroma_store"

# Sheets used for semantic matching (embedded)
EMBED_SHEETS = {
    "interests": f"{DATA_DIR}/interests.xlsx",
    "subjects": f"{DATA_DIR}/pref_subject.xlsx",
    "aspirations": f"{DATA_DIR}/aspiration.xlsx",
}

# Sheet used for hard filtering (NOT embedded)
CLASS_SHEET = f"{DATA_DIR}/eligible_class.xlsx"

# Sheets used only for enrichment info later (NOT embedded, NOT filtered)
DETAIL_SHEETS = {
    "exams": f"{DATA_DIR}/exams.xlsx",
    "fee": f"{DATA_DIR}/fee.xlsx",
    "timeline": f"{DATA_DIR}/timeline.xlsx",
}

TOP_K_PER_ATTRIBUTE = 5
CLASS_DISTANCE_PENALTY_PER_YEAR = 0.05  # small penalty per year in the future