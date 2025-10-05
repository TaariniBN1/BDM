from flask import Flask
from flask_cors import CORS
from config import config
import os
import click
from .extensions import db, migrate
from app.db_utils.seeder_fixed import seed_database  # use fixed seeder

def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv('FLASK_CONFIG', 'default')

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

    from .routes import api as api_blueprint
    app.register_blueprint(api_blueprint)

    from . import models

    @app.cli.command("seed-db")
    def seed_db_command():
        with app.app_context():  # ensure app context
            seed_database()
            click.echo("Database seeding completed successfully.")

    return app

app = create_app()
