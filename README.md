[![Python Version](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![Pytest](https://img.shields.io/badge/pytest-9.2+-green.svg)](https://docs.pytest.org/)
[![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-red.svg)](https://www.jenkins.io/)
[![Allure Report](https://img.shields.io/badge/Allure-Report-orange.svg)](https://allurereport.org/)

# Pytest + Jenkins + Allure: CI/CD Pipeline

Учебный проект в рамках курса **QA.GURU (Модуль 4)**.
Домашнее задание посвящено настройке непрерывной интеграции (CI/CD). Проект демонстрирует связку GitHub-репозитория с Jenkins, автоматический запуск автотестов и генерацию интерактивных отчетов Allure.

## 🛠 Технологии и инструменты
*   **Язык:** Python 3.x
*   **Тестовый фреймворк:** Pytest
*   **Отчетность:** Allure Report
*   **CI/CD:** Jenkins (Pipeline), GitHub Webhooks

## 📂 Структура проекта
*   `tests/` — Папка с тестами
    *   `test_pass.py` — Успешные тесты (для проверки "зеленого" статуса сборки).
    *   `test_fail.py` — Намеренно падающие тесты (для проверки "красного" статуса и работы Allure).
    *   `test_skipped.py` — Пропущенные тесты (для проверки статуса SKIP в отчете).
*   `Jenkinsfile` — Декларативный пайплайн (описание стадий сборки).
*   `pytest.ini` — Конфигурация Pytest (включая флаг `--alluredir`).
*   `requirements.txt` — Список зависимостей проекта.

## 🚀 Как работает CI/CD Пайплайн (Jenkinsfile)
Сборка в Jenkins состоит из следующих этапов:
1.  **Checkout**: Jenkins подтягивает актуальный код из GitHub.
2.  **Install Dependencies**: Устанавливаются все библиотеки из `requirements.txt`.
3.  **Run Tests**: Запускаются тесты с помощью `pytest`.
4.  **Post-build Action**: Генерируется и прикрепляется к сборке отчет Allure Report.

## ⚙️ Установка и запуск (Локально)

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/Stanislav-Chekin/python_github_jenkins.git
   cd python_github_jenkins
Отчет Allure в Jenkins: https://jenkins.qa.guru/view/qa-guru-students/job/python_cicd_ss_github_tests/3/allure/ 
