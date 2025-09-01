from langchain.chat_models import init_chat_model
from langchain.prompts import load_prompt
import streamlit as st

model = init_chat_model("gemini-2.5-flash", 
        model_provider="google_vertexai"                        
)

st.header('Dynamic Prompt')


user_age = st.selectbox("Select Your Age:", ["Select..", "3 to 4", "5 to 7", "7 to 9"])
topic = st.selectbox("Select the topic:", ["Select..", "addition", "subtraction", "Multiplication", "Division"])
length = st.selectbox("Select the output length:", ["Select..", "1 paragraph", "2 paragraph", "3 paragraph"])

template = load_prompt('3_template.json')

chain = template | model
result = chain.invoke({
        'user_age':user_age,
        'topic':topic,
        'length':length
        }                
    )

if st.button("Submit"):
    st.write(result.content)


