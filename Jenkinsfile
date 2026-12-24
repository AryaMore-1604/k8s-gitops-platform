pipeline {
    agent any

    environment {
        DOCKERHUB_NAMESPACE = 'aryamore'
        SKIP_PIPELINE = 'false'
    }

    options {
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                script {
                    def message = sh(
                        script: 'git log -1 --pretty=%B',
                        returnStdout: true
                    ).trim()

                    if (message.contains('[skip ci]')) {
                        env.SKIP_PIPELINE = 'true'
                        echo 'Jenkins deployment commit detected. Skipping pipeline.'
                    }
                }
            }
        }

        stage('Setup Python Environment') {
            when { expression { env.SKIP_PIPELINE != 'true' } }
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
            when { expression { env.SKIP_PIPELINE != 'true' } }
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
            when { expression { env.SKIP_PIPELINE != 'true' } }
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
            when { expression { env.SKIP_PIPELINE != 'true' } }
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

        stage('Deploy through Argo CD') {
            when { expression { env.SKIP_PIPELINE != 'true' } }
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'github-push-creds',
                    usernameVariable: 'GIT_USERNAME',
                    passwordVariable: 'GIT_TOKEN'
                )]) {
                    sh '''
                        set -eu
                        set +x

                        IMAGE_TAG="$GIT_COMMIT"

                        sed -i \
                          's|^  repository: frontend$|  repository: aryamore/frontend|' \
                          helm/frontend/values.yaml
                        sed -i "s|^  tag:.*|  tag: \\"$IMAGE_TAG\\"|" \
                          helm/frontend/values.yaml

                        sed -i \
                          's|^  repository: product-service$|  repository: aryamore/product-service|' \
                          helm/product-service/values.yaml
                        sed -i "s|^  tag:.*|  tag: \\"$IMAGE_TAG\\"|" \
                          helm/product-service/values.yaml

                        sed -i \
                          's|^  repository: order-service$|  repository: aryamore/order-service|' \
                          helm/order-service/values.yaml
                        sed -i "s|^  tag:.*|  tag: \\"$IMAGE_TAG\\"|" \
                          helm/order-service/values.yaml

                        git config user.name "Jenkins"
                        git config user.email "jenkins@localhost"

                        git add \
                          helm/frontend/values.yaml \
                          helm/product-service/values.yaml \
                          helm/order-service/values.yaml

                        if git diff --cached --quiet; then
                            echo "No Helm changes to commit."
                            exit 0
                        fi

                        git commit -m "Deploy images $IMAGE_TAG [skip ci]"

                        ASKPASS="$(mktemp)"
                        trap 'rm -f "$ASKPASS"' EXIT

                        cat > "$ASKPASS" <<'ASKPASS_EOF'
#!/bin/sh
case "$1" in
    *Username*) printf '%s\n' "$GIT_USERNAME" ;;
    *Password*) printf '%s\n' "$GIT_TOKEN" ;;
    *) exit 1 ;;
esac
ASKPASS_EOF

                        chmod 700 "$ASKPASS"
                        export GIT_ASKPASS="$ASKPASS"
                        export GIT_TERMINAL_PROMPT=0

                        git push origin HEAD:main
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
