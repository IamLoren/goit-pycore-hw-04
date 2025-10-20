
from typing import Tuple


def total_salary(path: str) -> Tuple[int, float]:
    """
    Обчислює загальну та середню заробітну плату з файлу.
    
    Args:
        path: Шлях до текстового файлу з даними про зарплати (формат: "Ім'я,Зарплата")
        
    Returns:
        Tuple[int, float]: Кортеж з двох значень (загальна сума, середня зарплата)
    """
    try:
        total_sum = 0
        count = 0
        
        with open(path, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                
                try:
                    parts = line.split(',')
                    
                    if len(parts) != 2:
                        raise ValueError(
                            f"Рядок {line_number}: очікується формат 'Ім'я,Зарплата', "
                            f"отримано: '{line}'"
                        )
                    
                    name, salary_str = parts
                    
                    if not name.strip():
                        raise ValueError(
                            f"Рядок {line_number}: ім'я не може бути порожнім"
                        )
                    
                    if not salary_str.strip():
                        raise ValueError(
                            f"Рядок {line_number}: зарплата не може бути порожньою"
                        )
                    
                    salary = int(salary_str.strip())
                    
                    if salary < 0:
                        raise ValueError(
                            f"Рядок {line_number}: зарплата не може бути від'ємною ({salary})"
                        )
                    
                    total_sum += salary
                    count += 1
                    
                except ValueError as e:
                    if "invalid literal" in str(e):
                        raise ValueError(
                            f"Рядок {line_number}: '{salary_str.strip()}' не є коректним числом"
                        ) from e
                    else:
                        raise
        
        if count == 0:
            raise ValueError("Файл не містить жодного коректного запису про зарплату")
        
        average_salary = total_sum / count
        
        return total_sum, average_salary
    
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Файл '{path}' не знайдено. Перевірте правильність шляху."
        )
    except PermissionError:
        raise PermissionError(
            f"Немає доступу до файлу '{path}'. Перевірте права доступу."
        )
    except UnicodeDecodeError as e:
        raise ValueError(
            f"Помилка кодування файлу '{path}'. "
            f"Файл має бути у форматі UTF-8. Деталі: {e}"
        )

