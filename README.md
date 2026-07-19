# 🚀 CineVerse – DevOps Enabled Movie Booking Platform

> A cloud-native Movie Booking Platform built with the MERN Stack and deployed using modern DevOps practices including Docker, Jenkins, Kubernetes, Terraform, and AWS.

---

## 📌 Project Overview

CineVerse is a full-stack web application developed to demonstrate a complete **DevOps lifecycle** from development to deployment. The project follows CI/CD practices, Infrastructure as Code (IaC), containerization, orchestration, and cloud deployment to build a scalable and production-ready application.

This project showcases how DevOps tools can automate software delivery, improve deployment reliability, and simplify infrastructure management.

---

## 🎯 Objectives

- Automate application deployment using CI/CD
- Containerize the application with Docker
- Deploy containers using Kubernetes
- Provision cloud infrastructure using Terraform
- Host the application on AWS EC2
- Monitor application health using AWS CloudWatch
- Implement version control using Git & GitHub

---

## 🛠️ Technology Stack

### Application

- React.js
- Node.js
- Express.js
- MongoDB

### DevOps

- Docker
- Jenkins
- Kubernetes
- Terraform
- AWS EC2
- AWS CloudWatch
- Git
- GitHub

---

# ⚙️ DevOps Architecture

```
Developer
     │
     ▼
 GitHub Repository
     │
     ▼
 Jenkins Pipeline
     │
     ├──────── Install Dependencies
     ├──────── Build Application
     ├──────── Run Tests
     ├──────── Build Docker Image
     ├──────── Push Docker Image
     └──────── Deploy to Kubernetes
                     │
                     ▼
               AWS EC2 Cluster
                     │
                     ▼
            Running CineVerse Application
                     │
                     ▼
            AWS CloudWatch Monitoring
```

---

# 🚀 DevOps Workflow

### 1. Source Code Management

- Code managed using Git
- Repository hosted on GitHub
- Feature-based development workflow

---

### 2. Continuous Integration

Jenkins automates:

- Repository checkout
- Dependency installation
- Application build
- Docker image creation

---

### 3. Containerization

Docker is used to package:

- Frontend
- Backend

Benefits:

- Consistent environments
- Easy deployment
- Faster releases

---

### 4. Infrastructure as Code

Terraform provisions cloud infrastructure including:

- AWS EC2 Instance
- Networking resources
- Security Groups

Infrastructure is version-controlled and reproducible.

---

### 5. Container Orchestration

Kubernetes manages:

- Deployment
- Scaling
- Service Exposure
- Self-Healing

---

### 6. Cloud Deployment

Application deployed on:

- AWS EC2

Deployment includes:

- Docker Containers
- Kubernetes Deployment
- Jenkins Automation

---

### 7. Monitoring

AWS CloudWatch is used for:

- Resource Monitoring
- System Logs
- Performance Metrics
- Instance Health

---

# 📂 Project Structure

```
CineVerse-Movies/

├── client/
├── server/
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── terraform/
├── kubernetes/
└── README.md
```

---

# ⚡ Getting Started

## Clone Repository

```bash
git clone https://github.com/khatrisomay/CineVerse-Movies.git

cd CineVerse-Movies
```

---

## Install Dependencies

Frontend

```bash
cd client
npm install
```

Backend

```bash
cd ../server
npm install
```

---

## Environment Variables

Create a `.env` file inside the server directory.

```env
PORT=5000

MONGO_URI=your_mongodb_uri

JWT_SECRET=your_secret_key
```

---

## Run Application

Backend

```bash
npm start
```

Frontend

```bash
cd client

npm start
```

---

# 🐳 Docker

Build

```bash
docker build -t cineverse .
```

Run

```bash
docker run -p 5000:5000 cineverse
```

Docker Compose

```bash
docker-compose up --build
```

---

# ☁️ Deployment Pipeline

```
Developer
      │
      ▼
GitHub Push
      │
      ▼
Jenkins Pipeline
      │
      ▼
Docker Build
      │
      ▼
Docker Image
      │
      ▼
Kubernetes Deployment
      │
      ▼
AWS EC2
      │
      ▼
CloudWatch Monitoring
```

---

# 📈 DevOps Highlights

- ✅ CI/CD Pipeline using Jenkins
- ✅ Dockerized Application
- ✅ Kubernetes Deployment
- ✅ Infrastructure as Code with Terraform
- ✅ Cloud Deployment on AWS EC2
- ✅ AWS CloudWatch Monitoring
- ✅ Git Version Control
- ✅ Production-Oriented Deployment Workflow

---

# 🔮 Future Improvements

- GitHub Actions CI/CD
- NGINX Reverse Proxy
- SSL with Let's Encrypt
- Horizontal Pod Autoscaling
- Load Balancer Integration
- Automated Rollback Strategy
- Blue-Green Deployment
- Prometheus & Grafana Monitoring

---

# 👨‍💻 Author

**Somay Khatri**

**B.Tech Computer Science Graduate**

### Skills

- DevOps
- Cloud Computing
- AWS
- Docker
- Kubernetes
- Jenkins
- Terraform
- MERN Stack
- SQL
- Power BI

GitHub: **https://github.com/khatrisomay**

---

## ⭐ If you found this project helpful, consider giving it a Star!
