
pipeline {
    agent any

    environment {
        PATH = "C:\\Users\\Manasagowda\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin;${env.PATH}"
    }

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/Manasa1220/AgroSmart.git'
            }
        }

        stage('Verify Docker') {
            steps {
                bat 'docker --version'
                bat 'docker info'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t agrosmart:%BUILD_NUMBER% .'
            }
        }

        stage('Automated Testing') {
            steps {
                bat 'docker run --rm agrosmart:%BUILD_NUMBER% python -m unittest test_app -v'
            }
        }

        stage('Deploy Application') {
            steps {
                bat '''
                docker rm -f agrosmart-cicd 2>nul
                docker run -d --name agrosmart-cicd -p 5002:5000 agrosmart:%BUILD_NUMBER%
                '''
            }
        }

        stage('Health Check') {
            steps {
                sleep time: 10, unit: 'SECONDS'
                bat 'curl.exe --fail --retry 10 --retry-all-errors --retry-delay 3 --max-time 10 http://localhost:5002/health'
            }
        }
    }

    post {
        success {
            echo 'AgroSmart deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
