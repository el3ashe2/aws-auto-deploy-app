# AWS Auto Deploy App 🚀

This project demonstrates a fully automated CI/CD pipeline for deploying a containerized Flask web application to AWS using Terraform, GitHub Actions, and ECS.

## Features
- Flask Web App in Docker
- AWS ECS Fargate Deployment via Terraform
- GitHub Actions CI/CD Pipeline
- AWS CloudWatch logging
- Auto-scaling and secure VPC setup

## Structure
```
aws-auto-deploy-app/
├── app/
│   └── main.py
│   └── Dockerfile
│   └── requirements.txt
├── terraform/
│   └── main.tf
├── .github/workflows/
│   └── deploy.yml
```
