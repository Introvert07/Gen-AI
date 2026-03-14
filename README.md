CineSage AI: Structured Metadata Extraction 🎬
CineSage AI is a specialized Generative AI tool designed to transform unstructured movie descriptions into clean, validated, and structured metadata. By leveraging Mistral AI and LangChain, the system extracts key entities like cast, directors, and genres while ensuring data integrity through Pydantic validation.

🚀 Key Features
Structured Information Extraction: Automatically identifies Movie Name, Release Year, Director, Cast, and Genre from raw paragraphs.

Data Validation: Uses Pydantic models to ensure every extraction meets strict schema requirements (e.g., proper data types for ratings and years).

Automated Summarization: Generates high-level executive summaries of film narratives.

Modern Streamlit Interface: A responsive, user-friendly UI for real-time extraction and JSON visualization.

Multi-Personality Engine: Includes experimental "Personality Modes" (Angry, Funny, Sad) to demonstrate prompt engineering versatility.

🛠️ Tech Stack
Language Model: Mistral AI (mistral-small-2506).

Framework: LangChain (LCEL - LangChain Expression Language).

UI/UX: Streamlit.

Data Layer: Pydantic.

Environment Management: uv & python-dotenv.