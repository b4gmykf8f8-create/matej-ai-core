from fastapi import Depends, FastAPI, HTTPException
import json
from pathlib import Path
import platform
import shutil
import socket

import docker
from auth import verify_token

app = FastAPI(title="NAS Assistant")
ALLOWED_CONTAINERS_FILE = Path(__file__).with_name("allowed_containers.json")

def load_allowed_containers():
    try:
        with ALLOWED_CONTAINERS_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail="Chybí allowed_containers.json") from exc
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=500, detail="allowed_containers.json má neplatný formát") from exc

def get_docker_client():
    try:
        client = docker.from_env()
        client.ping()
        return client
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Docker není dostupný") from exc

@app.get("/")
def root():
    return {"status": "ok", "message": "NAS Assistant běží"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/system/info")
def system_info(_: bool = Depends(verify_token)):
    return {
        "hostname": socket.gethostname(),
        "system": platform.system(),
        "platform": platform.platform(),
        "python": platform.python_version()
    }

@app.get("/system/disk")
def system_disk(_: bool = Depends(verify_token)):
    total, used, free = shutil.disk_usage("/")
    return {
        "path": "/",
        "total_gb": round(total / 1024 / 1024 / 1024, 2),
        "used_gb": round(used / 1024 / 1024 / 1024, 2),
        "free_gb": round(free / 1024 / 1024 / 1024, 2),
        "used_percent": round((used / total) * 100, 2)
    }

@app.get("/docker/containers")
def docker_containers(_: bool = Depends(verify_token)):
    client = get_docker_client()

    try:
        containers = client.containers.list(all=True)
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Nepodařilo se načíst kontejnery") from exc

    return [
        {
            "name": c.name,
            "status": c.status,
            "image": c.image.tags[0] if c.image.tags else c.image.short_id
        }
        for c in containers
    ]

@app.get("/docker/container/{container_name}")
def docker_container_detail(container_name: str, _: bool = Depends(verify_token)):
    client = get_docker_client()

    try:
        container = client.containers.get(container_name)
    except docker.errors.NotFound:
        raise HTTPException(status_code=404, detail="Kontejner nebyl nalezen")
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Nepodařilo se načíst kontejner") from exc

    return {
        "name": container.name,
        "status": container.status,
        "image": container.image.tags[0] if container.image.tags else container.image.short_id,
        "id": container.short_id,
    }

@app.post("/docker/restart/{container_name}")
def docker_restart(container_name: str, _: bool = Depends(verify_token)):
    allowed = load_allowed_containers()

    if container_name not in allowed:
        raise HTTPException(status_code=403, detail="Tento kontejner není povolený k restartu")

    client = get_docker_client()

    try:
        container = client.containers.get(container_name)
        container.restart()
        return {
            "status": "ok",
            "message": f"Kontejner {container_name} byl restartován"
        }
    except docker.errors.NotFound:
        raise HTTPException(status_code=404, detail="Kontejner nebyl nalezen")
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Restart kontejneru selhal") from exc

@app.post("/docker/start/{container_name}")
def docker_start(container_name: str, _: bool = Depends(verify_token)):
    allowed = load_allowed_containers()

    if container_name not in allowed:
        raise HTTPException(status_code=403, detail="Tento kontejner není povolený ke spuštění")

    client = get_docker_client()

    try:
        container = client.containers.get(container_name)
        container.start()
        return {
            "status": "ok",
            "message": f"Kontejner {container_name} byl spuštěn"
        }
    except docker.errors.NotFound:
        raise HTTPException(status_code=404, detail="Kontejner nebyl nalezen")
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Spuštění kontejneru selhalo") from exc

@app.post("/docker/stop/{container_name}")
def docker_stop(container_name: str, _: bool = Depends(verify_token)):
    allowed = load_allowed_containers()

    if container_name not in allowed:
        raise HTTPException(status_code=403, detail="Tento kontejner není povolený k zastavení")

    client = get_docker_client()

    try:
        container = client.containers.get(container_name)
        container.stop()
        return {
            "status": "ok",
            "message": f"Kontejner {container_name} byl zastaven"
        }
    except docker.errors.NotFound:
        raise HTTPException(status_code=404, detail="Kontejner nebyl nalezen")
    except docker.errors.DockerException as exc:
        raise HTTPException(status_code=503, detail="Zastavení kontejneru selhalo") from exc
