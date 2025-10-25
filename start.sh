#!/bin/bash

# Activate the virtual environment
source ~/.pyenv/versions/kmeeraj-backend/bin/activate

# Start the FastAPI server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
