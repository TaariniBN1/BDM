# app/routes.py
from flask import Blueprint, request, jsonify
from app.services import ai_service
from app.models import Template
import json

api = Blueprint('api', __name__, url_prefix='/api')

@api.route('/templates', methods=['GET'])
def get_templates():
    templates = Template.query.all()
    return jsonify([{"id": t.id, "name": t.template_name} for t in templates])

@api.route('/documents/from-template', methods=['POST'])
def create_document_from_template():
    data = request.get_json()
    template_id = data.get('template_id')
    template = Template.query.get(template_id)
    if not template:
        return jsonify({"error": "Template not found"}), 404
    
    # Return the clauses in their predefined order
    clauses = [{"id": c.id, "name": c.clause_name, "content": c.content} for c in template.clauses]
    return jsonify({"template_name": template.template_name, "clauses": clauses})

@api.route('/suggestions/next-clause', methods=['POST'])
def suggest_clause():
    data = request.get_json()
    context = data.get('context')
    if not context:
        return jsonify({"error": "Context is required"}), 400
    
    suggestions_text = ai_service.suggest_next_clauses(context)
    try:
        # We need to parse the JSON string returned by the LLM
        suggestions_json = json.loads(suggestions_text.strip("`json\n"))
        return jsonify(suggestions_json)
    except json.JSONDecodeError:
        return jsonify({"error": "Failed to parse AI response"}), 500

@api.route('/suggestions/rephrase', methods=['POST'])
def rephrase():
    data = request.get_json()
    text = data.get('text')
    tone = data.get('tone', 'more professional') # default tone
    if not text:
        return jsonify({"error": "Text is required"}), 400
        
    rephrasings_text = ai_service.rephrase_clause(text, tone)
    try:
        rephrasings_json = json.loads(rephrasings_text.strip("`json\n"))
        return jsonify(rephrasings_json)
    except json.JSONDecodeError:
        return jsonify({"error": "Failed to parse AI response"}), 500