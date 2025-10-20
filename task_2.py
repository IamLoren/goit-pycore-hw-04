
from typing import List, Dict


def get_cats_info(path: str) -> List[Dict[str, str]]:
    """
    Читає файл з інформацією про котів та повертає список словників.
    
    Args:
        path: Шлях до текстового файлу з даними про котів (формат: "id,name,age")
        
    Returns:
        List[Dict[str, str]]: Список словників з ключами "id", "name", "age"
    """
    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                
                try:
                    parts = line.split(',')
                    
                    if len(parts) != 3:
                        raise ValueError(
                            f"Рядок {line_number}: очікується формат 'id,name,age', "
                            f"отримано {len(parts)} полів: '{line}'"
                        )
                    
                    cat_id, name, age = parts
                    
                    if not cat_id.strip():
                        raise ValueError(
                            f"Рядок {line_number}: ID кота не може бути порожнім"
                        )
                    
                    if not name.strip():
                        raise ValueError(
                            f"Рядок {line_number}: ім'я кота не може бути порожнім"
                        )
                    
                    if not age.strip():
                        raise ValueError(
                            f"Рядок {line_number}: вік кота не може бути порожнім"
                        )
                    
                    try:
                        age_int = int(age.strip())
                        if age_int < 0:
                            raise ValueError(
                                f"Рядок {line_number}: вік кота не може бути від'ємним ({age_int})"
                            )
                        if age_int > 50:
                            print(f"Попередження: Рядок {line_number}: незвично великий вік кота ({age_int})")
                    except ValueError as e:
                        if "invalid literal" in str(e):
                            raise ValueError(
                                f"Рядок {line_number}: '{age.strip()}' не є коректним числом для віку"
                            ) from e
                        else:
                            raise
                    
                    cat_info = {
                        "id": cat_id.strip(),
                        "name": name.strip(),
                        "age": age.strip()
                    }
                    
                    cats_list.append(cat_info)
                    
                except ValueError:
                    raise
        
        if not cats_list:
            raise ValueError(
                "Файл не містить жодного коректного запису про котів"
            )
        
        return cats_list
    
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
