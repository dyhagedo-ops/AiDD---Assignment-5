#!/bin/bash

echo "Installing Flask dependencies..."
pip3 install -r requirements.txt

echo "Starting Flask application..."
echo "Visit http://localhost:5000 to view your website"
python3 app.py
