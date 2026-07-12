import streamlit as st
from conversation.conversation_manager import ConversationManager
from conversation.state_manager import compute_state
from recommendation.recommender import get_recommendations

st.set_page_config(page_title="CareerSetu", page_icon="🎓")
st.title("🎓 CareerSetu")

# Initialize session state
if "manager" not in st.session_state:
    st.session_state.manager = ConversationManager()
    st.session_state.chat_history = []
    st.session_state.recommendations_shown = False

manager = st.session_state.manager

# Display chat history
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(message)

# Chat input (only show if recommendations haven't been given yet)
if not st.session_state.recommendations_shown:
    user_input = st.chat_input("Type your message...")

    if user_input:
        st.session_state.chat_history.append(("user", user_input))
        with st.chat_message("user"):
            st.write(user_input)

        with st.spinner("Thinking..."):
            reply = manager.handle_message(user_input)

        st.session_state.chat_history.append(("assistant", reply))
        with st.chat_message("assistant"):
            st.write(reply)

        # Check automatically if the profile is now rich enough to recommend
        state = compute_state(manager.memory)

        if state["is_rich_enough"] and not state["missing_fields"]:
            with st.spinner("Finding matching pathways for you..."):
                profile = manager.memory.get_profile()
                recommendations = get_recommendations(profile, top_n=5)

            rec_lines = ["Based on what you've shared, here are some pathways that could suit you:\n"]
            for i, rec in enumerate(recommendations, 1):
                rec_lines.append(f"**{i}. {rec['pathway']}**")

            rec_message = "\n\n".join(rec_lines)

            st.session_state.chat_history.append(("assistant", rec_message))
            with st.chat_message("assistant"):
                st.write(rec_message)

            st.session_state.recommendations_shown = True
            st.rerun()
else:
    st.info("Conversation complete. Refresh the page to start over with a new student.")