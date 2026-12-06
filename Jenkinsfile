pipeline {
    agent any
    environment {
        APP_VERSION = "${BUILD_NUMBER}"
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t my-app:${BUILD_NUMBER} ./app'
                sh 'docker tag my-app:${BUILD_NUMBER} my-app:latest'
            }
        }
        stage('Deploy Local') {
            steps {
                sh 'docker stop my-app-run || true'
                sh 'docker rm my-app-run || true'
                sh 'docker run -d --name my-app-run -p 8001:8000 -e APP_VERSION=v${BUILD_NUMBER} my-app:${BUILD_NUMBER}'
            }
        }
        stage('Verify') {
            steps {
                sh 'sleep 5'
                sh 'curl -f http://host.docker.internal:8001/health'
            }
        }
    }
}