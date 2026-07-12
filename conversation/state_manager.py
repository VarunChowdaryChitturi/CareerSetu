from app.config import FIELD_PRIORITY

def compute_state(memory):
    profile = memory.get_profile()
    refused = memory.get_refused_fields()

    known_fields = []
    missing_fields = []

    for field in FIELD_PRIORITY:
        value = profile.get(field)
        is_empty = value in (None, [], "")
        if field in refused:
            continue
        if is_empty:
            missing_fields.append(field)
        else:
            known_fields.append(field)

    priority_field = missing_fields[0] if missing_fields else None

    # richness check — decide when we have "enough" to consider closing
    is_rich_enough = (
        profile.get("class") is not None
        and len(profile.get("interests", [])) > 0
        and (len(profile.get("subjects", [])) > 0 or len(profile.get("aspirations", [])) > 0)
    )

    return {
        "known_fields": known_fields,
        "missing_fields": missing_fields,
        "refused_fields": refused,
        "priority_field": priority_field,
        "is_rich_enough": is_rich_enough
    }
    
    #Pure py,without any llm Calls,Reads the curr mem file and understands which are known,missing,refused,and checks priority from config.py and then checks whether the prof is rich enough or not,,and then returns a dict of all these struct to the conv manager,,to send to retreveier...to get the best policy match