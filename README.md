# MacV Task Management System API

## Overview
The MacV Task Management System API is a lightweight API built using FastAPI that allows users to create and manage projects and tasks. It supports user authentication, task assignment, filtering, sorting, and pagination of tasks, as well as email notifications and background job processing.

## Features
- Create and manage projects and tasks
- Assign tasks to users
- Filter, sort, and paginate tasks
- Send notifications when tasks are updated
- Handle background jobs with Celery

## API Endpoints

### Projects
- **POST /projects/**: Create a new project
- **GET /projects/**: List all projects for the current user
- **GET /projects/{id}**: Get project details with all tasks
- **PATCH /projects/{id}**: Update a project
- **DELETE /projects/{id}**: Delete a project

### Tasks
- **POST /tasks/**: Create a new task
- **GET /tasks/**: List tasks with filtering, sorting, and pagination
- **GET /tasks/{id}**: Get task details with project and assigned user
- **PATCH /tasks/{id}**: Update a task
- **DELETE /tasks/{id}**: Delete a task

## Authentication
The API uses token-based authentication (JWT). Users can only access their own projects and tasks.

## Email Notifications
Email notifications are sent when a task is assigned or its status changes. The API integrates with an email service for this functionality.

## Background Worker
Celery is used to handle background tasks, such as sending emails asynchronously and sending daily summary emails of overdue tasks to users.

## Setup Instructions

### Local Setup
1. Clone the repository:
   ```
   git clone <repository-url>
   cd macv_task_api
   ```
2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Set up the database and run migrations:
   ```
   alembic upgrade head
   ```
5. Start the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

### Docker Setup
1. Build the Docker image:
   ```
   docker build -t macv_task_api .
   ```
2. Run the application using Docker Compose:
   ```
   docker-compose up
   ```

## Database Schema
The database schema includes tables for users, projects, and tasks, with relationships defined between them.

## Getting a Token
To authenticate, users need to obtain a JWT token by logging in with their credentials. This token should be included in the Authorization header for subsequent requests.

## Celery Worker Setup
The Celery worker is set up in `app/worker/celery_worker.py`. To start the worker, run:
```
celery -A app.worker.celery_worker worker --loglevel=info
```

## Testing
Unit tests are included in the `tests` directory. To run the tests, use:
```
pytest
```

## Contribution
Feel free to contribute to the project by submitting issues or pull requests.

## License
This project is licensed under the MIT License.