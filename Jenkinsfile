
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = "cithit/tuckert4"
        IMAGE_TAG = "lab5-${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Static Code Analysis') {
            steps {
                sh 'python3 -m bandit -r main.py -ll -s B104'
            }
        }

        stage('Automated Testing') {
            steps {
                sh 'python3 -m pytest test_main.py -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'roseaw-dockerhub',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login \
                        -u "$DOCKER_USER" --password-stdin

                        docker push ${IMAGE_NAME}:${IMAGE_TAG}

                        docker logout
                    '''
                }
            }
        }

        stage('Kubernetes Deploy') {
            steps {
                withCredentials([file(
                    credentialsId: 'tuckert4',
                    variable: 'KUBECONFIG'
                )]) {
                    sh '''
                        kubectl apply -f k8s/deployment.yaml
                        kubectl apply -f k8s/service.yaml

                        kubectl set image deployment/lab5-app \
                        lab5-app=${IMAGE_NAME}:${IMAGE_TAG}

                        kubectl rollout status deployment/lab5-app \
                        --timeout=120s
                    '''
                }
            }
        }

        stage('Deployment Verification') {
            steps {
                withCredentials([file(
                    credentialsId: 'tuckert4',
                    variable: 'KUBECONFIG'
                )]) {
                    sh '''
                        kubectl get deployments
                        kubectl get pods
                        kubectl get services
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Lab 5 CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Lab 5 CI/CD Pipeline failed. Check the stage logs.'
        }
    }
}
