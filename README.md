# Python DevOps Demo – CI with GitHub Actions and Docker

A beginner-friendly DevOps project that packages a small Python Flask application with Docker and automatically tests the code and builds a Docker image using GitHub Actions.

## Project features

- Python Flask web application
- Home page and JSON health/status endpoints
- Automated tests using pytest
- Docker image build
- GitHub Actions workflow triggered by pushes and pull requests to `main`
- Step-by-step guide for running the container on an Ubuntu EC2 instance

## Technology stack

Python 3.12, Flask, pytest, Docker, Git, GitHub, GitHub Actions and AWS EC2 (deployment guide).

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

## Run locally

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

## GitHub Actions workflow

The workflow at `.github/workflows/ci.yml` runs automatically on pushes and pull requests targeting `main`. It checks out the code, installs Python dependencies, runs the pytest test suite, and builds the Docker image.

To view a run, open the repository's **Actions** tab. A successful run confirms that the automated tests passed and the Docker image build completed on the GitHub-hosted runner.

## Optional deployment to AWS EC2 (Ubuntu)

This section is a deployment guide. It does not mean the application has already been deployed to an EC2 instance.

1. Create an Ubuntu EC2 instance in your AWS account.
2. In its security group, allow inbound SSH (port 22) from your own IP address and HTTP (port 80) from the intended visitors. Avoid opening SSH to everyone.
3. Connect to the instance using your downloaded key pair and the correct Ubuntu username.
4. Install Docker using the current official Docker Engine instructions for Ubuntu: https://docs.docker.com/engine/install/ubuntu/
5. Clone this repository on the EC2 instance:

   ```bash
   git clone https://github.com/heeena0703/Devops_project.git
   cd Devops_project
   ```

6. Build and start the container, mapping public HTTP port 80 to the app's port 5000:

   ```bash
   sudo docker build -t python-devops-demo:latest .
   sudo docker run -d --restart unless-stopped --name python-devops-demo -p 80:5000 python-devops-demo:latest
   ```

7. Visit `http://YOUR_EC2_PUBLIC_IPV4/` and check `http://YOUR_EC2_PUBLIC_IPV4/health`.

Replace the placeholder with your instance's public IPv4 address. Keep your private key private. Never commit AWS access keys, SSH private keys, passwords, or other secrets to this repository.

## Current automation scope

Automated: tests and Docker image build in GitHub Actions.

Not automated in this starter version: pushing the image to Docker Hub or deploying to EC2. Those steps require your registry account and/or AWS instance details and securely configured GitHub Actions secrets. They should only be added after the credentials and deployment target are set up.

## Learning outcomes

This project demonstrates a basic Python application, automated testing, containerization, and a GitHub Actions CI workflow. The EC2 section provides a manual deployment path for learning cloud hosting.
