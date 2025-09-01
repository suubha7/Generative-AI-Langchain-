from utils import get_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = get_chat_model()

messages =[
    SystemMessage(content="You are a helpful Assistant."),
    HumanMessage(content="Tell me about Cricket in india in one line?")
]


responce = llm.invoke(messages)
messages.append(AIMessage(content=responce.content))

print(messages)