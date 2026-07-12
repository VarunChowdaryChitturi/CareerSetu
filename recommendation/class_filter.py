from recommendation.excel_loader import load_class_lookup
from recommendation.config import CLASS_SHEET, CLASS_DISTANCE_PENALTY_PER_YEAR


def get_class_lookup():
    return load_class_lookup(CLASS_SHEET)


def apply_class_filter(pathway_scores, student_class, class_lookup):
    """
    pathway_scores: dict {pathway: combined_similarity_score}
    Returns a new dict with:
      - pathways where eligible_class < student_class REMOVED entirely
      - pathways where eligible_class == student_class UNCHANGED
      - pathways where eligible_class > student_class penalized by distance
    """
    filtered = {}
    for pathway, score in pathway_scores.items():
        eligible_class = class_lookup.get(pathway)

        if eligible_class is None:
            # unknown class info — keep as-is, don't penalize unfairly
            filtered[pathway] = score
            continue

        if eligible_class < student_class:
            continue  # door already closed, exclude entirely

        distance = eligible_class - student_class
        penalty = distance * CLASS_DISTANCE_PENALTY_PER_YEAR
        filtered[pathway] = score - penalty

    return filtered