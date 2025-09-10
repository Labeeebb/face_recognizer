#!/bin/bash

# This script sets up the development environment for the Facial Authenticated Attendance System.

# Step 1: Install dependencies
echo "Installing dependencies..."
pip install -r backend/requirements.txt
cd frontend && npm install && cd ..

# Step 2: Set up the database
echo "Setting up the database..."
mysql -u root -p < database/init.sql
mysql -u root -p < database/seed_data.sql

# Step 3: Run migrations
echo "Running database migrations..."
alembic upgrade head

# Step 4: Start services
echo "Starting services..."
docker-compose up -d

echo "Development environment setup complete!"