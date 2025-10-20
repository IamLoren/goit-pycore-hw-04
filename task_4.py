
def parse_input(user_input: str) -> tuple:
 
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args: list, contacts: dict) -> str:
 
    if len(args) != 2:
        return "Error: Please provide name and phone number."
    
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list, contacts: dict) -> str:
    """
    Змінює номер телефону для існуючого контакту.
    
    Args:
        args: Список [ім'я, новий_телефон]
        contacts: Словник контактів
        
    Returns:
        str: Повідомлення про результат операції
    """
    if len(args) != 2:
        return "Error: Please provide name and new phone number."
    
    name, phone = args
    
    if name not in contacts:
        return f"Error: Contact '{name}' not found."
    
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: list, contacts: dict) -> str:
    """
    Args:
        args: Список [ім'я]
        contacts: Словник контактів
        
    Returns:
        str: Номер телефону або повідомлення про помилку
    """
    if len(args) != 1:
        return "Error: Please provide contact name."
    
    name = args[0]
    
    if name not in contacts:
        return f"Error: Contact '{name}' not found."
    
    return f"{name}: {contacts[name]}"


def show_all(contacts: dict) -> str:
    """
    Показує всі збережені контакти.
    
    Args:
        contacts: Словник контактів
        
    Returns:
        str: Список всіх контактів або повідомлення якщо список порожній
    """
    if not contacts:
        return "No contacts saved."
    
    result = "All contacts:\n"
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    
    return result.strip()


def main():
    """
    Головна функція - управляє циклом обробки команд.
    """
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        
        elif command == "hello":
            print("How can I help you?")
        
        elif command == "add":
            print(add_contact(args, contacts))
        
        elif command == "change":
            print(change_contact(args, contacts))
        
        elif command == "phone":
            print(show_phone(args, contacts))
        
        elif command == "all":
            print(show_all(contacts))
        
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()

