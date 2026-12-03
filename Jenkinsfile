pipeline {
    agent any

    environment {
        REPO_URL    = 'https://github.com/darshan070700-debug/flask-compose-cicd.git'
        BRANCH_NAME = 'main'
        TARGET_IP   = '13.201.80.131'
        APP_DIR     = '/opt/flask-compose-cicd'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: "${BRANCH_NAME}", url: "${REPO_URL}"
            }
        }

        stage('Deploy to EC2') {
            steps {
                withCredentials([sshUserPrivateKey(
                    credentialsId: 'target-ec2-ssh-key',
                    keyFileVariable: 'SSH_KEY',
                    usernameVariable: 'SSH_USER'
                )]) {
                    sh """
                        ssh -i "\$SSH_KEY" -o StrictHostKeyChecking=no "\${SSH_USER}@${TARGET_IP}" '
                            set -e
                            sudo mkdir -p ${APP_DIR}
                            sudo chown -R \$(whoami):\$(whoami) ${APP_DIR}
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
                    sleep 5
                    curl -fsS http://${TARGET_IP}/health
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
