import streamlit as st
from Agent import SearchAgent

st.set_page_config(page_title="Varanasi",layout="wide")
st.title("Varanasi+Llama3.1 Agent")
st.caption("Lalalalalalalala try to grab something.")
if "agent" not in st.session_state:
    st.session_state.agent=SearchAgent()
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

for chat in st.session_state.chat_history:
  with st.chat_message(chat["role"]):
     st.write(chat["content"])

if prompt:=st.chat_input("Ask about the recent events..."):
   st.session_state.chat_history.append({"role":"user","content":prompt})
   with st.chat_message("user"):
     st.write(prompt)

   with st.chat_message("Assistant"):
     with st.spinner("Agent is searching and thinking..."):
         try:
                response=st.session_state.agent.run(prompt)
                st.write(response)
                st.session_state.chat_history.append({"role":"Assistant","content":response})
         except Exception as e:
                st.error(f"Error: {e}")


