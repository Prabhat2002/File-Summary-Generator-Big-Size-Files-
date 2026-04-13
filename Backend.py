import os
from dotenv import load_dotenv
import PyPDF2

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# LLM
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    temperature=0.3,
    model="llama-3.3-70b-versatile"
)

# Extract text
def extract_text(uploaded_file):
    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "txt":
        return uploaded_file.read().decode("utf-8")

    elif file_type == "pdf":
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text

    else:
        return None


def generate_summary(text):

    # Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )
    chunks = splitter.split_text(text)
    
    # Prompt for chunk summary
    prompt = PromptTemplate(
        input_variables=["text"],
        template="""
        Summarize the following content in short:
        {text}
        """
        )
    
    chain = prompt | llm | StrOutputParser()
    summaries = []
    # Process each chunk
    for chunk in chunks:
        res = chain.invoke({"text": chunk})
        summaries.append(res)
    # Combine all summaries
    combined_summary = "\n".join(summaries)
    # Final structured summary
    final_prompt = PromptTemplate(
        input_variables=["text"],
        template="""
You are a professional assistant.
Create a structured output:
1. 📌 Summary  
2. 🧠 Key Points  
3. ✅ Action Items  
{text}
"""
    )
    final_chain = final_prompt | llm | StrOutputParser()
    final_result = final_chain.invoke({"text": combined_summary})
    return final_result