# Deployment Guide for Facial Authenticated Attendance System with Geolocation Restriction

## Introduction
This document provides instructions for deploying the Facial Authenticated Attendance System with Geolocation Restriction. The deployment process involves setting up the frontend and backend applications, configuring the database, and ensuring that all services are running smoothly.

## Prerequisites
Before deploying the application, ensure that you have the following installed:
- Docker
- Docker Compose
- Python 3.8 or higher
- Node.js and npm
- PostgreSQL or any other supported database

## Deployment Steps

### 1. Clone the Repository
Clone the repository to your local machine:
```bash
git clone https://github.com/yourusername/facial-attendance-system.git
cd facial-attendance-system
```

### 2. Set Up Environment Variables
Copy the example environment variable files and update them with your configurations:
```bash
cp .env.example .env
cp backend/.env.example backend/.env
```
Edit the `.env` files to set your database credentials and other necessary configurations.

### 3. Build and Start the Services
Use Docker Compose to build and start the services:
```bash
docker-compose up --build
```
This command will build the frontend and backend images and start the containers.

### 4. Database Migration
Run the database migrations to set up the initial schema:
```bash
docker-compose exec backend alembic upgrade head
```

### 5. Access the Application
Once the services are running, you can access the application:
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000/api/v1`

### 6. Testing the Deployment
After deployment, ensure that all functionalities are working as expected. Test the following:
- User registration and login
- Attendance marking
- Admin functionalities
- Notifications

### 7. Stopping the Services
To stop the services, run:
```bash
docker-compose down
```

## Troubleshooting
If you encounter any issues during deployment, check the logs for each service:
```bash
docker-compose logs frontend
docker-compose logs backend
```
Make sure to resolve any errors indicated in the logs.

## Conclusion
Following these steps will help you successfully deploy the Facial Authenticated Attendance System with Geolocation Restriction. For further assistance, refer to the documentation or contact the support team.