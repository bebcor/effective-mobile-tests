# Автотесты для effective-mobile.ru

## Описание
Проект содержит UI-тесты для проверки навигации по главной странице effective-mobile.ru. Тесты проверяют переходы по всем блокам футера с проверкой локаторов и URL.

## Технологии
- **Python 3.10**
- **Playwright**
- **pytest**
- **Allure**

## Установка

### Требования
- Python 3.10+
- pip

### Шаги установки

1. Клонируйте репозиторий или перейдите в директорию проекта:
```bash
cd effective_mobile
```

2. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate  # Для Linux/Mac
# или
venv\Scripts\activate  # Для Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Установите браузеры Playwright:
```bash
playwright install chromium
```

## Запуск тестов

### Локальный запуск

#### Базовый запуск всех тестов:
```bash
pytest tests/ -v
```

#### Запуск с генерацией Allure отчетов:
```bash
pytest tests/ -v --alluredir=./allure-results
```

#### Просмотр Allure отчета:
```bash
allure serve ./allure-results
```

#### Запуск конкретного теста:
```bash
pytest tests/test_footer_navigation.py -v
```

#### Запуск тестов с маркерами:
```bash
pytest -m ui -v
pytest -m navigation -v
```

### Запуск в Docker

#### Сборка образа:
```bash
docker build -t effective-mobile-tests .
```

#### Запуск тестов в контейнере:
```bash
docker run --rm effective-mobile-tests
```

#### Запуск с монтированием результатов:
```bash
docker run --rm -v $(pwd)/allure-results:/app/allure-results effective-mobile-tests
```

## Структура проекта

```
effective_mobile/
├── pages/              # Page Object классы
│   ├── base_page.py    # Базовый класс для страниц
│   └── main_page.py    # Класс главной страницы
├── tests/              # Тесты
│   ├── conftest.py     # Конфигурация pytest и фикстуры
│   ├── test_footer_navigation.py  # Тесты навигации по ссылкам
│   └── test_footer_actions.py     # Тесты кнопок действий
├── allure-results/     # Результаты Allure (генерируется)
├── Dockerfile          # Docker конфигурация
├── pytest.ini         # Конфигурация pytest
├── requirements.txt    # Зависимости Python
└── README.md          # Документация
```

## Что тестируется

- Навигация по ссылкам раздела "Компания" в футере (О нас, Вакансии, Отзывы, Контакты)
- Навигация по ссылкам раздела "Услуги" в футере (Аутстафф, Трудоустройство, Консультация)
- Кнопка "Оставить заявку" - проверка скролла без изменения URL
- Кнопка "Узнать больше" - проверка скролла без изменения URL
- Ссылка "Актуальные вакансии" - проверка редиректа на внешний сайт (ai-hunt.ru/vacancies)
- Проверка наличия всех локаторов на странице
- Проверка корректности URL после переходов

## Генерация отчетов

После запуска тестов с флагом `--alluredir`, отчеты будут сохранены в директории `allure-results/`.

Для просмотра отчета:
```bash
allure serve ./allure-results
```

Или для генерации статического отчета:
```bash
allure generate ./allure-results -o ./allure-report --clean
allure open ./allure-report
```

При возникновении вопросов или проблем, создайте issue в репозитории.
