from langchain_core.output_parsers import PydanticOutputParser 
from pydantic import BaseModel, Field
from typing import List
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")


class NewsArticle(BaseModel) :
    headline : str = Field (description="The article headline")
    topic : str = Field (description = "Main topic in one word")
    summary :str = Field (description = "One sentence summary")
    is_breaking : bool = Field(description ="Whether this is breaking news")

Parser =PydanticOutputParser(pydantic_object=NewsArticle)

llm = ChatGroq(
    model = "llama-3.1-8b-instant" ,
    temperature =0.7,
    api_key = API_KEY
    
)

explain_chain=(

    ChatPromptTemplate.from_template(
    "Scientists at MIT announced today a major breakthrough in battery technology. "
    "The new solid-state battery charges in under 5 minutes and holds 3x more energy. "
    "This could revolutionise electric vehicles by end of 2026."
)

    |llm
    |Parser
)
result =explain_chain.invoke({})

print (result)

