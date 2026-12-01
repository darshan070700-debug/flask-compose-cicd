pipeline {
    agent any

    environment {
        TARGET_HOST = 'ec2-user@<YOUR_TARGET_EC2_PUBLIC_OR_PRIVATE_IP>'
        SSH_KEY_ID  = 'target-ec2-ssh-key'
        APP_DIR     = '/opt/flask-compose-cicd'
        REPO_URL    = 'https://github.com/<YOUR_GITHUB_USERNAME>/flask-compose-cicd.git'
        BRANCH_NAME = 'main'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: "${BRANCH_NAME}", url: "${REPO_URL}"
            }
        }

        stage('Deploy to EC2') {
            steps {
                sshagent(credentials: ["${SSH_KEY_ID}"]) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ${TARGET_HOST} '
                            set -e
                            mkdir -p ${APP_DIR}
                            cd ${APP_DIR}
                            if [ ! -d .git ]; then
                                git clone -b ${BRANCH_NAME} ${REPO_URL} .
                            else
                                git fetch origin
                                git checkout ${BRANCH_NAME}
                                git reset --hard origin/${BRANCH_NAME}
                            fi
                            export APP_VERSION=build-${BUILD_NUMBER}
                            docker compose up -d --build --remove-orphans
                            docker image prune -f
                        '
                    """
                }
            }
        }

        stage('Verify Health') {
            steps {
                sh """
                    curl -fsS http://<YOUR_TARGET_EC2_IP>/health
                    echo ""
                """
            }
        }
    }

    post {
        success {
            echo "Deployed build #${BUILD_NUMBER} successfully!"
        }
        failure {
            echo "Build #${BUILD_NUMBER} failed. Check console log and container logs."
        }
    }
}
