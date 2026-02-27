# Assessment 6 - Monitoring Stack with Prometheus + Grafana

This project runs a metrics-enabled Flask app with Prometheus and Grafana using Docker Compose.

## Prerequisites
- Docker
- Docker Compose plugin

## Start the stack
```bash
cd prometheus_grafana_monitoring
docker compose up -d --build
docker compose ps
```

## Generate some traffic
```bash
chmod +x scripts/generate_load.sh
./scripts/generate_load.sh http://localhost:8000/ 200
```

## Verify metrics endpoint
```bash
curl http://localhost:8000/metrics | head
```

## Open tools
- App: `http://localhost:8000/`
- Prometheus: `http://localhost:9090/`
- Grafana: `http://localhost:3000/`

Grafana credentials:
- user: `admin`
- password: `admin123`

## Dashboard
A dashboard is pre-provisioned:
- **App Metrics Dashboard**

## Export dashboard (to submit)
1. Open Grafana dashboard
2. Click **Share** or **Dashboard settings**
3. Export as JSON
4. Save the exported file in your repo (for example `grafana/dashboards/app-metrics-export.json`)

## Stop stack
```bash
docker compose down
```
