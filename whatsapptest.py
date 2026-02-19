import re

import pywhatkit


def ask_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        raw_value = input(prompt).strip()
        if not raw_value.isdigit():
            print("Please enter numbers only.")
            continue

        value = int(raw_value)
        if minimum <= value <= maximum:
            return value

        print(f"Value must be between {minimum} and {maximum}.")


def ask_phone_number() -> str:
    while True:
        phone = input("Enter phone number with country code (e.g. +14155550123): ").strip()
        if re.fullmatch(r"\+\d{8,15}", phone):
            return phone

        print("Invalid phone number format. Expected + followed by 8-15 digits.")


def main() -> None:
    phone = ask_phone_number()
    message = input("Enter the message you want to send: ").strip()
    hour = ask_int("Enter the hour (0-23): ", 0, 23)
    minute = ask_int("Enter the minute (0-59): ", 0, 59)

    pywhatkit.sendwhatmsg(phone, message, hour, minute)
    print("Message scheduled successfully.")


if __name__ == "__main__":
    main()
