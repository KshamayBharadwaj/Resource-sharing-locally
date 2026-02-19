import re
from argparse import ArgumentParser, Namespace


def is_valid_phone_number(phone: str) -> bool:
    return re.fullmatch(r"\+\d{8,15}", phone) is not None


def normalize_message(raw_message: str) -> str:
    message = " ".join(raw_message.split())
    if not message:
        raise ValueError("Message cannot be empty.")
    return message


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
        if is_valid_phone_number(phone):
            return phone

        print("Invalid phone number format. Expected + followed by 8-15 digits.")


def parse_args() -> Namespace:
    parser = ArgumentParser(description="Schedule a WhatsApp message using pywhatkit.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate input and print what would be scheduled without sending.",
    )
    return parser.parse_args()


def schedule_message(phone: str, message: str, hour: int, minute: int) -> None:
    import pywhatkit

    pywhatkit.sendwhatmsg(phone, message, hour, minute)


def main() -> None:
    args = parse_args()
    phone = ask_phone_number()
    try:
        message = normalize_message(input("Enter the message you want to send: ").strip())
    except ValueError as exc:
        print(exc)
        return
    hour = ask_int("Enter the hour (0-23): ", 0, 23)
    minute = ask_int("Enter the minute (0-59): ", 0, 59)

    print(f"Scheduling message for {phone} at {hour:02d}:{minute:02d}.")

    if args.dry_run:
        print("Dry run enabled. Message was not sent.")
        return

    schedule_message(phone, message, hour, minute)
    print("Message scheduled successfully.")


if __name__ == "__main__":
    main()
