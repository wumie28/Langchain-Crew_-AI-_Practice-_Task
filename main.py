import os 
import dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv ()
API_KEY = os.getenv("GROQ_API_KEY")



# initialize llm
LLM = ChatGroq(
    model = "meta-llama/llama-4-scout-17b-16e-instruct" ,
    temperature =0.7,
    api_key = API_KEY
)

# create prompt template
template =ChatPromptTemplate.from_messages ([

("system", "you are a {role}. Reply in a {tone} tone"),
 ("human","{question}")

])

chain= template  | LLM

result = chain.invoke ({
"role"  :"strict subject teacher",
"tone"  : "formal",
"question" : "what is gravity?"

})

print (result.content)

