from app import create_app, db
from app.models import Template  # import your model

# Create app instance
app = create_app()

# Run code inside the app context
with app.app_context():
    # Query all Template records
    templates = Template.query.all()
    print("Templates in DB:", templates)
