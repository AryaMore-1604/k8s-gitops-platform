pipeline {
    agent any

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
    }

    post {
        always {
            junit testResults: 'test-results/*.xml', allowEmptyResults: true
        }
    }
}
