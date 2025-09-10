# Facial Authenticated Attendance System with Geolocation Restriction

This project implements a Facial Authenticated Attendance System that includes geolocation restrictions to ensure accurate attendance tracking. The system is designed to provide a seamless user experience for both employees and administrators.

## Features

- **Facial Recognition**: Utilizes facial recognition technology for secure and efficient attendance marking.
- **Geolocation Verification**: Ensures that attendance is marked only when users are within designated geographical boundaries.
- **User Management**: Admins can create, edit, and manage user accounts.
- **Attendance Tracking**: Users can view their attendance history and statistics.
- **Leave Management**: Users can apply for leave and track their leave history.
- **Notifications**: Users receive notifications for important updates and alerts.

## Technology Stack

- **Frontend**: Built with Next.js and styled using Tailwind CSS.
- **Backend**: Developed using FastAPI for efficient API management.
- **Database**: Utilizes a relational database for storing user and attendance data.
- **Deployment**: Configured for Docker and Kubernetes for easy deployment and scaling.

## Getting Started

### Prerequisites

- Node.js and npm for the frontend
- Python and pip for the backend
- Docker and Docker Compose for containerization

### Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd facial-attendance-system
   ```

2. Set up the backend:
   - Navigate to the `backend` directory and install dependencies:
     ```
     pip install -r requirements.txt
     ```

3. Set up the frontend:
   - Navigate to the `frontend` directory and install dependencies:
     ```
     npm install
     ```

4. Configure environment variables:
   - Copy `.env.example` to `.env` and fill in the required values.

5. Run the application using Docker Compose:
   ```
   docker-compose up
   ```

## Usage

- Access the application through your web browser at `http://localhost:3000`.
- Follow the on-screen instructions to log in or register as a new user.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.