from typing import Dict, List, Union, Any


class CalculationError(Exception):
    pass


class Calculator:
    
    @staticmethod
    def validate_data(data: List[Dict[str, Any]]) -> None:
        if not data:
            raise CalculationError("Данные отсутствуют")
        
        if not isinstance(data, list):
            raise CalculationError("Данные должны быть списком")
        
        for item in data:
            if not isinstance(item, dict):
                raise CalculationError("Каждый элемент должен быть словарем")
    
    @staticmethod
    def safe_divide(numerator: Union[int, float], denominator: Union[int, float]) -> float:
        if denominator == 0:
            raise CalculationError("Деление на ноль")
        return numerator / denominator
    
    @staticmethod
    def calculate_sum(values: List[Union[int, float]]) -> float:
        if not values:
            return 0.0
        
        try:
            return sum(float(v) for v in values)
        except (ValueError, TypeError) as e:
            raise CalculationError(f"Некорректные данные для суммирования: {e}")
    
    @staticmethod
    def calculate_average(values: List[Union[int, float]]) -> float:
        if not values:
            raise CalculationError("Нет значений для расчета среднего")
        
        total = Calculator.calculate_sum(values)
        return Calculator.safe_divide(total, len(values))
    
    @staticmethod
    def calculate_percentage(part: Union[int, float], whole: Union[int, float]) -> float:
        try:
            part_float = float(part)
            whole_float = float(whole)
        except (ValueError, TypeError):
            raise CalculationError("Некорректные данные для расчета процента")
        
        return Calculator.safe_divide(part_float * 100, whole_float)
    
    @staticmethod
    def calculate_median(values: List[Union[int, float]]) -> float:
        if not values:
            raise CalculationError("Нет значений для расчета медианы")
        
        sorted_values = sorted(values)
        n = len(sorted_values)
        
        if n % 2 == 0:
            return (sorted_values[n//2 - 1] + sorted_values[n//2]) / 2
        else:
            return sorted_values[n//2]
    
    @staticmethod
    def calculate_variance(values: List[Union[int, float]]) -> float:
        if not values:
            raise CalculationError("Нет значений для расчета дисперсии")
        
        avg = Calculator.calculate_average(values)
        variance = sum((x - avg) ** 2 for x in values) / len(values)
        return variance
    
    @staticmethod
    def calculate_std_deviation(values: List[Union[int, float]]) -> float:
        variance = Calculator.calculate_variance(values)
        return variance ** 0.5
    
    @staticmethod
    def process_data(data: List[Dict[str, Any]], field: str) -> Dict[str, float]:
        Calculator.validate_data(data)
        
        values = []
        for item in data:
            if field not in item:
                raise CalculationError(f"Отсутствует обязательное поле: {field}")
            values.append(item[field])
        
        total = Calculator.calculate_sum(values)
        average = Calculator.calculate_average(values)
        median = Calculator.calculate_median(values)
        std_dev = Calculator.calculate_std_deviation(values)
        count = len(values)
        
        return {
            "total": round(total, 2),
            "average": round(average, 2),
            "median": round(median, 2),
            "std_deviation": round(std_dev, 2),
            "count": count,
            "min": round(min(values), 2),
            "max": round(max(values), 2)
        }
