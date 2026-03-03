import zipfile
import os

# Константы с наименованием папки и пути к архиву
DIR_NAME = 'resources2'
ARCHIVE_PATH = 'resources/my_archive.zip'

# 1. Создаем папку для архива
if not os.path.exists(DIR_NAME):
    os.mkdir(DIR_NAME)
    print(f'Папка {DIR_NAME} создана')
else:
    print(f'Папка {DIR_NAME} уже существует')

# 2. Создаём тестовые файлы
with open('test.txt', 'w', encoding='windows-1251') as file:
    file.write('Это текстовый файл\nВторая строка')

with open('test.csv', 'w', encoding='windows-1251') as file:
    file.write('Имя,Возраст,Город\n')
    file.write('Иван,25,Москва\n')
    file.write('Мария,30,СПб\n')
    file.write('Петр,35,Казань')

# 3. Упаковываем в ZIP
with zipfile.ZipFile(ARCHIVE_PATH, 'w') as zipf:
    zipf.write('test.txt')
    zipf.write('test.csv')

# 4. Удаляем исходные файлы
os.remove('test.txt')
os.remove('test.csv')

print(f'Архив создан: {ARCHIVE_PATH}\n' + "-" * 40)

# 5. Читаем и проверяем архив
print("Читаем архив...")

with zipfile.ZipFile(ARCHIVE_PATH, 'r') as zipf:
    # 6. Смотрим, что внутри
    print("Файлы в архиве:")
    for file_name in zipf.namelist():
        print(f" Файл - {file_name}")

    print("\n" + "-" * 20)

    # 7. Читаем каждый файл
    for file_name in zipf.namelist():
        print(f"\nСодержимое {file_name}:")
        with zipf.open(file_name) as f:
            content = f.read().decode('windows-1251')
            print(content)
            print("-" * 20)

    # 8. Проведение проверок на сущности
    print("\nВыполняем проверки:")

    # Проверка 1: есть ли файлы
    assert 'test.txt' in zipf.namelist(), "Нет файла test.txt"
    assert 'test.csv' in zipf.namelist(), "Нет файла test.csv"
    print("Все нужные файлы находятся в архиве")

    # Проверка 2: содержимое test.txt
    with zipf.open('test.txt') as file:
        text = file.read().decode('windows-1251')
        assert 'текстовый' in text, "Неверное содержимое test.txt"
    print("УСПЕШНО! - test.txt в порядке")

    # Проверка 3: содержимое test.csv
    with zipf.open('test.csv') as file:
        csv_text = file.read().decode('windows-1251')
        assert 'Иван' in csv_text, "Нет Ивана в CSV"
        assert 'Мария' in csv_text, "Нет Марии в CSV"
    print("УСПЕШНО! - test.csv в порядке")

print("\nГотово! Все проверки пройдены!")