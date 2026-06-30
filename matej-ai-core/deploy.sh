#!/bin/sh
set -eu

PROJECT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
IMAGE_NAME="matej-ai-core:latest"
CONTAINER_NAME="matej-ai-core"

cd "$PROJECT_DIR"

echo "[1/3] Building image with host network..."
docker build --network host -t "$IMAGE_NAME" .

echo "[2/3] Removing old container if it exists..."
docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true

echo "[3/3] Starting service..."
docker compose up -d

echo "Done."
