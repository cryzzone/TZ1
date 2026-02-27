"""
Генератор тестовых данных для демонстрации модуля расчёта показателей
Создаёт различные JSON и CSV файлы для загрузки через веб-интерфейс
"""

import json
import csv
from pathlib import Path
import random


def generate_sales_data():
    """Генерация данных о продажах по месяцам"""
    months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", 
              "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
    
    data = []
    base = 50000
    
    for i, month in enumerate(months):
        value = base + random.randint(-10000, 20000) + (i * 2000)
        data.append({
            "value": value,
            "month": month,
            "year": 2024
        })
    
    return data, "sales_2024"


def generate_student_grades():
    """Генерация данных об оценках студентов"""
    students = [
        "Иванов И.И.", "Петров П.П.", "Сидоров С.С.", 
        "Козлова А.А.", "Смирнова М.М.", "Новиков Д.Д.",
        "Морозов К.К.", "Волков Е.Е.", "Соколов Н.Н.", "Лебедев В.В."
    ]
    
    data = []
    for student in students:
        grade = random.randint(60, 100)
        data.append({
            "value": grade,
            "student": student,
            "subject": "Программирование"
        })
    
    return data, "student_grades"


def generate_product_prices():
    """Генерация данных о ценах товаров"""
    products = [
        ("Ноутбук", 45000, 75000),
        ("Телефон", 15000, 50000),
        ("Планшет", 20000, 40000),
        ("Наушники", 2000, 15000),
        ("Клавиатура", 1500, 8000),
        ("Мышь", 500, 5000),
        ("Монитор", 15000, 45000),
        ("Веб-камера", 3000, 12000),
        ("Микрофон", 2500, 10000),
        ("Колонки", 3000, 15000)
    ]
    
    data = []
    for name, min_price, max_price in products:
        price = random.randint(min_price, max_price)
        data.append({
            "value": price,
            "product": name,
            "category": "Электроника"
        })
    
    return data, "product_prices"


def generate_temperature_data():
    """Генерация данных о температуре"""
    days = [f"День {i+1}" for i in range(30)]
    
    data = []
    base_temp = 20
    
    for day in days:
        temp = base_temp + random.uniform(-5, 10)
        data.append({
            "value": round(temp, 1),
            "day": day,
            "location": "Москва"
        })
    
    return data, "temperature_moscow"


def generate_employee_salaries():
    """Генерация данных о зарплатах сотрудников"""
    positions = [
        ("Программист", 80000, 150000),
        ("Дизайнер", 60000, 120000),
        ("Менеджер", 50000, 100000),
        ("Аналитик", 70000, 130000),
        ("Тестировщик", 60000, 110000)
    ]
    
    data = []
    employee_id = 1
    
    for position, min_sal, max_sal in positions:
        for _ in range(3):  # 3 сотрудника на каждую должность
            salary = random.randint(min_sal, max_sal)
            data.append({
                "value": salary,
                "employee_id": f"EMP{employee_id:03d}",
                "position": position,
                "department": "IT"
            })
            employee_id += 1
    
    return data, "employee_salaries"


def generate_website_traffic():
    """Генерация данных о посещаемости сайта"""
    data = []
    
    for day in range(1, 31):
        visitors = random.randint(500, 5000)
        data.append({
            "value": visitors,
            "day": day,
            "month": "Январь",
            "source": random.choice(["Прямой", "Поиск", "Реклама", "Соцсети"])
        })
    
    return data, "website_traffic"


def save_json(data, filename, output_dir):
    """Сохранение данных в JSON"""
    filepath = output_dir / f"{filename}.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return filepath


def save_csv(data, filename, output_dir):
    """Сохранение данных в CSV"""
    if not data:
        return None
    
    filepath = output_dir / f"{filename}.csv"
    
    # Получаем все ключи из первого элемента
    fieldnames = list(data[0].keys())
    
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    
    return filepath


def main():
    """Главная функция генерации"""
    print("=" * 60)
    print("  ГЕНЕРАТОР ТЕСТОВЫХ ДАННЫХ")
    print("  Модуль расчёта показателей")
    print("=" * 60)
    print()
    
    # Создаём директорию для тестовых данных
    output_dir = Path(__file__).parent / "tests" / "test_data"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Генераторы данных
    generators = [
        ("Продажи по месяцам", generate_sales_data),
        ("Оценки студентов", generate_student_grades),
        ("Цены товаров", generate_product_prices),
        ("Температура", generate_temperature_data),
        ("Зарплаты сотрудников", generate_employee_salaries),
        ("Посещаемость сайта", generate_website_traffic)
    ]
    
    print("Генерация файлов...\n")
    
    generated_files = []
    
    for description, generator in generators:
        data, filename = generator()
        
        # Сохраняем в JSON и CSV
        json_file = save_json(data, filename, output_dir)
        csv_file = save_csv(data, filename, output_dir)
        
        generated_files.append((description, json_file, csv_file, len(data)))
        
        print(f"✓ {description}")
        print(f"  JSON: {json_file.name}")
        print(f"  CSV:  {csv_file.name}")
        print(f"  Записей: {len(data)}")
        print()
    
    print("=" * 60)
    print(f"Всего создано файлов: {len(generators) * 2}")
    print(f"Директория: {output_dir}")
    print("=" * 60)
    print()
    print("Теперь вы можете:")
    print("1. Запустить веб-сервер: cd backend && python -m uvicorn main:app --reload")
    print("2. Открыть http://localhost:8000")
    print("3. Загрузить любой из созданных файлов через интерфейс")
    print()
    print("Все файлы находятся в папке: tests/test_data/")
    print()


if __name__ == "__main__":
    main()
