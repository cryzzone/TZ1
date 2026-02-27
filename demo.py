"""
Демонстрационная программа для модуля расчёта показателей
Создаёт тестовые данные и демонстрирует работу модуля
"""

import sys
from pathlib import Path
import json

# Добавляем путь к backend модулю
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from calculator import Calculator, CalculationError


def print_separator():
    """Печать разделителя"""
    print("=" * 60)


def print_header(text):
    """Печать заголовка"""
    print_separator()
    print(f"  {text}")
    print_separator()


def demo_basic_calculations():
    """Демонстрация базовых расчётов"""
    print_header("ДЕМОНСТРАЦИЯ 1: Базовые расчёты")
    
    data = [
        {"value": 100, "name": "Продажи январь"},
        {"value": 150, "name": "Продажи февраль"},
        {"value": 200, "name": "Продажи март"},
        {"value": 175, "name": "Продажи апрель"}
    ]
    
    print("\nВходные данные:")
    for item in data:
        print(f"  - {item['name']}: {item['value']}")
    
    calculator = Calculator()
    results = calculator.process_data(data, "value")
    
    print("\nРезультаты расчётов:")
    print(f"  Количество элементов: {results['count']}")
    print(f"  Сумма: {results['total']}")
    print(f"  Среднее значение: {results['average']}")
    print(f"  Минимум: {results['min']}")
    print(f"  Максимум: {results['max']}")


def demo_percentage_calculation():
    """Демонстрация расчёта процентов"""
    print_header("ДЕМОНСТРАЦИЯ 2: Расчёт процентов")
    
    total_sales = 1000
    department_sales = 250
    
    print(f"\nОбщие продажи: {total_sales}")
    print(f"Продажи отдела: {department_sales}")
    
    calculator = Calculator()
    percentage = calculator.calculate_percentage(department_sales, total_sales)
    
    print(f"\nДоля отдела: {percentage}%")


def demo_error_handling():
    """Демонстрация обработки ошибок"""
    print_header("ДЕМОНСТРАЦИЯ 3: Обработка ошибок")
    
    # Ошибка 1: Деление на ноль
    print("\n1. Попытка деления на ноль:")
    try:
        calculator = Calculator()
        calculator.safe_divide(100, 0)
    except CalculationError as e:
        print(f"   ✓ Ошибка перехвачена: {e}")
    
    # Ошибка 2: Отсутствие обязательного поля
    print("\n2. Отсутствие обязательного поля:")
    try:
        data = [
            {"value": 100},
            {"name": "Без значения"}  # нет поля value
        ]
        calculator = Calculator()
        calculator.process_data(data, "value")
    except CalculationError as e:
        print(f"   ✓ Ошибка перехвачена: {e}")
    
    # Ошибка 3: Пустые данные
    print("\n3. Пустые данные:")
    try:
        calculator = Calculator()
        calculator.process_data([], "value")
    except CalculationError as e:
        print(f"   ✓ Ошибка перехвачена: {e}")


def demo_complex_data():
    """Демонстрация работы со сложными данными"""
    print_header("ДЕМОНСТРАЦИЯ 4: Сложные данные")
    
    data = [
        {"price": 1500, "product": "Ноутбук", "category": "Электроника"},
        {"price": 800, "product": "Телефон", "category": "Электроника"},
        {"price": 300, "product": "Наушники", "category": "Аксессуары"},
        {"price": 150, "product": "Мышь", "category": "Аксессуары"},
        {"price": 2000, "product": "Монитор", "category": "Электроника"}
    ]
    
    print("\nТоварный каталог:")
    for item in data:
        print(f"  - {item['product']} ({item['category']}): {item['price']} руб.")
    
    calculator = Calculator()
    results = calculator.process_data(data, "price")
    
    print("\nАнализ цен:")
    print(f"  Всего товаров: {results['count']}")
    print(f"  Общая стоимость: {results['total']} руб.")
    print(f"  Средняя цена: {results['average']} руб.")
    print(f"  Самый дешёвый: {results['min']} руб.")
    print(f"  Самый дорогой: {results['max']} руб.")


def demo_file_generation():
    """Генерация тестовых файлов"""
    print_header("ДЕМОНСТРАЦИЯ 5: Генерация тестовых файлов")
    
    # Генерация данных о продажах
    sales_data = []
    months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь"]
    base_value = 100
    
    for i, month in enumerate(months):
        sales_data.append({
            "month": month,
            "sales": base_value + (i * 25),
            "expenses": base_value - (i * 10),
            "profit": (base_value + (i * 25)) - (base_value - (i * 10))
        })
    
    # Сохранение в JSON
    output_file = Path(__file__).parent / "tests" / "test_data" / "demo_sales.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(sales_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✓ Создан файл: {output_file.name}")
    print("\nСодержимое:")
    for item in sales_data:
        print(f"  {item['month']}: продажи={item['sales']}, расходы={item['expenses']}, прибыль={item['profit']}")
    
    # Расчёт показателей
    calculator = Calculator()
    
    print("\n--- Анализ продаж ---")
    sales_results = calculator.process_data(sales_data, "sales")
    print(f"Средние продажи: {sales_results['average']}")
    
    print("\n--- Анализ прибыли ---")
    profit_results = calculator.process_data(sales_data, "profit")
    print(f"Общая прибыль: {profit_results['total']}")
    print(f"Средняя прибыль: {profit_results['average']}")


def demo_module_integration():
    """Демонстрация использования модуля из другого кода"""
    print_header("ДЕМОНСТРАЦИЯ 6: Интеграция модуля")
    
    print("\nПример использования модуля в другой программе:\n")
    
    code_example = '''
# Импорт модуля
from calculator import Calculator, CalculationError

# Создание экземпляра
calc = Calculator()

# Подготовка данных
data = [
    {"value": 100},
    {"value": 200},
    {"value": 150}
]

# Выполнение расчётов
try:
    results = calc.process_data(data, "value")
    print(f"Сумма: {results['total']}")
    print(f"Среднее: {results['average']}")
except CalculationError as e:
    print(f"Ошибка: {e}")
'''
    
    print(code_example)
    
    print("\nВыполнение примера:")
    data = [{"value": 100}, {"value": 200}, {"value": 150}]
    calc = Calculator()
    results = calc.process_data(data, "value")
    print(f"  Сумма: {results['total']}")
    print(f"  Среднее: {results['average']}")


def main():
    """Главная функция"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "МОДУЛЬ РАСЧЁТА ПОКАЗАТЕЛЕЙ" + " " * 22 + "║")
    print("║" + " " * 15 + "Демонстрационная программа" + " " * 17 + "║")
    print("╚" + "═" * 58 + "╝")
    print("\n")
    
    demos = [
        ("1", "Базовые расчёты", demo_basic_calculations),
        ("2", "Расчёт процентов", demo_percentage_calculation),
        ("3", "Обработка ошибок", demo_error_handling),
        ("4", "Сложные данные", demo_complex_data),
        ("5", "Генерация файлов", demo_file_generation),
        ("6", "Интеграция модуля", demo_module_integration),
        ("0", "Выход", None)
    ]
    
    while True:
        print("\nВыберите демонстрацию:")
        for num, name, _ in demos:
            print(f"  [{num}] {name}")
        
        choice = input("\nВаш выбор: ").strip()
        
        if choice == "0":
            print("\nДо свидания!")
            break
        
        for num, name, func in demos:
            if choice == num and func:
                print("\n")
                func()
                input("\n\nНажмите Enter для продолжения...")
                break
        else:
            if choice != "0":
                print("\n⚠ Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
