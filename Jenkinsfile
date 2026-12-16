
pipeline {
    agent any

    environment {
        APP_ENV = 'dev'
    }

    stages {
        stage('Unit') {
            steps {
                sh 'mkdir -p reports'
                sh 'python -m pytest tests/unit --junitxml=reports/unit.xml'
            }
        }

        stage('Integration') {
            steps {
                sh 'python -m pytest tests/integration --junitxml=reports/integration.xml'
            }
        }

        stage('Gate') {
            steps {
                sh 'python -m pytest tests --cov=shop --cov-branch --cov-fail-under=90'
            }
        }
    }

    post {
        always {
            junit 'reports/*.xml'
        }
    }
}
