"""
Тесты для модуля расчётов
"""

import pytest
import sys
from pathlib import Path

# Добавляем путь к backend модулю
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from calculator import Calculator, CalculationError


class TestCalculator:
    """Тесты для класса Calculator"""
    
    def test_calculate_sum_valid_data(self):
        """Тест суммирования корректных данных"""
        values = [10, 20, 30, 40]
        result = Calculator.calculate_sum(values)
        assert result == 100
    
    def test_calculate_sum_empty_list(self):
        """Тест суммирования пустого списка"""
        result = Calculator.calculate_sum([])
        assert result == 0.0
    
    def test_calculate_sum_invalid_data(self):
        """Тест суммирования некорректных данных"""
        with pytest.raises(CalculationError):
            Calculator.calculate_sum([10, "invalid", 30])
    
    def test_calculate_average_valid_data(self):
        """Тест расчёта среднего значения"""
        values = [10, 20, 30, 40]
        result = Calculator.calculate_average(values)
        assert result == 25.0
    
    def test_calculate_average_empty_list(self):
        """Тест расчёта среднего для пустого списка"""
        with pytest.raises(CalculationError):
            Calculator.calculate_average([])
    
    def test_safe_divide_valid(self):
        """Тест безопасного деления"""
        result = Calculator.safe_divide(100, 4)
        assert result == 25.0
    
    def test_safe_divide_by_zero(self):
        """Тест деления на ноль"""
        with pytest.raises(CalculationError, match="Деление на ноль"):
            Calculator.safe_divide(100, 0)
    
    def test_calculate_percentage(self):
        """Тест расчёта процента"""
        result = Calculator.calculate_percentage(25, 100)
        assert result == 25.0
    
    def test_calculate_percentage_invalid_data(self):
        """Тест расчёта процента с некорректными данными"""
        with pytest.raises(CalculationError):
            Calculator.calculate_percentage("invalid", 100)
    
    def test_validate_data_empty(self):
        """Тест валидации пустых данных"""
        with pytest.raises(CalculationError, match="Данные отсутствуют"):
            Calculator.validate_data([])
    
    def test_validate_data_not_list(self):
        """Тест валидации данных не в виде списка"""
        with pytest.raises(CalculationError, match="Данные должны быть списком"):
            Calculator.validate_data("not a list")
    
    def test_validate_data_invalid_items(self):
        """Тест валидации данных с некорректными элементами"""
        with pytest.raises(CalculationError, match="Каждый элемент должен быть словарём"):
            Calculator.validate_data([1, 2, 3])
    
    def test_process_data_valid(self):
        """Тест обработки корректных данных"""
        data = [
            {"value": 100, "name": "Item 1"},
            {"value": 200, "name": "Item 2"},
            {"value": 150, "name": "Item 3"}
        ]
        result = Calculator.process_data(data, "value")
        
        assert result["total"] == 450
        assert result["average"] == 150
        assert result["count"] == 3
        assert result["min"] == 100
        assert result["max"] == 200
    
    def test_process_data_missing_field(self):
        """Тест обработки данных с отсутствующим полем"""
        data = [
            {"value": 100},
            {"name": "Item 2"}  # отсутствует поле value
        ]
        with pytest.raises(CalculationError, match="Отсутствует обязательное поле"):
            Calculator.process_data(data, "value")
    
    def test_process_data_single_item(self):
        """Тест обработки одного элемента"""
        data = [{"value": 42}]
        result = Calculator.process_data(data, "value")
        
        assert result["total"] == 42
        assert result["average"] == 42
        assert result["count"] == 1
        assert result["min"] == 42
        assert result["max"] == 42
    
    def test_calculate_median_odd(self):
        """Тест расчёта медианы для нечётного количества элементов"""
        values = [1, 3, 5, 7, 9]
        result = Calculator.calculate_median(values)
        assert result == 5
    
    def test_calculate_median_even(self):
        """Тест расчёта медианы для чётного количества элементов"""
        values = [1, 2, 3, 4]
        result = Calculator.calculate_median(values)
        assert result == 2.5
    
    def test_calculate_variance(self):
        """Тест расчёта дисперсии"""
        values = [2, 4, 4, 4, 5, 5, 7, 9]
        result = Calculator.calculate_variance(values)
        assert round(result, 2) == 4.0
    
    def test_calculate_std_deviation(self):
        """Тест расчёта стандартного отклонения"""
        values = [2, 4, 4, 4, 5, 5, 7, 9]
        result = Calculator.calculate_std_deviation(values)
        assert round(result, 2) == 2.0
    
    def test_process_data_with_new_metrics(self):
        """Тест обработки данных с новыми метриками"""
        data = [
            {"value": 10},
            {"value": 20},
            {"value": 30},
            {"value": 40},
            {"value": 50}
        ]
        result = Calculator.process_data(data, "value")
        
        assert result["total"] == 150
        assert result["average"] == 30
        assert result["median"] == 30
        assert result["count"] == 5
        assert result["min"] == 10
        assert result["max"] == 50
        assert "std_deviation" in result
