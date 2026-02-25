# FastAPI + Go gRPC Microservices Demo

A production-ready demonstration of microservices architecture using **FastAPI** (Python) and **Go** with **gRPC** for inter-service communication.

## 🏗️ Architecture

```
┌─────────────────┐         gRPC          ┌─────────────────┐
│   FastAPI       │◄──────────────────────►│   Go Auth       │
│   (Gateway)     │      Protocol Buffers  │   Service       │
│   Port: 8000    │                        │   Port: 50051   │
└─────────────────┘                        └─────────────────┘
```

This project demonstrates:
- **Microservices Architecture**: Two independent services communicating via gRPC
- **API Gateway Pattern**: FastAPI serves as the entry point for clients
- **Protocol Buffers**: Efficient binary serialization for service communication
- **Containerization**: Docker and docker-compose for easy deployment

## 🚀 Features

- ✅ RESTful API with FastAPI
- ✅ gRPC server in Go
- ✅ Protocol Buffers for efficient communication
- ✅ Docker containerization
- ✅ Docker Compose orchestration
- ✅ Health check endpoints
- ✅ Structured logging
- ✅ Environment-based configuration

## 📋 Prerequisites

- Docker and Docker Compose
- (Optional) Go 1.21+ for local development
- (Optional) Python 3.11+ for local development

## 🐳 Quick Start with Docker

The easiest way to run the project:

```bash
# Clone the repository
git clone https://github.com/Rc561U/fastapi-grpc-ex.git
cd fastapi-grpc-ex

# Start all services
docker-compose up --build

# Services will be available at:
# - FastAPI: http://localhost:8000
# - API Documentation: http://localhost:8000/docs
# - Go gRPC: localhost:50051
```

## 🔧 Local Development

### 1. Install Protobuf Compiler

```bash
# Ubuntu/Debian
sudo apt install -y protobuf-compiler

# macOS
brew install protobuf
```

### 2. Install Go Dependencies

```bash
go install google.golang.org/protobuf/cmd/protoc-gen-go@latest
go install google.golang.org/grpc/cmd/protoc-gen-go-grpc@v1.2
go mod tidy
```

### 3. Install Python Dependencies

```bash
pip install -r fastapi/requirements.txt
```

### 4. Generate gRPC Code

```bash
# Generate Go gRPC code
protoc --go_out=. --go-grpc_out=. protobufs/auth.proto

# Generate Python gRPC code
cd fastapi/app && python -m grpc_tools.protoc -I ../../protobufs --python_out=. --grpc_python_out=. ../../protobufs/auth.proto
```

### 5. Run Services

```bash
# Terminal 1: Start Go gRPC server
go run main.go -port 50051

# Terminal 2: Start FastAPI server
cd fastapi/app && uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/token/verify/?token=xxx` | Verify authentication token |
| GET | `/token/info/` | Get token verification info |
| GET | `/docs` | Interactive API documentation |

## 📁 Project Structure

```
.
├── docker-compose.yml      # Docker Compose configuration
├── Dockerfile              # Go service Dockerfile
├── main.go                 # Go gRPC server implementation
├── go.mod                  # Go module definition
├── go.sum                  # Go dependencies checksum
├── protobufs/
│   └── auth.proto          # Protocol Buffers definition
├── auth.utils/
│   └── auth/               # Generated Go gRPC code
│       ├── auth.pb.go
│       └── auth_grpc.pb.go
└── fastapi/
    ├── Dockerfile          # FastAPI service Dockerfile
    ├── requirements.txt    # Python dependencies
    └── app/
        ├── main.py         # FastAPI application
        └── compiled_pb/    # Generated Python gRPC code
            ├── auth_pb2.py
            └── auth_pb2_grpc.py
```

## 🔬 Testing

### Using the API Documentation

Visit http://localhost:8000/docs for interactive Swagger UI documentation.

### Using curl

```bash
# Health check
curl http://localhost:8000/

# Verify token
curl "http://localhost:8000/token/verify/?token=my-test-token"

# Token info
curl http://localhost:8000/token/info/
```

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| API Gateway | FastAPI (Python 3.11) |
| Auth Service | Go 1.21 |
| Communication | gRPC + Protocol Buffers |
| Containerization | Docker |
| Orchestration | Docker Compose |

## 📝 License

MIT License - feel free to use this project for learning and development.

## 👤 Author

This project was created to demonstrate practical experience with:
- Building microservices from scratch
- Implementing gRPC communication between services
- Containerizing applications with Docker
- Designing RESTful APIs with FastAPI
