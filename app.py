from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()


os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY') # type: ignore
os.environ['LANGCHAIN_TRACING_V2'] = os.getenv('LANGCHAIN_TRACING_V2') # type: ignore
os.environ['LANGCHAIN_PROJECT'] = os.getenv('LANGCHAIN_PROJECT_NAME') # type: ignore



prompt = ChatPromptTemplate.from_messages(

    [ ("system" , "You are a helpful assistant. Provide answers to the questions asked" ) , 
     ("user" , "Question : {question}" )

    ]
    
)




st.title("Langchain Q&A Demo with Langchain & Ollama")

input_text = st.text_input("Enter your question")


llm = ChatOllama(model= "llama3.2:latest")

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_text :
    st.write( chain.invoke({"question" : input_text}) )









