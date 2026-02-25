# Build stage for Go gRPC Auth Service
FROM golang:1.21-alpine AS builder

WORKDIR /build

# Copy go mod files first for better caching
COPY go.mod go.sum ./
RUN go mod download

# Copy source code
COPY main.go ./
COPY auth.utils/ ./auth.utils/

# Build the binary
RUN CGO_ENABLED=0 GOOS=linux go build -a -installsuffix cgo -o auth-service .

# Final stage
FROM alpine:latest

RUN apk --no-cache add ca-certificates

WORKDIR /app

# Copy binary from builder
COPY --from=builder /build/auth-service .

# Expose gRPC port
EXPOSE 50051

# Run the binary
CMD ["./auth-service"]