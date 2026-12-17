pipeline {
    agent any

    environment {
        DOCKERHUB_NAMESPACE = 'aryamore'
    }

    options {
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    set -e
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install \
                        -r requirements-test.txt \
                        -r apps/product-service/requirements.txt \
                        -r apps/order-service/requirements.txt
                '''
            }
        }

        stage('Test Product Service') {
            steps {
                sh '''
                    mkdir -p test-results
                    .venv/bin/python -m pytest \
                        apps/product-service/tests \
                        -v \
                        --junitxml=test-results/product-service.xml
                '''
            }
        }

        stage('Test Order Service') {
            steps {
                sh '''
                    mkdir -p test-results
                    .venv/bin/python -m pytest \
                        apps/order-service/tests \
                        -v \
                        --junitxml=test-results/order-service.xml
                '''
            }
        }

        stage('Docker Build and Push') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKERHUB_USER',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set -eu
                        set +x

                        IMAGE_TAG="$GIT_COMMIT"

                        echo "$DOCKERHUB_TOKEN" | docker login \
                            --username "$DOCKERHUB_USER" \
                            --password-stdin

                        trap 'docker logout >/dev/null 2>&1 || true' EXIT

                        docker build \
                            -t "$DOCKERHUB_NAMESPACE/frontend:$IMAGE_TAG" \
                            -f apps/frontend/Dockerfile apps/frontend

                        docker build \
                            -t "$DOCKERHUB_NAMESPACE/product-service:$IMAGE_TAG" \
                            -f apps/product-service/Dockerfile apps/product-service

                        docker build \
                            -t "$DOCKERHUB_NAMESPACE/order-service:$IMAGE_TAG" \
                            -f apps/order-service/Dockerfile apps/order-service

                        docker push "$DOCKERHUB_NAMESPACE/frontend:$IMAGE_TAG"
                        docker push "$DOCKERHUB_NAMESPACE/product-service:$IMAGE_TAG"
                        docker push "$DOCKERHUB_NAMESPACE/order-service:$IMAGE_TAG"
                    '''
                }
            }
        }
    }

    post {
        always {
            junit testResults: 'test-results/*.xml', allowEmptyResults: true
        }
    }
}
