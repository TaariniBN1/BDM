#  app/services/ai_service.py
import os
import google.generativeai as genai
import chromadb
from sentence_transformers import SentenceTransformer
from app.models import Clause

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
gemini_model = genai.GenerativeModel('gemini-1.5-flash')

# Initialize ChromaDB client and embedding model
chroma_client = chromadb.Client()

# -- DELETED --
# The problematic line that was here has been removed.
# clause_collection = chroma_client.get_collection(name="clauses")

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def get_relevant_clauses(query_text, n_results=3):
    """Finds relevant clauses from Vector DB based on a query."""
    
    # -- ADDED --
    # Get the collection here, inside the function.
    # This ensures it only runs when needed, not on initial app load.
    try:
        clause_collection = chroma_client.get_collection(name="clauses")
    except Exception as e:
        print(f"Could not get ChromaDB collection. Was the database seeded? Error: {e}")
        # Return an empty list if the collection doesn't exist, preventing a crash.
        return []

    query_embedding = embedding_model.encode([query_text]).tolist()
    results = clause_collection.query(
        query_embeddings=query_embedding,
        n_results=n_results
    )
    
    # Handle cases where no results are found
    if not results['ids'] or not results['ids'][0]:
        return []

    # The result contains IDs, we need to fetch the full clause from PostgreSQL
    clause_ids = results['ids'][0]
    relevant_clauses = Clause.query.filter(Clause.id.in_(clause_ids)).all()
    return relevant_clauses

def suggest_next_clauses(document_context: str):
    """
    Suggests the next logical clauses to add based on the current document context.
    This uses the RAG (Retrieval-Augmented Generation) pattern.
    """
    # 1. Retrieval: Find relevant clauses from our library using Vector Search
    relevant_clauses = get_relevant_clauses(document_context, n_results=3)
    retrieved_context = "\n\n".join([f"Clause Name: {c.clause_name}\nContent: {c.content}" for c in relevant_clauses])

    # 2. Augmentation & Generation: Build a prompt and call Gemini
    prompt = f"""
    You are an expert HR assistant helping to draft a business document.
    The user is currently editing a document with the following context:
    ---
    {document_context}
    ---

    Based on the document context, suggest the next 3 logical clauses to add.
    I have retrieved some potentially relevant clauses from our company's library:
    ---
    {retrieved_context if relevant_clauses else "No relevant clauses were found in the library."}
    ---

    Analyze both the document context and the retrieved clauses. Provide your suggestions in a structured JSON format.
    Each suggestion should include a 'title' for the clause and a 'reason' why it's a good next step.
    For example:
    {{
      "suggestions": [
        {{ "title": "Add 'Benefits' Clause", "reason": "After discussing compensation, it is standard to outline employee benefits." }},
        {{ "title": "Add 'Confidentiality' Clause", "reason": "It is a crucial legal protection to include in any offer." }}
      ]
    }}
    """
    
    response = gemini_model.generate_content(prompt)
    return response.text

def rephrase_clause(clause_text: str, tone: str):
    """Rephrases a given text to match a specified tone."""
    prompt = f"""
    You are an expert copy editor. Rephrase the following text to have a "{tone}" tone.
    Provide 3 alternative versions in a structured JSON format.

    Original Text:
    ---
    {clause_text}
    ---

    JSON Output Format:
    {{
      "rephrasings": [
        {{ "version": "Alternative 1..." }},
        {{ "version": "Alternative 2..." }},
        {{ "version": "Alternative 3..." }}
      ]
    }}
    """
    response = gemini_model.generate_content(prompt)
    return response.text
