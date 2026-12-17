"""Smart lock chatbot simulation. All state lasts for one session."""

from getpass import getpass
from hmac import compare_digest


class SmartLock:
    def __init__(self, password):
        if not password.strip():
            raise ValueError("Choose a nonempty demo password.")
        self._password = password.encode("utf-8")
        self.is_locked = True

    def get_status(self):
        return "LOCKED" if self.is_locked else "UNLOCKED"

    def lock(self):
        self.is_locked = True

    def unlock(self, attempt):
        if not compare_digest(self._password, attempt.encode("utf-8")):
            return False
        self.is_locked = False
        return True


def run_chatbot():
    print("Smart Lock | Simulation only. Use a temporary demo password.")
    try:
        while True:
            password = getpass("Set a session password: ")
            if password.strip():
                break
            print("Please enter a nonempty password.")
        door = SmartLock(password)
        print("Door is LOCKED. Commands: status, lock, unlock, exit.")
        while True:
            command = input("You: ").strip().lower().rstrip("?")
            if command == "exit":
                break
            if command in ("status", "is my door locked"):
                print("Door is " + door.get_status() + ".")
            elif command == "lock":
                door.lock()
                print("Door is LOCKED.")
            elif command == "unlock":
                if door.unlock(getpass("Session password: ")):
                    print("Door is UNLOCKED.")
                else:
                    print("Incorrect password. Door state unchanged.")
            else:
                print("Use status, lock, unlock or exit. Enter passwords only at the prompt.")
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    run_chatbot()
