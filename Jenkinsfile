pipeline {
    agent any
    environment {
        APP_NAME = "enterprise-microservice"
        BUILD_TAG = "v${BUILD_NUMBER}"
    }
    stages {
        stage('1. Checkout Source') {
            steps {
                git branch: 'main', url: 'https://github.com/gurramsaiprakash1999-lang/microservices-cicd-platform.git'
            }
        }
        stage('2. Build Container Image') {
            steps {
                sh 'docker build -t ${APP_NAME}:${BUILD_TAG} .'
                sh 'docker tag ${APP_NAME}:${BUILD_TAG} ${APP_NAME}:latest'
            }
        }
        stage('3. Security Scan (Trivy)') {
            steps {
                sh 'trivy image --severity HIGH,CRITICAL --exit-code 0 ${APP_NAME}:${BUILD_TAG}'
            }
        }
        stage('4. Deploy to Kubernetes (Rolling Update)') {
            steps {
                sh '''
                    export PATH=$PATH:/usr/local/bin
                    export MINIKUBE_HOME=/home/ubuntu
                    export KUBECONFIG=/var/lib/jenkins/.kube/config
                    
                    # Load container image directly into Minikube Engine
                    minikube image load ${APP_NAME}:${BUILD_TAG}
                    minikube image load ${APP_NAME}:latest

                    # Apply manifests and trigger rolling update
                    kubectl apply -f k8s-deployment.yaml
                    kubectl set image deployment/microservice-deployment microservice=${APP_NAME}:${BUILD_TAG}
                    
                    # Verify rolling update status with strict timeout
                    kubectl rollout status deployment/microservice-deployment --timeout=60s
                '''
            }
        }
    }
    post {
        failure {
            echo "Deployment Failed! Triggering Automatic Rollback..."
            sh '''
                export PATH=$PATH:/usr/local/bin
                export KUBECONFIG=/var/lib/jenkins/.kube/config
                kubectl rollout undo deployment/microservice-deployment
                kubectl rollout status deployment/microservice-deployment
            '''
        }
        success {
            echo "Pipeline succeeded! Kubernetes Rolling Update Completed."
        }
    }
}
