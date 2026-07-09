// Pipeline — Jenkins (declarative). Equivalente al .gitlab-ci.yml.
//
// La ejecución real corre en GitHub Actions; este pipeline no se dispara automáticamente sobre el
// mismo commit para no duplicar la batería.
//
// La etapa de smoke requiere un agente con Katalon Runtime Engine y la credencial KATALON_API_KEY.
pipeline {
  agent none

  parameters {
    booleanParam(name: 'RUN_KATALON_SMOKE', defaultValue: false,
                 description: 'Ejecutar la suite con Katalon Runtime Engine (requiere licencia).')
  }

  options {
    timestamps()
    timeout(time: 30, unit: 'MINUTES')
  }

  stages {
    stage('Integridad del proyecto') {
      agent { docker { image 'python:3.12-slim' } }
      steps {
        sh 'python3 tools/validate_katalon.py'
      }
    }

    stage('Smoke cross-channel (Katalon)') {
      when { expression { return params.RUN_KATALON_SMOKE } }
      agent { label 'katalon' }
      environment {
        KATALON_API_KEY = credentials('katalon-api-key')
      }
      steps {
        sh '''
          katalonc \
            -projectPath="$WORKSPACE/Nexo Cross Channel.prj" \
            -testSuitePath="Test Suites/Smoke Cross Channel" \
            -executionProfile="staging" \
            -browserType="Chrome" \
            -apiKey="$KATALON_API_KEY"
        '''
      }
      post {
        always { archiveArtifacts artifacts: 'Reports/**', allowEmptyArchive: true }
      }
    }
  }
}
