# backend/app/db_utils/seeder.py
import chromadb
from sentence_transformers import SentenceTransformer
from app.extensions import db
from app.models import Clause, Template, template_clauses
import uuid

OFFER_LETTER_CLAUSES = [
    {"name": "Job Title and Position", "content": "You will be employed in the position of {{job_title}}.", "category": "Role"},
    {"name": "Compensation", "content": "Your starting annual gross salary will be {{salary}}, payable in monthly installments.", "category": "Compensation"},
    {"name": "Start Date", "content": "Your employment will commence on {{start_date}}.", "category": "Logistics"},
    {"name": "Confidentiality Agreement", "content": "As an employee, you will have access to confidential information... You agree not to disclose this information.", "category": "Legal"},
    {"name": "At-Will Employment", "content": "Your employment is on an 'at-will' basis, meaning either you or the Company can terminate it at any time.", "category": "Legal"},
    {"name": "Benefits", "content": "You will be eligible for the Company's standard benefits package, which includes health insurance, paid time off, and retirement plans.", "category": "Compensation"}
]

def seed_database():
    print("Seeding database...")
    # NOTE: db.drop_all() and db.create_all() have been removed.
    # Schema management is now handled ONLY by 'flask db upgrade'.

    # Check if data already exists to prevent re-seeding
    if Template.query.first():
        print("Database already seeded. Skipping.")
        return

    # 1. Seed SQL Database (SQLite)
    created_clauses = []
    for clause_data in OFFER_LETTER_CLAUSES:
        clause = Clause(
            id=str(uuid.uuid4()),
            clause_name=clause_data["name"],
            content=clause_data["content"],
            category=clause_data["category"]
        )
        db.session.add(clause)
        db.session.flush()
        created_clauses.append(clause)

    offer_template = Template(id=str(uuid.uuid4()), template_name="Standard Offer Letter", description="Company's standard job offer letter.")
    db.session.add(offer_template)
    db.session.flush()
    
    for i, clause in enumerate(created_clauses):
        stmt = template_clauses.insert().values(template_id=offer_template.id, clause_id=clause.id, display_order=i + 1)
        db.session.execute(stmt)
        
    db.session.commit()
    print("SQL database (SQLite) seeded successfully.")

    # 2. Seed ChromaDB (Vector DB)
    chroma_client = chromadb.Client() 
    try:
        chroma_client.delete_collection(name="clauses")
    except Exception:
        pass 
        
    collection = chroma_client.create_collection(name="clauses")
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2') 

    all_clauses = Clause.query.all()
    clause_contents = [c.content for c in all_clauses]
    clause_ids = [c.id for c in all_clauses]

    embeddings = embedding_model.encode(clause_contents).tolist()
    
    collection.add(
        embeddings=embeddings,
        documents=clause_contents,
        ids=clause_ids
    )
    print("ChromaDB seeded successfully.")

