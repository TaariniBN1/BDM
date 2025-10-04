# app/genai_service.py
import os
from core.document_ai_model import DocumentAIModel

class GenAIService:
    def __init__(self):
        self.ai_model = DocumentAIModel(api_key=os.getenv('OPENAI_API_KEY'))
    
    def generate_clause(self, topic: str, category: str, context: str = ""):
        """Generate a clause using our GenAI model"""
        return self.ai_model.generate_clause(topic, category, context)
    
    def generate_document(self, template_id: str, clause_ids: list, style: str = "formal", variables: dict = None):
        """Generate a complete document"""
        return self.ai_model.generate_document(
            template_id=template_id,
            clauses=clause_ids,
            style=style,
            variables=variables or {}
        )

# Create singleton instance
genai_service = GenAIService()