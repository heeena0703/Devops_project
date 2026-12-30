# Python DevOps Demo – CI, Docker and Docker Hub

A beginner-friendly DevOps project that packages a Python Flask application with Docker and uses GitHub Actions to test the application, build and test a Docker container, and publish versioned Docker images to Docker Hub.

## Project features

- Python Flask web application
- Home page and JSON health/status endpoints
- Automated tests using pytest
- Docker image build and container smoke tests
- GitHub Actions workflow triggered by pushes and pull requests to `main`
- Automatic Docker Hub publishing on pushes to `main`
- Manual AWS EC2 deployment guide (EC2 deployment is not performed by this repository workflow)

## Technology stack

Python 3.12, Flask, pytest, Docker, Git, GitHub, GitHub Actions, Docker Hub and AWS EC2 (manual deployment guide).

## Project structure

```text
Devops_project/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   └── test_app.py
├── .dockerignore
├── .gitignore
├── app.py
├── Dockerfile
├── README.md
└── requirements.txt
```

## Run locally without Docker

1. Install Python 3.12 or later and Git.
2. Clone the repository:

   ```bash
   git clone https://github.com/heeena0703/Devops_project.git
   cd Devops_project
   ```

3. Create and activate a virtual environment.

   Windows PowerShell:

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies and run tests:

   ```bash
   python -m pip install -r requirements.txt
   python -m pytest -v
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser. The health endpoint is http://127.0.0.1:5000/health.

## Build and run with Docker

Make sure Docker Desktop or Docker Engine is running.

```bash
docker build -t python-devops-demo:latest .
docker run -d --name python-devops-demo -p 5000:5000 python-devops-demo:latest
```

Open http://localhost:5000. Check the container with:

```bash
docker ps
docker logs python-devops-demo
```

Stop and remove it when finished:

```bash
docker stop python-devops-demo
docker rm python-devops-demo
```

## GitHub Actions CI and Docker Hub publishing

The workflow at `.github/workflows/ci.yml` runs on pushes and pull requests targeting `main`.

For each run it:
1. Checks out the source code and installs Python dependencies.
2. Runs the automated pytest suite.
3. Builds the Docker image.
4. Starts a container and checks the home, health and status endpoints.
5. Stops and removes the test container.
6. For pushes to `main` only, signs in to Docker Hub using GitHub Actions secrets and publishes the image with `latest` and the commit SHA tags.

The repository must have these Actions secrets configured:
- `DOCKERHUB_USERNAME`: Docker Hub username.
- `DOCKERHUB_TOKEN`: Docker Hub access token with permission to push images.

Docker Hub image: https://hub.docker.com/r/heena0103/python-devops-demo

To inspect pipeline results, open the repository's **Actions** tab.

## Optional manual deployment to AWS EC2 (Ubuntu)

This is a documented deployment procedure only. The application has **not** been deployed to an EC2 instance as part of this project, and no EC2 resources are created by the GitHub Actions workflow.

### Before you start

Launching EC2, storing an EBS volume, or using public IPv4 can incur AWS charges depending on your account, region, and Free Tier/credit eligibility. Check the AWS pricing and billing dashboard before creating resources. Stop or terminate resources when no longer needed; stopping an instance does not necessarily remove storage or public IPv4 charges.

### Deployment steps

1. Create an Ubuntu EC2 instance only after checking the expected cost.
2. In its security group, allow inbound SSH (port 22) from your own IP address and HTTP (port 80) from intended visitors. Do not open SSH to everyone.
3. Connect to the instance using your downloaded key pair and the correct Ubuntu username.
4. Install Docker Engine using the current official instructions: https://docs.docker.com/engine/install/ubuntu/
5. Pull the published image and start the container:

   ```bash
   sudo docker pull heena0103/python-devops-demo:latest
   sudo docker run -d --restart unless-stopped --name python-devops-demo -p 80:5000 heena0103/python-devops-demo:latest
   ```

6. Visit `http://YOUR_EC2_PUBLIC_IPV4/` and check `http://YOUR_EC2_PUBLIC_IPV4/health`.

Replace the placeholder with the instance's public IPv4 address. Keep your private key private. Never commit AWS access keys, SSH private keys, passwords, Docker Hub tokens, or other secrets to this repository.

To stop and remove the container:

```bash
sudo docker stop python-devops-demo
sudo docker rm python-devops-demo
```

## Current implementation status

- **Implemented and tested in GitHub Actions:** Python tests, Docker image build, Docker container smoke tests, and Docker Hub image publishing.
- **Documented but not performed:** Manual deployment to AWS EC2.
- **Not included:** Automated EC2 deployment, Kubernetes/EKS, Prometheus or Grafana monitoring.

## Learning outcomes

This project demonstrates a Python web application, automated testing, Docker containerization, CI automation with GitHub Actions, and publishing container images to Docker Hub. It also includes a documented manual path for deploying the image to an AWS EC2 server.
