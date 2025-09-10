# Development Environment Setup Instructions

## Prerequisites
Before setting up the development environment, ensure you have the following installed on your machine:

- Node.js (version 14 or higher)
- Python (version 3.8 or higher)
- Docker and Docker Compose
- PostgreSQL (or any other database you plan to use)
- Git

## Setting Up the Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install the frontend dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file based on the `.env.local.example` template and configure your environment variables.

4. Start the frontend development server:
   ```bash
   npm run dev
   ```

## Setting Up the Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the backend dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on the `.env.example` template and configure your environment variables.

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Running the Application with Docker

1. Ensure Docker is running on your machine.

2. Navigate to the root of the project directory:
   ```bash
   cd facial-attendance-system
   ```

3. Start the application using Docker Compose:
   ```bash
   docker-compose up --build
   ```

## Accessing the Application

- The frontend will be available at `http://localhost:3000`.
- The backend API will be available at `http://localhost:8000`.

## Additional Notes

- Make sure to check the individual service documentation for any specific configurations or additional setup steps.
- For testing, navigate to the backend directory and run:
  ```bash
  pytest
  ```

This setup guide should help you get started with the development environment for the Facial Authenticated Attendance System with Geolocation Restriction.