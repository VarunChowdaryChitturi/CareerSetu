import requests
import json
from app.config import OPENROUTER_API_KEY, OPENROUTER_URL, MODEL_EXTRACT, MODEL_CLASSIFY, MODEL_GENERATE

VALID_SITUATIONS = [
    "normal_answer", "refusal", "uncertain", "correction",
    "off_topic", "confused", "greeting", "closing_signal"
]


def _call(model, system_prompt, user_message, json_mode=False):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "temperature": 0.3
    }
    resp = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)

    if resp.status_code != 200:
        print("=== OpenRouter Error Detail ===")
        print("Status:", resp.status_code)
        print("Body:", resp.text)
        print("================================")
        resp.raise_for_status()

    content = resp.json()["choices"][0]["message"]["content"]
    if json_mode:
        content = content.strip().strip("```json").strip("```").strip()
        return json.loads(content)
    return content


def extract_information(user_message, profile_snapshot):
    system_prompt = f"""
You are an information extractor. You do NOT reply to the user.
Current known profile: {json.dumps(profile_snapshot)}

From the user's latest message, extract ONLY new or updated information.
Return strict JSON with this shape (omit fields with nothing new):
{{
  "class": <int or null>,
  "interests": [{{"name": str, "reason": str or null, "specific_aspects": [str], "confidence": str or null}}],
  "subjects": [str],
  "outside_activities": [str],
  "aspirations": [str],
  "refused_field": str or null
}}
Return ONLY the JSON, nothing else.
"""
    return _call(MODEL_EXTRACT, system_prompt, user_message, json_mode=True)


def classify_situation(user_message, last_bot_message):
    situation_list = ", ".join(VALID_SITUATIONS)
    system_prompt = f"""
You are a strict classifier. Given the bot's last message: "{last_bot_message}"

Classify the user's latest message into EXACTLY ONE of these categories, nothing else:
{situation_list}

Reply with ONLY one word from that list. No punctuation, no explanation.
"""
    result = _call(MODEL_CLASSIFY, system_prompt, user_message, json_mode=False)
    cleaned = result.strip().lower().strip(".")
    if cleaned not in VALID_SITUATIONS:
        return "normal_answer"
    return cleaned


def generate_reply(system_prompt, user_message):
    return _call(MODEL_GENERATE, system_prompt, user_message, json_mode=False)

#This file is used to call llm(understand the things inthat func),Extrcats info from i/p and is stored in std memory.json file,,,and then classifies the situation fucn based on the last bot msg and the presen user msg fornm the current present situations and then that situation is appended to std profile and sent to check get the best policy,,,,and then here we also call to generate reply by giving best polocy+std prof_last bot msg as prompt,,,and then that reply is saved in std memory.json