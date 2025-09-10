#!/bin/bash

# Linting for frontend and backend code

# Linting frontend code
echo "Linting frontend code..."
cd frontend
npm run lint

# Linting backend code
echo "Linting backend code..."
cd ../backend
flake8 . 

echo "Linting completed."