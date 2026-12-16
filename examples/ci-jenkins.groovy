pipeline {
  agent any
  stages {
    stage('SiteSentinel') {
      steps { sh 'pip install -e . pytest && pytest -q' }
    }
  }
}
