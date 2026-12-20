from datetime import datetime


def greet(name: str) -> str:
    return f"Привіт, {name}! Сайт працює."


def show_time() -> None:
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    print(f"Поточний час: {now}")


if __name__ == "__main__":
    print(greet("світ"))
    show_time();;;;;;;;;;
