
import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізація colorama для Windows
init(autoreset=True)


def visualize_directory_structure(directory_path: Path, indent: str = "", is_last: bool = True):
    """
    Рекурсивно візуалізує структуру директорії.
    
    Args:
        directory_path: Шлях до директорії для візуалізації
        indent: Поточний рівень відступу для форматування
        is_last: Чи є елемент останнім у своєму рівні
    """
    try:
        connector = "┗ " if is_last else "┣ "
        
        if indent == "":
            # Кореневий каталог
            print(f"{Fore.BLUE}📦 {directory_path.name}{Style.RESET_ALL}")
        else:
            print(f"{indent}{connector}{Fore.BLUE}📂 {directory_path.name}{Style.RESET_ALL}")
        
        if indent == "":
            new_indent = " "
        else:
            new_indent = indent + (" ┃ " if not is_last else "   ")
        
        # Отримуємо список всіх елементів у директорії
        try:
            items = sorted(directory_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
        except PermissionError:
            print(f"{new_indent}┗ {Fore.RED}[Немає доступу]{Style.RESET_ALL}")
            return
        
        directories = [item for item in items if item.is_dir()]
        files = [item for item in items if item.is_file()]
        
        for i, directory in enumerate(directories):
            is_last_dir = (i == len(directories) - 1) and len(files) == 0
            visualize_directory_structure(directory, new_indent, is_last_dir)
        
        for i, file in enumerate(files):
            is_last_file = i == len(files) - 1
            connector = "┗ " if is_last_file else "┣ "
            print(f"{new_indent}{connector}{Fore.GREEN}📜 {file.name}{Style.RESET_ALL}")
    
    except Exception as e:
        print(f"{Fore.RED}Помилка при обробці директорії {directory_path}: {e}{Style.RESET_ALL}")


def main():

    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: Не вказано шлях до директорії{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Використання: python task_3.py <шлях_до_директорії>{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Приклад: python task_3.py /path/to/directory{Style.RESET_ALL}")
        sys.exit(1)
    
    directory_path_str = sys.argv[1]
    directory_path = Path(directory_path_str)
    
    if not directory_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не існує{Style.RESET_ALL}")
        sys.exit(1)
    
    if not directory_path.is_dir():
        print(f"{Fore.RED}Помилка: '{directory_path}' не є директорією{Style.RESET_ALL}")
        sys.exit(1)
    
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Структура директорії:{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    try:
        visualize_directory_structure(directory_path)
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Операцію перервано користувачем{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}Неочікувана помилка: {e}{Style.RESET_ALL}")
        sys.exit(1)
    
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


if __name__ == "__main__":
    main()

