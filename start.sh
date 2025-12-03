#!/bin/bash

# Start the bsv-mcp server in the background
echo "Starting bsv-mcp server..."
bsv-mcp &> /app/bsv-mcp.log &

# Wait for the server to start
sleep 5

# Run Django migrations
echo "Running Django migrations..."
python3 manage.py migrate

# Start the Django development server
echo "Starting Django development server..."
python3 manage.py runserver 0.0.0.0:8000
