from recommendation.vector_store import AttributeVectorStore
from recommendation.class_filter import get_class_lookup
from recommendation.config import TOP_K_PER_ATTRIBUTE

ATTRIBUTES = ["interests", "subjects", "aspirations"]


def _distance_to_similarity(distance):
    # lower distance = more similar; convert to a 0-1 similarity score
    return 1 / (1 + distance)


def _profile_to_query_texts(profile):
    """
    Extracts plain text lists per attribute from the student's profile dict
    (produced by the conversation module). Each item becomes its own query.
    """
    interests = [i["name"] for i in profile.get("interests", [])]
    subjects = [s["name"] for s in profile.get("subjects", [])]
    aspirations = [a["name"] for a in profile.get("aspirations", [])]
    return {
        "interests": interests,
        "subjects": subjects,
        "aspirations": aspirations,
    }


def get_recommendations(profile, top_n=5):
    student_class = profile.get("class")
    query_texts = _profile_to_query_texts(profile)

    # pathway -> {"total_score": float, "match_count": int, "matched_via": set()}
    pathway_data = {}

    for attribute in ATTRIBUTES:
        store = AttributeVectorStore(attribute)
        items = query_texts.get(attribute, [])

        for item_text in items:
            matches = store.query(item_text, top_k=TOP_K_PER_ATTRIBUTE)
            for m in matches:
                pathway = m["pathway"]
                similarity = _distance_to_similarity(m["distance"])

                if pathway not in pathway_data:
                    pathway_data[pathway] = {"total_score": 0.0, "match_count": 0, "matched_via": set()}

                pathway_data[pathway]["total_score"] += similarity
                pathway_data[pathway]["match_count"] += 1
                pathway_data[pathway]["matched_via"].add(attribute)

    # combine into a single score per pathway, rewarding multi-attribute matches
    combined_scores = {}
    for pathway, data in pathway_data.items():
        num_attribute_types_matched = len(data["matched_via"])
        avg_score = data["total_score"] / data["match_count"]
        # small bonus per distinct attribute type matched (interests+subjects+aspirations)
        combined_scores[pathway] = avg_score + (num_attribute_types_matched - 1) * 0.05
    # class eligibility as PRIMARY sort key, semantic score as tie-breaker within same class-tier
    class_lookup = get_class_lookup() if student_class is not None else {}
    ranked_items = []

    for pathway, score in combined_scores.items():
        eligible_class = class_lookup.get(pathway)

        if student_class is not None and eligible_class is not None:
            if eligible_class < student_class:
                continue  # door already closed, exclude entirely
            class_distance = eligible_class - student_class  # 0 = same class, higher = further ahead
        else:
            class_distance = 0  # unknown class info, treat neutrally

        ranked_items.append((pathway, class_distance, score))

    # sort by class_distance ASCENDING (same class first), then score DESCENDING within each tier
    ranked_items.sort(key=lambda x: (x[1], -x[2]))

    results = []
    for pathway, class_distance, score in ranked_items[:top_n]:
        results.append({
            "pathway": pathway,
            "score": round(score, 4),
            "class_distance": class_distance,
            "matched_attributes": list(pathway_data[pathway]["matched_via"])
        })
    return results