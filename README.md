# AWS Cloud-Native CI/CD Deployment Platform

An end-to-end CI/CD deployment platform built using **Terraform, Jenkins, Docker, and FastAPI**.

This project demonstrates how to automate application build, deployment, and verification using a Jenkins pipeline and Infrastructure as Code (IaC).

**LocalStack** is used to simulate AWS services locally, making it possible to practice cloud infrastructure without an AWS account, credit card, or additional cloud costs.

---

## Architecture

```text
       Developer
           |
           v
        GitHub
           |
           v
        Jenkins
           |
           v
     Docker Build
           |
           v
    Docker Image
           |
           v
   Application Deploy
           |
           v
    Deployment Verify
           |
           v
      FastAPI App
     localhost:8001
```

---

## Tech Stack

| Category | Technologies |
|---|---|
| Application | Python, FastAPI |
| Containerization | Docker |
| CI/CD | Jenkins Pipeline |
| Infrastructure as Code | Terraform |
| Cloud Simulation | LocalStack |
| AWS Services | VPC, Subnets, CloudWatch |
| Version Control | Git, GitHub |

---

## Project Features

- Automated CI/CD pipeline using Jenkins.
- Docker-based application build and deployment.
- Infrastructure provisioning using Terraform.
- Local AWS service simulation using LocalStack.
- Automated application deployment verification.
- Version-based deployment demonstration.
- Local development without AWS billing.

---

## Prerequisites

Make sure you have the following installed:

- Docker Desktop
- Docker Compose
- Terraform
- Git
- Web browser

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/arshitchoubey18/aws-cicd-local.git
cd aws-cicd-local

```

### 2. Start Docker Services

```bash
docker compose up -d
```

This starts the required containers, including Jenkins and LocalStack.

### 3. Provision Infrastructure

```bash
cd terraform
terraform init
terraform apply
```

Review and approve the Terraform changes when prompted.

### 4. Run the Jenkins Pipeline

- Open the Jenkins dashboard.
- Configure or select the project pipeline.
- Trigger a new Jenkins build.
- Monitor the pipeline stages.
- Verify the application deployment.

### 5. Access the Application

Once deployment is successful, open:

```text
http://localhost:8001
```

---

## CI/CD Pipeline Workflow

The deployment process follows these stages:

1. **Source Code:** Developer pushes application changes to GitHub.
2. **Build:** Jenkins checks out the latest source code.
3. **Docker Build:** Jenkins builds the application Docker image.
4. **Deployment:** The application is deployed using Docker.
5. **Verification:** Jenkins verifies that the application is running successfully.

---

## Demo: Version 1 to Version 2 Deployment

This project demonstrates an automated application update.

| Step | Action |
|---|---|
| 1 | Deploy Application Version 1 |
| 2 | Update application code to Version 2 |
| 3 | Push changes to GitHub |
| 4 | Trigger Jenkins Pipeline |
| 5 | Build and deploy the updated application |
| 6 | Verify Version 2 is live |

**Expected Result:** The application updates from Version 1 to Version 2 through the CI/CD pipeline.

---

## Learning Outcomes

Through this project, I gained practical experience with:

- Building automated CI/CD pipelines.
- Containerizing applications using Docker.
- Managing infrastructure using Terraform.
- Understanding Jenkins pipeline workflows.
- Working with AWS services through LocalStack.
- Automating application deployment and verification.

---

## Author

**Arshit Choubey**

DevOps Engineer | AWS Cloud Engineer

- GitHub: https://github.com/arshitchoubey18

---

⭐ If you find this project useful, feel free to star the repository!