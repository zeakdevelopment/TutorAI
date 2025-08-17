#!/bin/bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "Environment ready!"
echo "Now copy env.example to .env and add your OpenAI API key:"
echo "cp env.example .env"
echo "Edit .env with your actual API key"
