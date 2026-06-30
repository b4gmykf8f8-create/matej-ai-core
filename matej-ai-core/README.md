# Matej AI Core

Osobni Dockerizovany AI backend pro bezpecne propojeni AI s NASem a dalsi infrastrukturou.

## Co umi ted

- health endpoint bez autentizace
- system info a disk info s tokenem
- vypsat Docker kontejnery s tokenem
- restartovat jen povolene kontejnery s tokenem

## Pozadavky

- Docker
- Docker Compose

## Konfigurace

1. Zkopiruj `.env.example` do `.env`
2. Nastav vlastni `NAS_ASSISTANT_TOKEN`
3. Uprav `app/allowed_containers.json` podle toho, ktere kontejnery smi AI restartovat

## Spusteni

```bash
docker compose up --build -d
```

API bude dostupne na:

```text
http://localhost:8099
```

## Endpointy

- `GET /`
- `GET /health`
- `GET /system/info`
- `GET /system/disk`
- `GET /docker/containers`
- `POST /docker/restart/{container_name}`

## Authorization

Pro chranene endpointy posilej header:

```text
Authorization: Bearer TVUJ_TOKEN
```

## Priklady

```bash
curl http://localhost:8099/health
```

```bash
curl -H "Authorization: Bearer TVUJ_TOKEN" http://localhost:8099/system/info
```

```bash
curl -X POST -H "Authorization: Bearer TVUJ_TOKEN" http://localhost:8099/docker/restart/grafana
```
