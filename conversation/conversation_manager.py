from memory.student_memory import StudentMemory
from conversation.state_manager import compute_state
from conversation.retriever import PolicyRetriever
from conversation.prompt_builder import build_generation_prompt
from conversation import llm_service
from app.config import MEMORY_PATH


class ConversationManager:
    def __init__(self):
        self.memory = StudentMemory(MEMORY_PATH)
        self.retriever = PolicyRetriever()

    def handle_message(self, user_message):
        profile = self.memory.get_profile()

        # 1. LLM extracts structured info only
        extracted = llm_service.extract_information(user_message, profile)

        # 2. Software applies extraction to memory
        if extracted.get("class") is not None:
            self.memory.update_simple_field("class", extracted["class"])
        for interest in extracted.get("interests", []):
            self.memory.add_list_item("interests", interest)
        for subj in extracted.get("subjects", []):
            self.memory.add_list_item("subjects", {"name": subj})
        for act in extracted.get("outside_activities", []):
            self.memory.add_list_item("outside_activities", {"name": act})
        for asp in extracted.get("aspirations", []):
            self.memory.add_list_item("aspirations", {"name": asp})
        if extracted.get("refused_field"):
            self.memory.mark_refused(extracted["refused_field"])
        self.memory.save()

        # 3. Software computes state
        state = compute_state(self.memory)

        # 4. LLM classifies situation
        situation = llm_service.classify_situation(user_message, self.memory.get_last_bot_message())

        # 5. Software retrieves the full best-matching policy (embedding-based)
        policy = self.retriever.get_best_policy(state, situation, user_message)

        # 6. Software builds prompt
        prompt = build_generation_prompt(policy, self.memory.get_profile(), self.memory.get_last_bot_message())

        # 7. LLM generates reply
        reply = llm_service.generate_reply(prompt, user_message)

        # 8. Software updates memory
        self.memory.set_last_bot_message(reply)
        self.memory.save()

        return reply
    
#Center for all things,Extracts the entered i/p by calling extract func in llm_service.py,Updates the student memory.json file using the funcs present in the student_memory.py,,,and then computes the state by statemanager.py which actually takes the student_mmory.json as an i/p and then considers the priority mentioned in the config.py and calls memeory.get_prof and mem.get_ref fields to read the data,,and then goes thriugh the priority and sees the current extrated data and then keeps them in the appropirate places of known fields,missing fields,refused fields and gets priority fields and checks whether the prof is rich enough or not,,and then this whole dict of(known,refused,missed,priority ,rich enough) goes to the retirever.py to build the query that gets the best policy match,,,mean while the llm service also does the classifcian of siitaution from the present user msg,and bots msg from the present situations,from these we will get the best policy,,and then sw builds the prompt by llm using the best policy ,std prof and the last bot msg,from prompt builder file ,,,and then llm genertes the reply and then saved in the memory
#tHE std memory.json is jst to store,,the prof entered,,,and the state_manager,,,is to get the state form the stored info,,,like which all are missing which all are refused etc like these