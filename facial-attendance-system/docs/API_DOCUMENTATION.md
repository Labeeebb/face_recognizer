# API Documentation for Facial Authenticated Attendance System with Geolocation Restriction

## Overview
This document provides an overview of the API endpoints available in the Facial Authenticated Attendance System. The API is built using FastAPI and follows RESTful principles.

## Base URL
The base URL for all API endpoints is:
```
http://<your-domain>/api/v1
```

## Authentication
### Login
- **Endpoint:** `/auth/login`
- **Method:** POST
- **Description:** Authenticates a user and returns a JWT token.
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string"
  }
  ```
- **Responses:**
  - **200 OK:** Returns a JWT token.
  - **401 Unauthorized:** Invalid credentials.

### Register
- **Endpoint:** `/auth/register`
- **Method:** POST
- **Description:** Registers a new user.
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string",
    "email": "string"
  }
  ```
- **Responses:**
  - **201 Created:** User registered successfully.
  - **400 Bad Request:** Validation errors.

## Attendance
### Mark Attendance
- **Endpoint:** `/attendance/mark`
- **Method:** POST
- **Description:** Marks attendance for a user.
- **Request Body:**
  ```json
  {
    "user_id": "string",
    "timestamp": "string"
  }
  ```
- **Responses:**
  - **200 OK:** Attendance marked successfully.
  - **404 Not Found:** User not found.

### Get Attendance History
- **Endpoint:** `/attendance/history`
- **Method:** GET
- **Description:** Retrieves attendance history for a user.
- **Query Parameters:**
  - `user_id`: The ID of the user.
- **Responses:**
  - **200 OK:** Returns attendance history.
  - **404 Not Found:** User not found.

## Notifications
### Get Notifications
- **Endpoint:** `/notifications`
- **Method:** GET
- **Description:** Retrieves notifications for the authenticated user.
- **Responses:**
  - **200 OK:** Returns a list of notifications.

### Mark Notification as Read
- **Endpoint:** `/notifications/{notification_id}/read`
- **Method:** POST
- **Description:** Marks a notification as read.
- **Responses:**
  - **200 OK:** Notification marked as read.
  - **404 Not Found:** Notification not found.

## Error Handling
All API responses will include an appropriate HTTP status code and a message detailing the error if applicable.

## Conclusion
This API documentation provides a high-level overview of the available endpoints and their functionalities. For further details, please refer to the specific endpoint documentation or the source code.