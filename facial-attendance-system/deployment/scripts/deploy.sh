#!/bin/bash

# Deploy the Facial Authenticated Attendance System with Geolocation Restriction

# Set environment variables
export $(cat ../.env.example | xargs)

# Build and run the Docker containers
docker-compose up --build -d

# Wait for the services to be ready
echo "Waiting for services to be ready..."
sleep 10

# Run database migrations
echo "Running database migrations..."
docker-compose exec backend alembic upgrade head

# Seed the database with initial data
echo "Seeding the database..."
docker-compose exec backend python -m backend.app.utils.export_utils seed_data

# Display the status of the services
docker-compose ps

echo "Deployment completed successfully!"