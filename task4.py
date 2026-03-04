from typing import Callable, Dict, List


def input_error(func: Callable) -> Callable:
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "This contact does not exist."
        except (ValueError, IndexError):
            return "Enter the argument for the command"
    return inner


@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_phone(args: List[str], contacts: Dict[str, str]) -> str:
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Phone number changed."


@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    name = args[0]
    if name not in contacts:
        raise KeyError
    return contacts[name]


@input_error
def remove_contact(args: List[str], contacts: Dict[str, str]) -> str:
    name = args[0]
    if name not in contacts:
        raise KeyError
    del contacts[name]
    return "Contact removed."


def show_all(contacts: Dict[str, str]) -> str:
    if not contacts:
        return "No contacts."
    return "\n".join(f"{n}: {p}" for n, p in contacts.items())


def main():
    contacts: Dict[str, str] = {}
    while True:
        command_line = input("Enter a command: ")
        if not command_line:
            continue
        parts = command_line.split()
        cmd = parts[0].lower()
        args = parts[1:]

        if cmd in ("exit", "close", "goodbye", "quit"):
            print("Good bye!")
            break
        elif cmd == "add":
            print(add_contact(args, contacts))
        elif cmd == "change":
            print(change_phone(args, contacts))
        elif cmd == "phone":
            print(show_phone(args, contacts))
        elif cmd == "remove":
            print(remove_contact(args, contacts))
        elif cmd == "all":
            print(show_all(contacts))
        else:
            print("Unknown command")


if __name__ == "__main__":
    main()
