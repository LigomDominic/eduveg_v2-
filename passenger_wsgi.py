"""
WSGI entry point for cPanel deployment
This file is used by Passenger (cPanel Python App) to serve the Flask application
"""
import sys
import os

# Add the application directory to Python path
application_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, application_dir)

# Activate virtual environment if it exists
venv_path = os.path.join(application_dir, 'venv', 'bin', 'activate_this.py')
if os.path.exists(venv_path):
    exec(open(venv_path).read(), {'__file__': venv_path})

# Change to application directory
os.chdir(application_dir)

# Import the Flask application
from app import app

# Passenger expects 'application' variable
application = app

if __name__ == "__main__":
    application.run()

