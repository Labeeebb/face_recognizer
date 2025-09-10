#!/bin/bash

# Run tests for the Facial Authenticated Attendance System

# Navigate to the backend directory and run tests
echo "Running backend tests..."
cd backend
pytest tests/

# Navigate to the frontend directory and run tests
echo "Running frontend tests..."
cd ../frontend
npm test

echo "All tests completed."