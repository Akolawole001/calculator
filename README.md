# Flask Authentication Application

A simple Flask REST API with JWT authentication, user registration, login, and protected routes.

## Features

- User registration with password hashing
- JWT token-based authentication
- Protected endpoints
- SQLite database
- Password hashing with passlib

## Setup

### 1. Create virtual environment

```powershell
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run the application

```powershell
python app.py
```

The server will start on `http://127.0.0.1:5000`

## API Endpoints

### Register a new user
```bash
POST /register
Content-Type: application/json

{
  "username": "alice",
  "password": "secret123"
}
```

### Login
```bash
POST /login
Content-Type: application/json

{
  "username": "alice",
  "password": "secret123"
}
```

Returns:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "username": "alice"
}
```

### Access protected resource
```bash
GET /protected
Authorization: Bearer <your-jwt-token>
```

## Example Usage

### Using PowerShell

```powershell
# Register
Invoke-WebRequest -Uri http://127.0.0.1:5000/register -Method POST -ContentType "application/json" -Body '{"username":"alice","password":"secret123"}'

# Login
$response = Invoke-WebRequest -Uri http://127.0.0.1:5000/login -Method POST -ContentType "application/json" -Body '{"username":"alice","password":"secret123"}'
$token = ($response.Content | ConvertFrom-Json).access_token

# Access protected route
Invoke-WebRequest -Uri http://127.0.0.1:5000/protected -Headers @{Authorization="Bearer $token"}
```

## Configuration

Set environment variables for production:
- `JWT_SECRET_KEY`: Secret key for JWT tokens
- `DATABASE_URL`: Database connection string (default: sqlite:///data.db)
