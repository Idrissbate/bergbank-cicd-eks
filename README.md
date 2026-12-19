# Berg Bank CI/CD and AWS EKS Project

## Project Overview

This project demonstrates how Berg Bank can automate application testing, container building, and deployment using AWS services and modern DevOps tools.

## Project Objectives

- Build a simple Python demonstration application.
- Use Git and GitHub for version control.
- Build a Docker container image.
- Automate testing and deployment using GitHub Actions.
- Provision AWS infrastructure using Terraform.
- Deploy the application to Amazon EKS.
- Monitor the application and manage AWS costs.

## Technologies

- Python
- Git and GitHub
- Docker
- GitHub Actions
- Terraform
- Amazon ECR
- Amazon EKS
- Kubernetes
- Amazon CloudWatch

## Learning Approach

This is a hands-on learning project. Each stage will be documented as the application and infrastructure are developed.

## Cost Management

AWS resources will be created only when needed. Costs will be monitored, and temporary resources will be removed after testing.

## Python Demonstration Application

### Application Development

Created a simple Python web application for the Berg Bank CI/CD and AWS EKS project.

The application uses Python's built-in HTTP server to respond to browser requests.

**Implemented features:**

- Homepage (`/`): Displays the Berg Bank welcome message and application status.
- Health-check endpoint (`/health`): Returns a health message to confirm that the application responds to HTTP requests.
- HTTP status codes: Returns `200` for successful requests and `404` for unknown paths.

### Application Testing

The application was started locally on port `8000` and tested using a web browser.

| Test | Result |
|---|---|
| Homepage (`/`) | Successful |
| Health check (`/health`) | Successful |
| Unknown URL | Returns HTTP 404 |

**Health-check response:**

`Berg Bank application is healthy.`

### Learning Outcome

This stage introduced Python web server development, HTTP requests, response codes and application health checks.

The health-check endpoint will provide a foundation for learning automated testing and Kubernetes health probes later in this project.

**Note:** This is a demonstration application. It does not process real banking transactions or store customer information.