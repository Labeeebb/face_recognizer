# Comprehensive Documentation for Facial Authenticated Attendance System with Geolocation Restriction

## Overview
The Facial Authenticated Attendance System with Geolocation Restriction is a web application designed to streamline attendance tracking using facial recognition technology. This system not only ensures accurate attendance records but also incorporates geolocation restrictions to enhance security and compliance.

## Features
- **Facial Recognition**: Utilizes advanced facial recognition algorithms to authenticate users during the login process.
- **Geolocation Verification**: Ensures that attendance can only be marked from authorized locations.
- **User Management**: Admins can create, edit, and manage user accounts efficiently.
- **Attendance Tracking**: Users can mark their attendance and view their history.
- **Leave Management**: Users can apply for leaves and track their leave history.
- **Reporting**: Admins can generate attendance reports and export them for further analysis.
- **Notifications**: Users receive notifications for important updates and alerts.

## Technology Stack
- **Frontend**: Built with Next.js, utilizing React for building user interfaces and Tailwind CSS for styling.
- **Backend**: Developed using FastAPI, providing a robust API for handling requests and managing data.
- **Database**: Utilizes a relational database for storing user and attendance data.
- **Deployment**: Supports Docker for containerization and Kubernetes for orchestration.

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/your-repo/facial-attendance-system.git
   ```
2. Navigate to the project directory:
   ```
   cd facial-attendance-system
   ```
3. Set up the environment variables by copying the example files:
   ```
   cp .env.example .env
   cp frontend/.env.local.example frontend/.env.local
   ```
4. Install dependencies for the backend:
   ```
   cd backend
   pip install -r requirements.txt
   ```
5. Install dependencies for the frontend:
   ```
   cd frontend
   npm install
   ```
6. Start the application using Docker Compose:
   ```
   docker-compose up
   ```

## Usage
- Access the application through your web browser at `http://localhost:3000`.
- Users can register, log in, and manage their profiles.
- Admins can access the admin dashboard to manage users and view reports.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.