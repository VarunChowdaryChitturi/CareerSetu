from conversation.retriever import PolicyRetriever

test_cases = [
    {
        "label": "Tangential / Off-topic",
        "state": {
            "known_fields": ["class"],
            "missing_fields": ["interests", "subjects", "aspirations"],
            "refused_fields": [],
            "priority_field": "interests",
            "is_rich_enough": False
        },
        "situation": "off_topic",
        "user_message": "Anyway forget that, did you watch the cricket match yesterday?"
    },
    {
        "label": "Parental Pressure",
        "state": {
            "known_fields": ["class", "interests"],
            "missing_fields": ["subjects", "aspirations"],
            "refused_fields": [],
            "priority_field": "aspirations",
            "is_rich_enough": False
        },
        "situation": "normal_answer",
        "user_message": "My parents want me to become a doctor, that's the only option in my family."
    },
    {
        "label": "Correction / Change of Mind",
        "state": {
            "known_fields": ["class", "interests"],
            "missing_fields": ["subjects", "aspirations"],
            "refused_fields": [],
            "priority_field": "subjects",
            "is_rich_enough": False
        },
        "situation": "correction",
        "user_message": "Wait actually I said I liked biology but I don't anymore, I meant chemistry."
    },
    {
        "label": "Outside Activities / Hobbies",
        "state": {
            "known_fields": ["class", "interests", "subjects"],
            "missing_fields": ["outside_activities", "aspirations"],
            "refused_fields": [],
            "priority_field": "outside_activities",
            "is_rich_enough": False
        },
        "situation": "normal_answer",
        "user_message": "Outside of school I play football and I've been learning guitar too."
    },
]


def test():
    retriever = PolicyRetriever()

    for case in test_cases:
        query_text, matches = retriever.retrieve(case["state"], case["situation"], case["user_message"])
        print("=" * 80) 
        print(f"CASE: {case['label']}")
        print("QUERY SENT:\n", query_text)
        print("\nTOP MATCHES:")
        for m in matches:
            print(f"- {m['title']}  (distance: {m['distance']:.4f})")
        print()


if __name__ == "__main__":
    test()
    
    
    
#tests only the file,not the real chatbot,u can check from here,whether policy retrival is picking correct policyy or not,,by hardcoding the state+situation+user message here wihtout using any LLM Calls by using func policy retriever from retriever.py file