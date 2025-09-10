#!/bin/bash

# Start the development environment for the Facial Authenticated Attendance System

# Navigate to the backend directory and start the FastAPI server
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &

# Navigate to the frontend directory and start the Next.js application
cd ../frontend
npm install
npm run dev &

# Wait for both processes to finish
wait