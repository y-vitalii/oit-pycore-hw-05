from decorators import input_error


contacts = {}


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def main():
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
            print(show_all_contacts(contacts))    
        else:
            print("Invalid command.")

@input_error
def add_contact(args, contacts):
    """Add a new contact with a name and phone number."""
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def change_contact(args, contacts):
    """Change phone number for a contact."""
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact changed"
    
    return "No contact found"

@input_error
def show_phone(args, contacts):
    """Show phone number for a contact."""
    name = args[0]

    if name in contacts:
        return contacts[name]    
    return "No contact found"

@input_error
def show_all_contacts(contacts):
    """Show all contacts."""
    return contacts


if __name__ == "__main__":
    main()