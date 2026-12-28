# Kubernetes GitOps Platform with Jenkins CI/CD

## 1. Project Overview

This project demonstrates an automated CI/CD workflow for deploying containerized microservices to a Kubernetes cluster.

It integrates GitHub, Jenkins, Docker, Kubernetes, Helm, and Argo CD to automate application testing, image building, publishing, and deployment.

## 2. Applications

The platform contains three microservices:

| Application | Description |
|---|---|
| Frontend | Web application served using Nginx |
| Product Service | Python-based product API |
| Order Service | Python-based order API |

## 3. Technologies Used

- **Source Control:** Git and GitHub
- **CI/CD:** Jenkins
- **Automated Testing:** pytest and JUnit
- **Containerization:** Docker
- **Container Registry:** Docker Hub
- **Orchestration:** Kubernetes
- **Deployment Configuration:** Helm
- **GitOps Deployment:** Argo CD
- **Local Kubernetes Environment:** Kind

## 4. CI/CD Workflow

The Jenkins pipeline automates the following stages:

1. **Checkout:** Retrieves the latest application code from GitHub.
2. **Setup:** Creates a Python virtual environment and installs test dependencies.
3. **Testing:** Runs automated API tests for Product Service and Order Service.
4. **JUnit Reporting:** Publishes test results in Jenkins.
5. **Docker Build and Push:** Builds Docker images for the three applications and pushes them to Docker Hub.
6. **Deployment Update:** Updates the image tags in the Helm values files in the GitOps repository.
7. **Argo CD Deployment:** Argo CD detects the GitOps repository changes and synchronizes the Kubernetes applications.

Jenkins uses Git polling to detect repository changes. Deployment-generated commits containing `[skip ci]` are excluded from another pipeline execution.

## 5. Automated Test Results

The Jenkins pipeline uses pytest for API testing and publishes JUnit XML reports.

Latest documented successful test run:

| Service | Passed | Failed |
|---|---:|---:|
| Product Service | 3 | 0 |
| Order Service | 3 | 0 |
| **Total** | **6** | **0** |

Test results can be viewed in the Jenkins job under the test results section.

## 6. Docker Images

The pipeline builds and pushes the following images:

- `aryamore/frontend`
- `aryamore/product-service`
- `aryamore/order-service`

Images are tagged using the corresponding Git commit ID.

## 7. Kubernetes Deployment

The application deployments are defined using Helm charts.

Each application has its own chart containing Kubernetes deployment and service configurations. Horizontal Pod Autoscaler (HPA) configurations are also included.

The local Kind cluster configuration is available in `kind-config.yaml`.

## 8. Repository Structure

```text
k8s-gitops-platform/
├── apps/
│   ├── frontend/
│   ├── order-service/
│   └── product-service/
├── helm/
│   ├── frontend/
│   ├── order-service/
│   └── product-service/
├── monitoring/
│   └── prometheus-rules/
├── docs/
│   └── JENKINS-CI-CD-REPORT.md
├── Jenkinsfile
├── kind-config.yaml
└── requirements-test.txt
## 9. Related Repository

The GitOps deployment configuration is maintained separately:

[k8s-gitops-config](https://github.com/AryaMore-1604/k8s-gitops-config)

## 10. Assignment Report

For the detailed implementation, Jenkins pipeline stages, test results, and deployment outcome, see:

[Jenkins CI/CD Assignment Report](docs/JENKINS-CI-CD-REPORT.md)

## 11. Conclusion

This project demonstrates how Jenkins can automate application testing and container image publishing, while GitOps-based deployment with Argo CD manages application delivery to Kubernetes.
