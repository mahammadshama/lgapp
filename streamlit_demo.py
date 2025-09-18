from langchain_openai import ChatOpenAI
import streamlit as st

st.title("Ask Anything")

with st.sidebar:
    st.title("Provide your API key")
    OPENAI_API_KEY = st.text_input("OpenAI API Key",type ="password")
if not OPENAI_API_KEY:
    st.info("Enter your OPENAI API Key to Continue")
    st.stop()






llm = ChatOpenAI(model="gpt-3.5-turbo")


question = st.text_input("enter the question:")


if question:
    response = llm.invoke(question)
    st.write(response.content)

