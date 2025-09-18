pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps {
        git branch: 'main', url: 'https://github.com/<your-username>/secure-deployment-demo.git'
      }
    }
    stage('AI Vulnerability Prediction') {
      steps {
        sh 'python3 ai_predictor.py'
      }
    }
    stage('Build Docker Image') {
      steps {
        sh 'docker build -t secure-demo:latest .'
      }
    }
    stage('Security Scan (Trivy)') {
      steps {
        // Option A: if Trivy installed on host
        sh 'trivy image --exit-code 1 --severity HIGH,CRITICAL secure-demo:latest || true'
        // Option B: run Trivy container (requires docker socket inside Jenkins)
        // sh 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy image --severity HIGH,CRITICAL secure-demo:latest || true'
      }
    }
    stage('Run Application') {
      steps {
        sh 'docker run --rm secure-demo:latest'
      }
    }
    stage('Archive Logs') {
      steps {
        archiveArtifacts artifacts: 'logs/**', allowEmptyArchive: true
      }
    }
  }
}
