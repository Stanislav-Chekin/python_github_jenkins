pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                // Jenkins автоматически склонирует ваш репозиторий по ссылке, которую вы укажете в настройках
                echo 'Код успешно склонирован из GitHub'
            }
        }

        stage('Install Dependencies') {
            steps {
                // Устанавливаем зависимости
                sh 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                // Запускаем тесты. Флаг --alluredir берется из pytest.ini
                sh 'pytest'
            }
        }
    }

    post {
        always {
            // Этот блок выполняется всегда, даже если тесты упали (что у нас и должно случиться)
            // Публикуем результаты в Allure
            allure([
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS',
                results: [[path: 'allure-results']]
            ])
        }
    }
}
