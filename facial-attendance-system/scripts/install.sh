#!/bin/bash

# Install dependencies for the frontend
cd frontend
npm install

# Install dependencies for the backend
cd ../backend
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Seed the database with initial data
psql -U <username> -d <database_name> -f ../database/init.sql
psql -U <username> -d <database_name> -f ../database/seed_data.sql

# Start the development servers
cd ../frontend
npm run dev &

cd ../backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &

echo "Development environment setup complete."