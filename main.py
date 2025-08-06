from fastapi import FastAPI, Body, HTTPException
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from sklearn.metrics.pairwise import cosine_similarity
from langchain.docstore.document import Document
import json
import os
from pydantic import BaseModel
from dotenv import load_dotenv  # Add this import

load_dotenv()  # Load environment variables from .env

app = FastAPI()

# Load employee data
with open("data\employees.json", "r") as f:
    employees = json.load(f)["employees"]

# Create text representations for each employee
documents = []
doc_texts = []
for emp in employees:
    text = f"Name: {emp['name']}, Skills: {', '.join(emp['skills'])}, Experience: {emp['experience_years']} years, Projects: {', '.join(emp['projects'])}, Availability: {emp['availability']}"
    documents.append(Document(page_content=text, metadata={"id": emp["id"]}))
    doc_texts.append(text)

# Set up Google Generative AI Embeddings
query_embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    task_type="RETRIEVAL_QUERY",
    google_api_key=os.environ.get("GOOGLE_API_KEY")  # Add this line
)
doc_embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    task_type="RETRIEVAL_DOCUMENT",
    google_api_key=os.environ.get("GOOGLE_API_KEY")  # Add this line
)

# Precompute document embeddings
doc_embeds = doc_embeddings.embed_documents(doc_texts)

# Set up ChatGoogleGenerativeAI LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    google_api_key=os.environ.get("GOOGLE_API_KEY")  # Add this line
)

class QueryRequest(BaseModel):
    query: str

@app.post("/chat")
def chat(request: QueryRequest = Body(...)):
    try:
        # Embed the query
        q_embed = query_embeddings.embed_query(request.query)

        # Compute cosine similarities
        similarities = [cosine_similarity([q_embed], [d])[0][0] for d in doc_embeds]

        # Get top-3 most similar documents
        top_indices = sorted(range(len(similarities)), key=lambda i: similarities[i], reverse=True)[:3]
        search_results = [documents[i] for i in top_indices if similarities[i] > 0.0]
        employee_profiles = "\n".join([doc.page_content for doc in search_results])

        if not search_results:
            generated_text = "I'm sorry, I couldn't find any employees that match your query."
        else:
            prompt = (
                f"Based on the query: '{request.query}', here are the most relevant employees:\n{employee_profiles}\n"
                "Please provide a natural language response recommending these employees."
            )
            generated_text = llm.invoke(prompt)
            if isinstance(generated_text, dict) and "content" in generated_text:
                generated_text = generated_text["content"]

        return generated_text  # Return plain text, not JSON
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.get("/")
def read_root():
    return {"message": "HR Resource Query Chatbot API"}