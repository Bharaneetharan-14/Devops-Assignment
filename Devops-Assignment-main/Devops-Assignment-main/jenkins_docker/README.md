# Assessment 1 - CI/CD Pipeline with Jenkins + Docker (Local)

This project gives you a local Jenkins setup in Docker and a sample Python app that Jenkins builds, tests, and runs as a container.

## Folder structure
- `docker-compose.jenkins.yml` - runs Jenkins locally in Docker
- `jenkins/Dockerfile` - Jenkins image with Docker CLI installed
- `Jenkinsfile` - pipeline steps (test, build image, run container)
- `app/` - sample Flask app + tests + Dockerfile

## Prerequisites
- Docker
- Docker Compose plugin (`docker compose`)
- Git

## Step-by-step commands

### 1) Start Jenkins locally
```bash
cd assessment1_jenkins_docker
docker compose -f docker-compose.jenkins.yml up -d --build
docker compose -f docker-compose.jenkins.yml ps
```

### 2) Open Jenkins
- URL: `http://localhost:8080`
- Initial admin password (if prompted):
```bash
docker exec -it jenkins-local cat /var/jenkins_home/secrets/initialAdminPassword
```

### 3) Install recommended plugins
- Install suggested plugins
- Create admin user (if setup wizard is enabled)
- Recommended extra plugin: **Pipeline**

### 4) Create pipeline job
- New Item -> Pipeline -> Name: `local-sample-pipeline`
- Pipeline -> Definition: **Pipeline script from SCM**
- SCM: **Git**
- Repository URL: your GitHub repo URL that contains this project
- Script Path: `Jenkinsfile`
- Save

### 5) Run the pipeline
- Click **Build Now**
- Jenkins pipeline will:
  1. Checkout repo
  2. Run tests in a `python:3.11-slim` container
  3. Build Docker image from `app/`
  4. Run app container on port `5001`

### 6) Verify the app
```bash
curl http://localhost:5001/health
curl http://localhost:5001/
```

## Optional notification (Bonus)
- Install **Email Extension Plugin** or **Slack Notification Plugin**
- Add `post` steps to the `Jenkinsfile` for notifications
