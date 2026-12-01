pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "your-dockerhub-username/my-web-app"
        CONTAINER_NAME = "my-web-app-container"
        APP_PORT = "5000:5000"
    }

    stages {
        stage('1. Clone Repository') {
            steps {
                checkout scm
            }
        }

        stage('2. Build Docker Image') {
            steps {
                script {
                    sh "docker build -t ${DOCKER_IMAGE}:${BUILD_NUMBER} -t ${DOCKER_IMAGE}:latest ."
                }
            }
        }

        stage('3. Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                        docker push ${DOCKER_IMAGE}:${BUILD_NUMBER}
                        docker push ${DOCKER_IMAGE}:latest
                    '''
                }
            }
        }

        stage('4. Pull & Run Container') {
            steps {
                sh '''
                    docker pull ${DOCKER_IMAGE}:latest
                    # Спираме и трием стария контейнер, ако съществува (|| true предотвратява грешка при първо пускане)
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                    # Пускаме новия контейнер
                    docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT} ${DOCKER_IMAGE}:latest
                '''
            }
        }
    }

    post {
        always {
            sh 'docker logout'
        }
        success {
            echo "Deployment successful! App is running on port ${APP_PORT}."
        }
        failure {
            echo "Pipeline failed. Check Console Output for details."
        }
    }
}