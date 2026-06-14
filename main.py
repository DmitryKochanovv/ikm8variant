from logic_module import Polynomial

def print_menu():
    print("ВАРИАНТ 8 - ПРОГРАММА ДЛЯ ОБРАБОТКИ МНОГОЧЛЕНОВ:")
    print("ВЫБЕРИТЕ ОПЦИЮ:")
    print("1) ДЛЯ УДОБСТВА: СОЗДАТЬ ИЛИ ПЕРЕЗАПИСАТЬ ФАЙЛ С ИСХОДНЫМ МНОГОЧЛЕНОМ.")
    print("2) вывести из ФАЙЛА:")
    print("3) ЗАВЕРШИТЬ РАБОТУ ПРОГРАММЫ!")


def main():
    polynomial = Polynomial()

    while True:
        print_menu()
        user_choose = input("ВЫБЕРИТЕ ОПЦИЮ ОТ 1 ДО 3:").strip()

        if user_choose == "1":
            filename = input("ВВЕДИТЕ ИМЯ ФАЙЛА .txt:").strip()
            if not filename:
                print("ОШИБКА! ИМЯ ФАЙЛА НЕ МОЖЕТ БЫТЬ ПУСТЫМ.")
                continue
            expression = input("ВВЕДИТЕ МНОГОЧЛЕН:").strip()
            try:
                with open(filename,"w", encoding="utf-8") as file:
                    file.write(expression)
                print(f"ФАЙЛ '{filename}' СОХРАНЁН!")
            except Exception as error:
                print(f"ОШИБКА! СБОЙ ПРИ СОЗДАНИИ ФАЙЛА.")

        elif user_choose == "2":
            filename = input("ВВЕДИТЕ ИМЯ ФАЙЛА ДЛЯ ЧТЕНИЯ ДАННЫХ:").strip()
            try:
                polynomial.process_file(filename)
                print("СОРТИРОВКА ОКОНЧЕНА." f"РЕЗУЛЬТАТ ДОБАВЛЕН В КОНЕЦ ФАЙЛА {filename}.")
                with open(filename,"r",encoding="utf-8") as file:
                    lines = file.read().splitlines()
                if len(lines) >= 2:
                    print(f"ИСХОДНОЕ ВЫРАЖЕНИЕ: {lines[0]}")
                    print(f"ПОСЛЕ ПРЕОБРАЗОВАНИЯ: {lines[-1]}")

            except FileNotFoundError:
                print(f"ФАЙЛ '{filename}' НЕ ОБНАРУЖЕН!")

            except ValueError as val_error:
                print(f"ОШИБКА ВАЛИДАЦИИ: {val_error}")

            except Exception as error:
                print("НЕ УДАЛОСЬ ОБРАБОТАТЬ ДАННЫЕ.")

        elif user_choose == "3":
            print("ПРОГРАММА ЗАВЕРШИЛА РАБОТУ.")
            break
        else:
            print("ОШИБКА! НЕВЕРНЫЙ ВЫБОР ОПЦИИ. ВЫБЕРИТЕ ОТ 1 ДО 3.")

if __name__ == "__main__":
    main()
