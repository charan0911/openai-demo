from langchain_community.chat_models import ChatOllama
from langchain.prompts import PromptTemplate
import streamlit as st
st.title("Interview Tips")



llm=ChatOllama(model="mistral")
#prompt_template=PromptTemplate.from_template("What are the features of this {product} in this {company}")
prompt_template=PromptTemplate(input_variables=["company","position","strengths","weakness"],
                                 template="""You are a carrer coach. Provide tailored interview tips for the position 
                                 of {position} at {company}.
                                 Highlight your strengths in {strengths} and prepare for questions
                                 about your weakness in {weakness}""")

company=st.text_input("Company Name")
position=st.text_input("Position Title")
strengths=st.text_area("Your Strengths", height=100)
weakness=st.text_area("Your Weakness",height=100)

if company and position and strengths and weakness:
    question = prompt_template.format(company=company,
                                      position=position,
                                      strengths=strengths,
                                      weakness=weakness)
    response=llm.invoke(question)
    st.write(response.content)
