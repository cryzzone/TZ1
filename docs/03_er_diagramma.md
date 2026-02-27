ER-ДИАГРАММА СТРУКТУРЫ ДАННЫХ

Модуль расчета показателей

Примечание: В данном проекте не используется реляционная база данных. Представлена диаграмма структуры данных, используемых в приложении.


КОНЦЕПТУАЛЬНАЯ МОДЕЛЬ

Основные сущности:

InputData
- field: string
- data: array
Содержит DataItem

DataItem
- value: number
- name: string
- category: string
Обрабатывается в Calculation

Calculation
- values: array
Производит Results

Results
- total: number
- average: number
- median: number
- std_dev: number
- min: number
- max: number
- count: number


ЛОГИЧЕСКАЯ МОДЕЛЬ

Структура InputData:

InputData
  field: string (обязательное) - Название поля для расчетов
  data: array (обязательное) - Массив объектов DataItem

Пример:
{
  "field": "value",
  "data": [...]
}


Структура DataItem:

DataItem
  value: number (обязательное) - Числовое значение
  name: string (опциональное) - Название элемента
  category: string (опциональное) - Категория элемента
  [другие поля]: any (опциональные) - Дополнительные атрибуты

Пример:
{
  "value": 100,
  "name": "Продажи январь",
  "category": "revenue"
}


Структура Results:

Results
  total: number - Сумма всех значений
  average: number - Среднее арифметическое
  median: number - Медиана
  std_deviation: number - Стандартное отклонение
  min: number - Минимальное значение
  max: number - Максимальное значение
  count: number - Количество элементов

Пример:
{
  "total": 450.0,
  "average": 150.0,
  "median": 150.0,
  "std_deviation": 50.0,
  "min": 100.0,
  "max": 200.0,
  "count": 3
}


ДИАГРАММА ПОТОКА ДАННЫХ

1. Файл JSON / CSV / API запрос / Веб-форма
2. Парсинг данных
3. Валидация структуры
4. Извлечение значений
5. Расчет показателей
6. Округление результатов
7. Формат ответа
8. HTML таблица / JSON ответ


ДИАГРАММА КЛАССОВ

Calculator
  + validate_data()
  + calculate_sum()
  + calculate_average()
  + calculate_median()
  + calculate_variance()
  + calculate_std_deviation()
  + safe_divide()
  + process_data()

CalculationError
  + message: string

CalculationRequest
  + data: List[Dict]
  + field: string

CalculationResponse
  + success: boolean
  + results: Dict
  + error: string


АТРИБУТЫ И ТИПЫ ДАННЫХ

InputData:
  field - string - Да - Название поля для расчетов
  data - array - Да - Массив объектов с данными

DataItem:
  value - number - Да* - Числовое значение для расчетов
  name - string - Нет - Название элемента
  category - string - Нет - Категория элемента
  * - any - Нет - Любые дополнительные поля

*Обязательно, если указано в параметре field

Results:
  total - number - Сумма всех значений
  average - number - Среднее арифметическое
  median - number - Медиана
  std_deviation - number - Стандартное отклонение
  min - number - Минимальное значение
  max - number - Максимальное значение
  count - number - Количество элементов


ОГРАНИЧЕНИЯ ЦЕЛОСТНОСТИ

Обязательные поля:
- InputData.field не может быть пустым
- InputData.data не может быть пустым массивом
- DataItem должен содержать поле, указанное в InputData.field
- Значение поля для расчетов должно быть числом

Типы данных:
- Все числовые значения: float
- Строковые значения: string (UTF-8)
- Массивы: array
- Объекты: object (dictionary)

Диапазоны значений:
- Количество элементов: 1 - 100,000
- Размер файла: до 10 МБ
- Числовые значения: любые валидные float


ПРИМЕРЫ ДАННЫХ

Минимальный набор:
{
  "field": "value",
  "data": [
    {"value": 100}
  ]
}

Полный набор:
{
  "field": "sales",
  "data": [
    {
      "sales": 1000,
      "month": "Январь",
      "year": 2024,
      "region": "Москва"
    },
    {
      "sales": 1500,
      "month": "Февраль",
      "year": 2024,
      "region": "Москва"
    }
  ]
}

Результат расчетов:
{
  "success": true,
  "results": {
    "total": 2500.0,
    "average": 1250.0,
    "median": 1250.0,
    "std_deviation": 250.0,
    "min": 1000.0,
    "max": 1500.0,
    "count": 2
  }
}


СВЯЗИ МЕЖДУ СУЩНОСТЯМИ

Отношения:
- InputData содержит (1:N) DataItem
- DataItem обрабатывается в (N:1) Calculation
- Calculation производит (1:1) Results

Кардинальность:
- Один InputData содержит от 1 до N DataItem
- Один Calculation обрабатывает от 1 до N DataItem
- Один Calculation производит ровно один Results


НОРМАЛИЗАЦИЯ

Структура данных находится в третьей нормальной форме (3NF):
- Каждый атрибут атомарен
- Нет частичных зависимостей
- Нет транзитивных зависимостей