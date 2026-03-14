import os
from typing import List, Optional
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

# 1. Setup Environment
load_dotenv()

# 2. Define Schema
class Movie(BaseModel):
    title: str 
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

# 3. Initialize Components
model = ChatMistralAI(model='mistral-small-2506', temperature=0)
parser = PydanticOutputParser(pydantic_object=Movie)

# 4. Create Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ('system', "Extract movie information from the paragraph.\n{format_instructions}"),
    ("human", "{paragraph}")
])

# 5. Build the Chain
# This pipes the prompt to the model and then directly to the parser
chain = prompt | model | parser

# 6. Execution
para = input("Give your paragraph: ")

if para:
    try:
        # The chain automatically handles prompt.invoke and parser.parse
        movie_data = chain.invoke({
            "paragraph": para,
            "format_instructions": parser.get_format_instructions()
        })

        # --- THE FIX: Convert Pydantic Object to JSON String ---
        print("\n--- JSON OUTPUT ---")
        print(movie_data.model_dump_json(indent=4))
        
        # Alternatively, if you want a Python Dictionary:
        # movie_dict = movie_data.model_dump()
        # print(movie_dict["title"])

    except Exception as e:
        print(f"An error occurred: {e}")