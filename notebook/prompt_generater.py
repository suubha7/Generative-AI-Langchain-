from langchain_core.prompts import PromptTemplate
prompt_template = PromptTemplate(
    template=""" 
    You are a helpful assistant.
    The user is {user_age} years old.

    Write about the topic: "{topic}".

    Make the explanation {length} in detail,
    and ensure it is age-appropriate.
    """,
    input_variables=['user_input','topic','length']
    
)

prompt_template.save("./3_template.json")