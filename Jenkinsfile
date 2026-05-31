pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Build aplicatie'
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r quickrequirements.txt
                '''
            }
        }

        stage('Lint') {
            steps {
                echo 'Verificare cod cu pylint'
                sh '''
                    . .venv/bin/activate
                    pylint --exit-zero sporturi.py app/lib/biblioteca_sporturi.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Rulare teste pytest'
                sh '''
                    . .venv/bin/activate
                    pytest
                '''
            }
        }

        stage('Docker') {
            steps {
                echo 'Build imagine Docker'
                sh '''
                    docker build -t sporturi-handbal .
                '''
            }
        }
    }
}
