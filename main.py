import re
import csv

# Задание 1
def task1(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Слова 3–5 букв (рус/анг, без цифр)
    words = re.findall(r"\b[a-zA-Zа-яА-Я]{3,5}\b", text)

    # Числа больше 3 знаков
    numbers = re.findall(r"\b\d{4,}\b", text)

    print("=== Задание 1 ===")
    print("Слова 3–5 букв:", words)
    print("Числа > 3 знаков:", numbers)

# Задание 2
def task2(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Открывающие теги, напр. <div>, <p class="x">, <html>
    tags = re.findall(r"<\s*([a-zA-Z0-9]+)(\s+[^>]*)?>", text)

    # Оставляем только имена тегов
    tag_names = list({name for name, _ in tags})

    print("\n=== Задание 2 ===")
    print("Открывающие теги без повторений:", tag_names)

# Задание 3
def task3(filepath, output_csv="task3_output.csv"):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Регулярные выражения для каждого поля
    ids = re.findall(r"\b\d+\b", text)
    surnames = re.findall(r"\b[А-ЯЁA-Z][а-яёa-z]+\b", text)
    emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    dates = re.findall(r"\d{4}-\d{2}-\d{2}|\d{2}[-./]\d{2}[-./]\d{4}", text)
    sites = re.findall(r"https?://[^\s]+|www\.[^\s]+", text)

    # Ограничиваем все списки до минимальной длины
    n = min(len(ids), len(surnames), len(emails), len(dates), len(sites))
    ids, surnames, emails, dates, sites = ids[:n], surnames[:n], emails[:n], dates[:n], sites[:n]

    # Формируем строки
    rows = list(zip(ids, surnames, emails, dates, sites))

    # Сохраняем в CSV
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["ID", "Фамилия", "Email", "Дата регистрации", "Сайт"])
        writer.writerows(rows)

    print("\n=== Задание 3 ===")
    print(f"Таблица сохранена в {output_csv}")




if __name__ == "__main__":
    task1("task1_ru.txt")
    task2("task2.html")
    task3("task3.txt")