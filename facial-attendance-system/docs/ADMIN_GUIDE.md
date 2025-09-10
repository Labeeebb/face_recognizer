# Administrator Guide for Facial Authenticated Attendance System with Geolocation Restriction

## Introduction
This guide is intended for system administrators who are responsible for managing the Facial Authenticated Attendance System. It provides an overview of the system's architecture, configuration, and maintenance tasks.

## System Overview
The Facial Authenticated Attendance System is designed to facilitate attendance tracking using facial recognition technology, with geolocation restrictions to ensure that users are present at designated locations when marking their attendance.

## Prerequisites
- Basic knowledge of Docker and Kubernetes.
- Familiarity with Python and FastAPI for backend management.
- Understanding of Next.js for frontend management.

## Installation
1. **Clone the Repository**
   ```
   git clone https://github.com/your-repo/facial-attendance-system.git
   cd facial-attendance-system
   ```

2. **Set Up Environment Variables**
   - Copy the `.env.example` files in both the frontend and backend directories to `.env` and fill in the required values.

3. **Docker Setup**
   - Ensure Docker and Docker Compose are installed.
   - Run the following command to start the services:
   ```
   docker-compose up --build
   ```

4. **Database Initialization**
   - Run the database initialization script:
   ```
   docker exec -it <backend_container_name> psql -U <db_user> -d <db_name> -f /path/to/init.sql
   ```

## Configuration
- **Frontend Configuration**
  - Modify `frontend/.env.local` to set API endpoints and other frontend-specific configurations.

- **Backend Configuration**
  - Update `backend/app/config.py` for application settings such as database connection strings and security settings.

## User Management
- **Creating Users**
  - Access the admin dashboard at `/admin/users/create` to add new users.

- **Editing Users**
  - Navigate to `/admin/users/edit/[id]` to modify existing user details.

- **User Roles**
  - Assign roles to users to control access to various features of the application.

## Monitoring and Maintenance
- **Logs**
  - Monitor application logs located in the `monitoring/logs` directory.

- **Database Backups**
  - Use the provided backup script in `deployment/scripts/backup.sh` to create regular backups of the database.

- **Updates**
  - Regularly pull updates from the repository and rebuild the Docker containers to ensure the system is up to date.

## Troubleshooting
- Check the logs for any errors during startup or operation.
- Ensure that all environment variables are correctly set.
- Verify that the Docker containers are running and accessible.

## Conclusion
This guide provides a foundational understanding of managing the Facial Authenticated Attendance System. For further assistance, refer to the API documentation and user manual.