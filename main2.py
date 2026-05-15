import os 
import dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv ()
API_KEY = os.getenv("GROQ_API_KEY")

# initialize llm
llm = ChatGroq(
    model = "llama-3.1-8b-instant" ,
    temperature =0.7,
    api_key = API_KEY
)

parser =StrOutputParser()

idea_prompt = ChatPromptTemplate.from_template(
"Write a Python function that {task}. Return only the code."

)  
outline_prompt =ChatPromptTemplate.from_template(

"Add a docstring and inline comments to this Python function function:\n\n{code}"

)  
from langchain_core.runnables import RunnablePassthrough


full_chain = (
    {
        "code": idea_prompt | llm | parser
    }
    | RunnablePassthrough.assign(
        output=(
            outline_prompt
            |llm
            |parser
        )
    )
)

result = full_chain.invoke({
"task": "calculates the factorial of a number"
})

print(result)