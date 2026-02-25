"""
FastAPI gRPC Client Microservice
A demonstration of microservices communication using gRPC protocol.

Author: [Your Name]
"""
import os
import logging
from contextlib import asynccontextmanager

import grpc
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from compiled_pb.auth_pb2_grpc import AuthStub
from compiled_pb.auth_pb2 import AuthenticationRequest, AuthenticationResponse

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Configuration from environment variables
GRPC_SERVER_HOST = os.getenv("GRPC_SERVER_HOST", "localhost")
GRPC_SERVER_PORT = os.getenv("GRPC_SERVER_PORT", "50051")
GRPC_SERVER_ADDRESS = f"{GRPC_SERVER_HOST}:{GRPC_SERVER_PORT}"


# Pydantic models for API documentation
class TokenVerifyRequest(BaseModel):
    """Request model for token verification."""
    token: str


class TokenVerifyResponse(BaseModel):
    """Response model for token verification."""
    user_id: int
    is_token_valid: bool
    message: str = "Token verified successfully"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events handler."""
    logger.info(f"Starting FastAPI service...")
    logger.info(f"gRPC server address: {GRPC_SERVER_ADDRESS}")
    yield
    logger.info("Shutting down FastAPI service...")


app = FastAPI(
    title="FastAPI gRPC Client",
    description="""
    A microservice demonstrating gRPC communication between FastAPI and Go services.
    
    ## Features
    
    * **Token Verification**: Validates authentication tokens via gRPC
    * **Microservices Architecture**: Demonstrates inter-service communication
    * **Async Support**: Built with async/await patterns
    
    ## Architecture
    
    This service acts as an API gateway that communicates with a Go-based 
    gRPC authentication service for token validation.
    """,
    version="1.0.0",
    lifespan=lifespan
)


def get_grpc_client() -> AuthStub:
    """Create and return a gRPC client stub."""
    channel = grpc.insecure_channel(GRPC_SERVER_ADDRESS)
    return AuthStub(channel)


@app.get("/", tags=["Health"])
async def health_check():
    """
    Health check endpoint.
    
    Returns basic service information and status.
    """
    return {
        "service": "FastAPI gRPC Client",
        "status": "healthy",
        "grpc_server": GRPC_SERVER_ADDRESS
    }


@app.get("/token/verify/", response_model=TokenVerifyResponse, tags=["Authentication"])
async def verify_token(token: str):
    """
    Verify an authentication token.
    
    This endpoint communicates with the Go gRPC auth service to validate tokens.
    
    - **token**: The authentication token to verify
    """
    try:
        logger.info(f"Verifying token: {token[:10]}...")
        
        client = get_grpc_client()
        request = AuthenticationRequest(token=token)
        response: AuthenticationResponse = client.Authenticate(request)
        
        logger.info(f"Token verification result - User ID: {response.user_id}, Valid: {response.token_valid}")
        
        return TokenVerifyResponse(
            user_id=response.user_id,
            is_token_valid=response.token_valid
        )
        
    except grpc.RpcError as e:
        logger.error(f"gRPC error: {e.code()} - {e.details()}")
        raise HTTPException(
            status_code=503,
            detail=f"Authentication service unavailable: {e.details()}"
        )
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error during token verification"
        )


@app.get("/token/info/", tags=["Authentication"])
async def token_info():
    """
    Get information about the token verification process.
    
    Returns details about how tokens are processed and validated.
    """
    return {
        "method": "gRPC",
        "server_address": GRPC_SERVER_ADDRESS,
        "protocol": "Protocol Buffers",
        "description": "Tokens are validated by communicating with a Go-based gRPC authentication service"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )