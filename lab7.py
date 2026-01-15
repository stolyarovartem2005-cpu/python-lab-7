from datetime import date, datetime
import csv

# Клас Person

class Person:
    def __init__(self, surname: str, first_name: str, nickname: str, birth_date: str):
        self.surname = surname
        self.first_name = first_name
        self.nickname = nickname

        year, month, day = map(int, birth_date.split("-"))
        self.birth_date = date(year, month, day)

    def get_fullname(self) -> str:
        return f"{self.surname} {self.first_name}"

    def get_age(self) -> str:
        today = date.today()
        age = today.year - self.birth_date.year
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        return str(age)

# Завдання 2 — модифікація файлу

def modifier(filename: str) -> None:
    persons = []

    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    for row in rows:
        person = Person(
            row["surname"],
            row["first_name"],
            row.get("nickname", ""),
            row["birth_date"]
        )
        persons.append(person)
        row["fullname"] = person.get_fullname()
        row["age"] = person.get_age()

    fieldnames = list(rows[0].keys())

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

# Демонстрація роботи

def main():
    print("ЛР №7. Класи. Частина 1")
    print("Модифікація файлу contacts.csv")
    modifier("contacts.csv")
    print("Файл успішно оновлено")


if __name__ == "__main__":
    main()
