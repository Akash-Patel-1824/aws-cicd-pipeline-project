pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'test -f index.html'
                sh 'python3 pipeline.py'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    scp -i /var/lib/jenkins/.ssh/id_ed25519 \
                    index.html \
                    ubuntu@172.31.20.252:/var/www/html/index.html
                '''
            }
        }
    }
}
