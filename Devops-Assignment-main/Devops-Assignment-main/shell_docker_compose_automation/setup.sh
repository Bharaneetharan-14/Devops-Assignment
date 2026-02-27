#!/usr/bin/env bash
set -euo pipefail

echo "[1/6] Checking Docker..."
docker --version

echo "[2/6] Checking Docker Compose..."
docker compose version

echo "[3/6] Creating required folders (if missing)..."
mkdir -p jenkins nginx app

echo "[4/6] Starting all services..."
docker compose up -d --build

echo "[5/6] Current service status:"
docker compose ps

echo "[6/6] Test endpoints:"
echo " - Nginx proxied app: http://localhost:8085/"
echo " - App direct:        http://localhost:5004/health"
echo " - Jenkins:           http://localhost:8084/"
echo
echo "Sample verification commands:"
echo "curl http://localhost:5004/health"
echo "curl http://localhost:8085/"
echo
echo "Tail logs with: docker compose logs -f --tail=100"
