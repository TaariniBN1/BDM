# app/models.py
from flask_sqlalchemy import SQLAlchemy
import uuid

db = SQLAlchemy()

# Association table for the many-to-many relationship between templates and clauses
template_clauses = db.Table('template_clauses',
    db.Column('template_id', db.String(36), db.ForeignKey('templates.id'), primary_key=True),
    db.Column('clause_id', db.String(36), db.ForeignKey('clauses.id'), primary_key=True),
    db.Column('display_order', db.Integer, nullable=False)
)

class Clause(db.Model):
    __tablename__ = 'clauses'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    clause_name = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100))
    is_standard = db.Column(db.Boolean, default=True)

class Template(db.Model):
    __tablename__ = 'templates'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    template_name = db.Column(db.String(255), unique=True, nullable=False)
    description = db.Column(db.Text)
    # Relationship to access clauses linked to this template
    clauses = db.relationship('Clause', secondary=template_clauses, lazy='subquery',
        backref=db.backref('templates', lazy=True), order_by="template_clauses.c.display_order")