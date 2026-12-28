# Jenkins CI/CD Automation Project

## 1. Introduction

This project demonstrates Continuous Integration and Continuous Deployment (CI/CD) using Jenkins, GitHub, Docker, pytest, JUnit, Kubernetes, and Argo CD.

The objective is to automate application testing, Docker image creation, image publishing, and deployment configuration updates with minimal manual intervention.

## 2. Tools and Technologies

- Jenkins: CI/CD automation server
- Git and GitHub: Source code management
- Python and pytest: Automated application testing
- JUnit: Test result reporting
- Docker: Application containerization
- Docker Hub: Container image registry
- Kubernetes (kind): Local orchestration environment
- Helm: Kubernetes application configuration
- Argo CD: GitOps-based deployment management

## 3. Jenkins Installation and Git Integration

Jenkins was installed and configured locally at:

http://localhost:8080

A Jenkins Pipeline job named `k8s-gitops-ci-pipeline` was created and connected to the GitHub project repository.

The pipeline definition is maintained in the repository's `Jenkinsfile`.

## 4. Automatic Pipeline Triggering

Poll SCM is enabled in the Jenkins job with this schedule:

`H/2 * * * *`

Jenkins checks the GitHub repository periodically and starts a build when new commits are detected.

The Jenkinsfile also skips commits containing `[skip ci]` to prevent deployment-generated commits from unnecessarily repeating the pipeline.

## 5. Automated Testing with pytest and JUnit

The pipeline creates a Python virtual environment and installs the required dependencies.

It executes automated tests for the Product Service and Order Service.

JUnit XML reports are generated and published in Jenkins.

### Test Results — Build #31

| Test Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| Product Service | 3 | 3 | 0 |
| Order Service | 3 | 3 | 0 |
| **Total** | **6** | **6** | **0** |

All six tests passed, with no failures or skipped tests.

## 6. Docker Build and Push

After testing, Jenkins builds Docker images for:

- `aryamore/frontend`
- `aryamore/product-service`
- `aryamore/order-service`

Images are tagged using the Git commit ID and pushed to Docker Hub.

Docker Hub credentials are stored securely in Jenkins Credentials.

## 7. Deployment Automation

The pipeline updates the image repositories and tags in the Helm values files for all three applications.

It commits and pushes the updated deployment configuration to GitHub.

Argo CD monitors the Git-managed Kubernetes configuration and applies deployment changes to the local Kubernetes environment.

## 8. Execution and Deployment Results

Jenkins Build #31 completed successfully.

The pipeline checked out the source code, ran automated tests, published JUnit results, built and pushed Docker images, and pushed updated Helm configuration to GitHub.

### Kubernetes status at the time of verification

- Frontend: 2/2 replicas ready.
- Order Service: 2/2 replicas ready.
- Product Service: 2 replicas available, with 1 replica updated.

Some pods on one worker node were experiencing container startup errors. Therefore, the Jenkins pipeline succeeded, but the entire Kubernetes rollout was not fully healthy at the time of verification.

## 9. Conclusion

This project demonstrates a CI/CD workflow using Jenkins and GitHub.

Automated tests are executed using pytest, results are published through JUnit, Docker images are built and pushed to Docker Hub, and deployment configuration changes are committed to GitHub for Argo CD synchronization.

The workflow reduces manual effort in application testing, image publishing, and deployment configuration updates.
