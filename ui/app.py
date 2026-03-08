import streamlit as st
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from config.llm import create_llm

st.set_page_config(page_title="AShare Agent Chat", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = "你是 A 股宏观策略与量化投研专家，回答要简洁、可操作。"

if "model" not in st.session_state:
    st.session_state.model = "qwen-turbo"

with st.sidebar:
    st.session_state.model = st.text_input("模型", st.session_state.model)
    st.session_state.system_prompt = st.text_area("系统提示词", st.session_state.system_prompt, height=160)
    if st.button("清空对话"):
        st.session_state.messages = []

st.title("A-Share Fundamental Agent Chat")

for msg in st.session_state.messages:
    role = msg["role"]
    with st.chat_message(role):
        st.markdown(msg["content"])

user_input = st.chat_input("请输入你的问题")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    llm = create_llm(model=st.session_state.model, temperature=0)
    messages = [SystemMessage(content=st.session_state.system_prompt)]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))

    response = llm.invoke(messages)
    st.session_state.messages.append({"role": "assistant", "content": response.content})
    with st.chat_message("assistant"):
        st.markdown(response.content)