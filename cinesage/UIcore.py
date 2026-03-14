import streamlit as st
import os
from typing import List, Optional
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

# 1. Setup Environment
load_dotenv()
st.set_page_config(page_title="CineSage AI", page_icon="🎬", layout="wide")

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
@st.cache_resource
def init_chain():
    model = ChatMistralAI(model='mistral-small-2506', temperature=0)
    parser = PydanticOutputParser(pydantic_object=Movie)
    prompt = ChatPromptTemplate.from_messages([
        ('system', "Extract movie information from the paragraph.\n{format_instructions}"),
        ("human", "{paragraph}")
    ])
    return prompt | model | parser, parser

chain, parser = init_chain()

# --- UI RENDER ---

st.title("🎬 CineSage AI")
st.caption("Extract structured metadata from movie descriptions instantly.")

# Sidebar for controls
with st.sidebar:
    st.header("Settings")
    st.info("Model: Mistral Small")
    if st.button("Reset Application", use_container_width=True):
        st.rerun()

# Main Interface
para = st.text_area(
    "Paste Movie Description", 
    height=200, 
    placeholder="Enter a paragraph about a movie here..."
)

if st.button("Extract Metadata", type="primary"):
    if para:
        try:
            with st.status("Analyzing text...", expanded=True) as status:
                st.write("Connecting to Mistral AI...")
                movie_data = chain.invoke({
                    "paragraph": para,
                    "format_instructions": parser.get_format_instructions()
                })
                status.update(label="Extraction Complete!", state="complete", expanded=False)
            
            # Display Results in a clean grid
            st.divider()
            data_points = movie_data.model_dump()
            
            col1, col2 = st.columns([1, 1], gap="large")
            
            with col1:
                st.subheader("Key Details")
                # Using metrics for a modern dashboard look
                c1, c2 = st.columns(2)
                c1.metric("Title", data_points['title'])
                c2.metric("Release Year", data_points['release_year'] or "N/A")
                
                st.write(f"**Director:** {data_points['director'] or 'Unknown'}")
                st.write(f"**Genres:** {', '.join(data_points['genre'])}")
                st.write(f"**Cast:** {', '.join(data_points['cast'])}")
                if data_points['rating']:
                    st.slider("IMDb Rating", 0.0, 10.0, float(data_points['rating']), disabled=True)

            with col2:
                st.subheader("Raw JSON Output")
                st.json(data_points)

            st.subheader("Executive Summary")
            st.info(movie_data.summary)
                
        except Exception as e:
            st.error(f"Error during extraction: {str(e)}")
    else:
        st.warning("Please enter some text before clicking extract.")

st.divider()
st.caption("Powered by LangChain & Mistral AI")