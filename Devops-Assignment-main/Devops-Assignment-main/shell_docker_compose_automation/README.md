# Assessment 5 - Infrastructure Automation with Shell + Docker Compose

This project automates a local DevOps stack:
- Jenkins
- Redis
- Nginx
- Sample App

## Prerequisites
- Docker
- Docker Compose plugin

## Start everything
```bash
cd shell_docker_compose_automation
chmod +x setup.sh
./setup.sh
```

## Verify services
```bash
docker compose ps
curl http://localhost:5004/health
curl http://localhost:8085/
```

## Useful commands
```bash
docker compose logs -f --tail=100
docker compose restart sample-app
docker compose down
docker compose down -v
```

## Ports used
- Jenkins: `8084`
- Sample app (direct): `5004`
- Nginx reverse proxy: `8085`
- Redis: `6379`

## Bonus items included
- Health checks for Redis, App, and Nginx
- Easy log commands
