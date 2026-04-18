pipeline {
    agent any
    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REPO = 'AWS_ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com/mlops-app'
    }
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Test & Lint') {
            steps {
                sh 'pip install -r requirements.txt flake8 pytest'
                sh 'flake8 app/ src/'
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t ${ECR_REPO}:${BUILD_NUMBER} .'
            }
        }
        stage('Security Scan') {
            steps {
                sh 'trivy image ${ECR_REPO}:${BUILD_NUMBER}'
            }
        }
        stage('Docker Push') {
            steps {
                sh 'aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ECR_REPO}'
                sh 'docker push ${ECR_REPO}:${BUILD_NUMBER}'
            }
        }
        stage('Deploy to EKS') {
            steps {
                sh 'aws eks update-kubeconfig --name mlops-cluster --region ${AWS_REGION}'
                sh 'kubectl apply -f k8s/'
            }
        }
    }
}
