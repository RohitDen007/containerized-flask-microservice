# Flask Microservice - Production Ready

A containerized RESTful Flask microservice with structured logging, health checks, and production-grade configuration.

## Project Structure

```
containerized-flask-microservice/
├── app/
│   ├── __init__.py
│   ├── main.py          # Flask application with REST endpoints
│   └── logger.py        # Structured JSON logging
├── Dockerfile           # Multi-stage optimized Docker build
├── requirements.txt     # Python dependencies
├── .dockerignore       # Docker build exclusions
└── README.md           # This file
```

## Features

- ✅ RESTful API with proper HTTP status codes
- ✅ Health check endpoint
- ✅ Structured JSON logging
- ✅ Multi-stage Docker build for minimal image size
- ✅ Production-ready with Gunicorn WSGI server
- ✅ Error handling and request/response logging

## API Endpoints

### Health Check
```
GET /health
```

### Get All Items
```
GET /api/items
```

### Get Single Item
```
GET /api/items/{id}
```

### Create Item
```
POST /api/items
Content-Type: application/json

{
  "name": "Item Name",
  "description": "Item Description"
}
```

## Build and Run

### 1. Build Docker Image
```bash
docker build -t flask-microservice:latest .
```

### 2. Run Container
```bash
docker run -d -p 5000:5000 --name flask-app flask-microservice:latest
```

### 3. Run with Custom Port
```bash
docker run -d -p 8080:5000 --name flask-app flask-microservice:latest
```

### 4. View Logs
```bash
docker logs -f flask-app
```

### 5. Stop Container
```bash
docker stop flask-app
docker rm flask-app
```

## Testing the API

### Using curl

**Health Check:**
```bash
curl http://localhost:5000/health
```

**Get All Items:**
```bash
curl http://localhost:5000/api/items
```

**Get Single Item:**
```bash
curl http://localhost:5000/api/items/1
```

**Create New Item:**
```bash
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{"name": "New Item", "description": "A new test item"}'
```

### Using PowerShell (Windows)

**Health Check:**
```powershell
Invoke-WebRequest -Uri http://localhost:5000/health | Select-Object -Expand Content
```

**Get All Items:**
```powershell
Invoke-WebRequest -Uri http://localhost:5000/api/items | Select-Object -Expand Content
```

**Create New Item:**
```powershell
$body = @{
    name = "New Item"
    description = "A new test item"
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:5000/api/items -Method POST -Body $body -ContentType "application/json" | Select-Object -Expand Content
```

## Example API Responses

### Health Check Response
```json
{
  "status": "healthy",
  "service": "flask-microservice",
  "version": "1.0.0"
}
```

### Get Items Response
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Item 1",
      "description": "First item"
    },
    {
      "id": 2,
      "name": "Item 2",
      "description": "Second item"
    }
  ],
  "count": 2
}
```

### Create Item Response (201 Created)
```json
{
  "status": "success",
  "data": {
    "id": 3,
    "name": "New Item",
    "description": "A new test item"
  }
}
```

### Error Response (404 Not Found)
```json
{
  "status": "error",
  "message": "Item not found"
}
```

## Structured Logging

All logs are output in JSON format for easy parsing and monitoring:

```json
{
  "timestamp": "2024-01-15T10:30:45.123456Z",
  "level": "INFO",
  "message": "Request: GET /api/items from 172.17.0.1",
  "module": "main",
  "function": "log_request",
  "line": 18
}
```

## Production Considerations

- **Gunicorn**: Production WSGI server with 4 workers
- **Multi-stage Build**: Reduces final image size
- **Slim Base Image**: Uses python:3.11-slim for minimal footprint
- **Health Checks**: Kubernetes/Docker health check compatible
- **Structured Logs**: JSON logs for centralized logging systems
- **Error Handling**: Proper HTTP status codes and error responses

## Environment Variables

- `PORT`: Server port (default: 5000)

## Docker Image Size

The multi-stage build produces an optimized image (~150MB) compared to standard builds.

## License

MIT
