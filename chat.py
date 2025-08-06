import streamlit as st

st.set_page_config(page_title="Chat with AI About System Design", page_icon=":robot_face:")

st.title("Chat with AI About System Design")
st.caption("Prepare System Design Interview Questions")

if 'message_list' not in st.session_state:
    st.session_state.message_list = []

for message in st.session_state.message_list:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if user_question := st.chat_input("Ask me anything about system design"):
    with st.chat_message("user"):
        st.write(user_question)
    st.session_state.message_list.append({"role": "user", "content": user_question})
    with st.chat_message("assistant"):
        st.write("Thinking...")