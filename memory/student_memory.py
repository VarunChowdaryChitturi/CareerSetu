import json
import os

DEFAULT_PROFILE = {
    "class": None,
    "interests": [],
    "subjects": [],
    "outside_activities": [],
    "aspirations": []
}

class StudentMemory:
    def __init__(self, path):
        self.path = path
        self.data = self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                return json.load(f)
        return {
            "profile": json.loads(json.dumps(DEFAULT_PROFILE)),
            "asked_fields": [],
            "refused_fields": [],
            "last_bot_message": ""
        }

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)

    def get_profile(self):
        return self.data["profile"]

    def update_simple_field(self, field, value):
        # for fields like "class" that are a single value, not a list
        self.data["profile"][field] = value

    def add_list_item(self, field, item: dict):
        # for interests/subjects/etc — avoids duplicate names
        existing = self.data["profile"].get(field, [])
        names = [x.get("name") for x in existing]
        if item.get("name") not in names:
            existing.append(item)
        else:
            # merge new info (reason, specific_aspects) into existing entry
            for x in existing:
                if x.get("name") == item.get("name"):
                    for k, v in item.items():
                        if v:
                            x[k] = v
        self.data["profile"][field] = existing

    def mark_asked(self, field):
        if field not in self.data["asked_fields"]:
            self.data["asked_fields"].append(field)

    def mark_refused(self, field):
        if field not in self.data["refused_fields"]:
            self.data["refused_fields"].append(field)

    def get_asked_fields(self):
        return self.data["asked_fields"]

    def get_refused_fields(self):
        return self.data["refused_fields"]

    def set_last_bot_message(self, msg):
        self.data["last_bot_message"] = msg

    def get_last_bot_message(self):
        return self.data.get("last_bot_message", "")
    
    #Owns the std memory.json file completely,,nothingelse touches it,it has funcs to update,add items,mark refused,save,get prof,,This is the only file allowed to read/;write from the std memory.json,,,all other files call these to change the memory
    #std memory.json lass, interests, subjects, etc.), asked_fields, refused_fields, and last_bot_message,,,but this contains yetsredatsdata also today,,coz rn only single user assumptn