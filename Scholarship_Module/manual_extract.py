from groq import Groq
import json

client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

pdf_text = """
PASTE ENTIRE PDF TEXT HERE
"""

prompt = f"""
Extract scholarship eligibility details.

Return ONLY JSON.

{{
    "Scholarship Name": "",
    "Ministry": "",
    "State": "",
    "Gender": "",
    "Parent Profession": "",
    "Income": "",
    "Religion": "",
    "Community": "",
    "Disability Status": "",
    "Scholarship Category": "",
    "Minimum Class": "",
    "Maximum Class": "",
    "Age Limit": ""
}}

TEXT:

{pdf_text}
"""

response = client.chat.completions.create(

    model="llama-3.1-8b-instant",

    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],

    temperature=0,

    response_format={
        "type": "json_object"
    }
)

print(response.choices[0].message.content)