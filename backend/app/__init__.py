# backend/app/__init__.py
from flask import Flask
from flask_cors import CORS
from config import config
import os
import click

# Import extensions from the central file
from .extensions import db, migrate
# Import the seeder function
from app.db_utils.seeder import seed_database

def create_app(config_name=None):
    """Application factory function."""
    if config_name is None:
        config_name = os.getenv('FLASK_CONFIG', 'default')

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize extensions with the app instance
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

    # Import and register blueprints
    from .routes import api as api_blueprint
    app.register_blueprint(api_blueprint)
    
    # Import models here to ensure they are known to Flask-Migrate
    from . import models

    # This registers the seed-db command. Flask automatically provides the necessary 'app context'.
    @app.cli.command("seed-db")
    def seed_db_command():
        """Seeds the SQL and Vector databases with initial data."""
        # The 'app' object no longer needs to be passed.
        seed_database() 
        click.echo("Database seeding completed successfully.")

    return app

