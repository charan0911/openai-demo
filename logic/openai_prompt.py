from langchain_community.chat_models import ChatOllama
from langchain.prompts import PromptTemplate
import streamlit as st
st.title("Find your answer")



llm=ChatOllama(model="mistral")
#prompt_template=PromptTemplate.from_template("What are the features of this {product} in this {company}")
prompt_template=PromptTemplate(input_variables=["product","company"],
                                 template="What are the features of this {product} in this {company}")

product=st.text_input("Enter the product")
company=st.text_input("Enter the company")

if product or company:
    question = prompt_template.format(product=product,
                                     company=company)
    response=llm.invoke(question)
    st.write(response.content)
