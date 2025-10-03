# backend/run.py
import os
from app import create_app

# This file's only job is to create the app instance.
# The 'flask' command will automatically find and use this 'app' object.
config_name = os.getenv('FLASK_CONFIG', 'default')
app = create_app(config_name)
