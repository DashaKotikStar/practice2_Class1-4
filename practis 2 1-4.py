# tasks_with_preloaded_data.py

class BasketballTeam:
    def __init__(self):
        # Готовые данные: 15 баскетболистов
        self.players = {
            "Леброн Джеймс": "206",
            "Стефен Карри": "191",
            "Кевин Дюрант": "211",
            "Джоэл Эмбиид": "213",
            "Яннис Антеретокунмпо": "211",
            "Никола Йокич": "211",
            "Джейсон Тэйтум": "203",
            "Джоэл Макси": "198",
            "Демар Дерозан": "201",
            "Кайри Ирвинг": "188",
            "Джимми Батлер": "201",
            "Пол Джордж": "206",
            "Кармело Энтони": "203",
            "Расселл Уэстбрук": "191",
            "Крис Пол": "183"
        }

    def add_player(self):
        name = input("Введите ФИО нового баскетболиста: ")
        height = input("Введите рост (в см): ")
        self.players[name] = height
        print("Баскетболист добавлен.")

    def remove_player(self):
        name = input("Введите ФИО для удаления: ")
        if name in self.players:
            del self.players[name]
            print("Баскетболист удалён.")
        else:
            print("Баскетболист не найден.")

    def find_player(self):
        name = input("Введите ФИО для поиска: ")
        if name in self.players:
            print(f"ФИО: {name}, рост: {self.players[name]} см")
        else:
            print("Баскетболист не найден.")

    def update_player(self):
        name = input("Введите ФИО для замены данных: ")
        if name in self.players:
            new_height = input("Введите новый рост (в см): ")
            self.players[name] = new_height
            print("Данные обновлены.")
        else:
            print("Баскетболист не найден.")

    def show_all(self):
        if self.players:
            print("\nСписок всех баскетболистов:")
            for name, height in self.players.items():
                print(f"{name}: {height} см")
        else:
            print("Список пуст.")

    def run(self):
        while True:
            print("\n--- Задание 1: Баскетболисты ---")
            print("1. Добавить")
            print("2. Удалить")
            print("3. Найти")
            print("4. Заменить")
            print("5. Показать всех")
            print("6. Назад")
            choice = input("Выберите действие (1-6): ")
            if choice == "1":
                self.add_player()
            elif choice == "2":
                self.remove_player()
            elif choice == "3":
                self.find_player()
            elif choice == "4":
                self.update_player()
            elif choice == "5":
                self.show_all()
            elif choice == "6":
                break
            else:
                print("Неверный ввод.")


class EnglishFrenchDictionary:
    def __init__(self):
        # Готовые данные: 15 слов
        self.words = {
            "hello": "bonjour",
            "goodbye": "au revoir",
            "cat": "chat",
            "dog": "chien",
            "house": "maison",
            "car": "voiture",
            "book": "livre",
            "water": "eau",
            "friend": "ami",
            "school": "école",
            "music": "musique",
            "apple": "pomme",
            "red": "rouge",
            "blue": "bleu",
            "computer": "ordinateur"
        }

    def add_word(self):
        word = input("Введите новое слово на английском: ")
        trans = input("Введите перевод на французском: ")
        self.words[word] = trans
        print("Слово добавлено.")

    def remove_word(self):
        word = input("Введите слово для удаления: ")
        if word in self.words:
            del self.words[word]
            print("Слово удалено.")
        else:
            print("Слово не найдено.")

    def find_word(self):
        word = input("Введите слово для поиска: ")
        if word in self.words:
            print(f"{word} -> {self.words[word]}")
        else:
            print("Слово не найдено.")

    def update_word(self):
        word = input("Введите слово для замены перевода: ")
        if word in self.words:
            new_trans = input("Введите новый перевод: ")
            self.words[word] = new_trans
            print("Перевод обновлён.")
        else:
            print("Слово не найдено.")

    def show_all(self):
        if self.words:
            print("\nВсе слова в словаре:")
            for eng, fr in self.words.items():
                print(f"{eng} -> {fr}")
        else:
            print("Словарь пуст.")

    def run(self):
        while True:
            print("\n--- Задание 2: Англо-французский словарь ---")
            print("1. Добавить")
            print("2. Удалить")
            print("3. Найти")
            print("4. Заменить")
            print("5. Показать все")
            print("6. Назад")
            choice = input("Выберите действие (1-6): ")
            if choice == "1":
                self.add_word()
            elif choice == "2":
                self.remove_word()
            elif choice == "3":
                self.find_word()
            elif choice == "4":
                self.update_word()
            elif choice == "5":
                self.show_all()
            elif choice == "6":
                break
            else:
                print("Неверный ввод.")


class Company:
    def __init__(self):
        # Готовые данные: 15 сотрудников
        self.staff = {
            "Иванов Иван Иванович": ["+7-900-111-11-11", "ivanov@example.com", "Менеджер", "101", "ivanov_skype"],
            "Петров Пётр Петрович": ["+7-900-222-22-22", "petrov@example.com", "Программист", "205", "petrov_skype"],
            "Сидорова Анна Владимировна": ["+7-900-333-33-33", "sidorova@example.com", "Дизайнер", "110", "anna_s"],
            "Козлов Дмитрий Сергеевич": ["+7-900-444-44-44", "kozlov@example.com", "Аналитик", "210", "dmitry_k"],
            "Морозова Елена Николаевна": ["+7-900-555-55-55", "morozova@example.com", "HR", "105", "elena_m"],
            "Волков Алексей Андреевич": ["+7-900-666-66-66", "volkov@example.com", "Тестировщик", "207", "alex_v"],
            "Новикова Ольга Павловна": ["+7-900-777-77-77", "novikova@example.com", "Бухгалтер", "103", "olga_n"],
            "Соколов Максим Юрьевич": ["+7-900-888-88-88", "sokolov@example.com", "DevOps", "209", "max_s"],
            "Лебедева Татьяна Викторовна": ["+7-900-999-99-99", "lebedeva@example.com", "Маркетолог", "112", "tanya_l"],
            "Попов Артём Игоревич": ["+7-901-111-11-11", "popov@example.com", "Продуктовый менеджер", "203", "artem_p"],
            "Кузнецова Дарья Олеговна": ["+7-901-222-22-22", "kuznetsova@example.com", "Контент-менеджер", "115", "dasha_k"],
            "Федоров Сергей Валерьевич": ["+7-901-333-33-33", "fedorov@example.com", "Системный администратор", "201", "sergey_f"],
            "Белова Мария Александровна": ["+7-901-444-44-44", "belova@example.com", "Юрист", "107", "maria_b"],
            "Громов Илья Евгеньевич": ["+7-901-555-55-55", "gromov@example.com", "Финансовый аналитик", "109", "ilya_g"],
            "Романова Виктория Дмитриевна": ["+7-901-666-66-66", "romanova@example.com", "PR-специалист", "118", "vika_r"]
        }

    def add_employee(self):
        name = input("Введите ФИО нового сотрудника: ")
        phone = input("Введите телефон: ")
        email = input("Введите email: ")
        position = input("Введите должность: ")
        cabinet = input("Введите номер кабинета: ")
        skype = input("Введите Skype: ")
        self.staff[name] = [phone, email, position, cabinet, skype]
        print("Сотрудник добавлен.")

    def remove_employee(self):
        name = input("Введите ФИО для удаления: ")
        if name in self.staff:
            del self.staff[name]
            print("Сотрудник удалён.")
        else:
            print("Сотрудник не найден.")

    def find_employee(self):
        name = input("Введите ФИО для поиска: ")
        if name in self.staff:
            data = self.staff[name]
            print(f"ФИО: {name}")
            print(f"Телефон: {data[0]}")
            print(f"Email: {data[1]}")
            print(f"Должность: {data[2]}")
            print(f"Кабинет: {data[3]}")
            print(f"Skype: {data[4]}")
        else:
            print("Сотрудник не найден.")

    def update_employee(self):
        name = input("Введите ФИО для изменения: ")
        if name in self.staff:
            print("Что изменить?")
            print("1. Телефон")
            print("2. Email")
            print("3. Должность")
            print("4. Кабинет")
            print("5. Skype")
            field = input("Выберите номер (1-5): ")
            new_val = input("Новое значение: ")
            idx = {"1": 0, "2": 1, "3": 2, "4": 3, "5": 4}.get(field)
            if idx is not None:
                self.staff[name][idx] = new_val
                print("Данные обновлены.")
            else:
                print("Неверный номер.")
        else:
            print("Сотрудник не найден.")

    def show_all(self):
        if self.staff:
            print("\nВсе сотрудники:")
            for name, data in self.staff.items():
                print(f"\nФИО: {name}")
                print(f"Телефон: {data[0]}")
                print(f"Email: {data[1]}")
                print(f"Должность: {data[2]}")
                print(f"Кабинет: {data[3]}")
                print(f"Skype: {data[4]}")
        else:
            print("Список пуст.")

    def run(self):
        while True:
            print("\n--- Задание 3: Фирма ---")
            print("1. Добавить")
            print("2. Удалить")
            print("3. Найти")
            print("4. Заменить")
            print("5. Показать всех")
            print("6. Назад")
            choice = input("Выберите действие (1-6): ")
            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.remove_employee()
            elif choice == "3":
                self.find_employee()
            elif choice == "4":
                self.update_employee()
            elif choice == "5":
                self.show_all()
            elif choice == "6":
                break
            else:
                print("Неверный ввод.")


class BookCollection:
    def __init__(self):
        # Готовые данные: 15 книг
        self.books = {
            "1984": ["Джордж Оруэлл", "Антиутопия", "1949", "328", "АСТ"],
            "Преступление и наказание": ["Фёдор Достоевский", "Роман", "1866", "672", "Эксмо"],
            "Гарри Поттер и философский камень": ["Дж. К. Роулинг", "Фэнтези", "1997", "448", "Росмэн"],
            "Мастер и Маргарита": ["Михаил Булгаков", "Роман", "1967", "480", "Азбука"],
            "Война и мир": ["Лев Толстой", "Роман", "1869", "1225", "Эксмо"],
            "Анна Каренина": ["Лев Толстой", "Роман", "1877", "864", "АСТ"],
            "Гордость и предубеждение": ["Джейн Остин", "Роман", "1813", "416", "Мир книги"],
            "Убить пересмешника": ["Харпер Ли", "Драма", "1960", "320", "АСТ"],
            "Алхимик": ["Пауло Коэльо", "Притча", "1988", "192", "Эксмо"],
            "Три товарища": ["Эрих Мария Ремарк", "Роман", "1936", "480", "Азбука"],
            "Над пропастью во ржи": ["Джером Д. Сэлинджер", "Роман", "1951", "256", "АСТ"],
            "Сто лет одиночества": ["Габриэль Гарсиа Маркес", "Магический реализм", "1967", "416", "Эксмо"],
            "Дракула": ["Брэм Стокер", "Ужасы", "1897", "480", "Азбука"],
            "Остров сокровищ": ["Роберт Льюис Стивенсон", "Приключения", "1883", "320", "Росмэн"],
            "Пикник на обочине": ["Аркадий и Борис Стругацкие", "Научная фантастика", "1972", "256", "АСТ"]
        }

    def add_book(self):
        title = input("Введите название новой книги: ")
        author = input("Введите автора: ")
        genre = input("Введите жанр: ")
        year = input("Введите год выпуска: ")
        pages = input("Введите количество страниц: ")
        publisher = input("Введите издательство: ")
        self.books[title] = [author, genre, year, pages, publisher]
        print("Книга добавлена.")

    def remove_book(self):
        title = input("Введите название книги для удаления: ")
        if title in self.books:
            del self.books[title]
            print("Книга удалена.")
        else:
            print("Книга не найдена.")

    def find_book(self):
        title = input("Введите название книги для поиска: ")
        if title in self.books:
            b = self.books[title]
            print(f"Название: {title}")
            print(f"Автор: {b[0]}")
            print(f"Жанр: {b[1]}")
            print(f"Год выпуска: {b[2]}")
            print(f"Страниц: {b[3]}")
            print(f"Издательство: {b[4]}")
        else:
            print("Книга не найдена.")

    def update_book(self):
        title = input("Введите название книги для изменения: ")
        if title in self.books:
            print("Что изменить?")
            print("1. Автор")
            print("2. Жанр")
            print("3. Год выпуска")
            print("4. Страницы")
            print("5. Издательство")
            field = input("Выберите номер (1-5): ")
            new_val = input("Новое значение: ")
            idx = {"1": 0, "2": 1, "3": 2, "4": 3, "5": 4}.get(field)
            if idx is not None:
                self.books[title][idx] = new_val
                print("Данные обновлены.")
            else:
                print("Неверный номер.")
        else:
            print("Книга не найдена.")

    def show_all(self):
        if self.books:
            print("\nВсе книги:")
            for title, data in self.books.items():
                print(f"\nНазвание: {title}")
                print(f"Автор: {data[0]}")
                print(f"Жанр: {data[1]}")
                print(f"Год: {data[2]}")
                print(f"Страниц: {data[3]}")
                print(f"Издательство: {data[4]}")
        else:
            print("Коллекция пуста.")

    def run(self):
        while True:
            print("\n--- Задание 4: Книжная коллекция ---")
            print("1. Добавить")
            print("2. Удалить")
            print("3. Найти")
            print("4. Заменить")
            print("5. Показать все")
            print("6. Назад")
            choice = input("Выберите действие (1-6): ")
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.remove_book()
            elif choice == "3":
                self.find_book()
            elif choice == "4":
                self.update_book()
            elif choice == "5":
                self.show_all()
            elif choice == "6":
                break
            else:
                print("Неверный ввод.")


def main():
    team = BasketballTeam()
    dictionary = EnglishFrenchDictionary()
    company = Company()
    books = BookCollection()

    while True:
        print("\n" + "=" * 50)
        print("Главное меню")
        print("=" * 50)
        print("1. Баскетболисты")
        print("2. Англо-французский словарь")
        print("3. Фирма")
        print("4. Книжная коллекция")
        print("5. Выход")
        choice = input("Выберите задание (1-5): ")

        if choice == "1":
            team.run()
        elif choice == "2":
            dictionary.run()
        elif choice == "3":
            company.run()
        elif choice == "4":
            books.run()
        elif choice == "5":
            print("Программа завершена.")
            break
        else:
            print("Неверный ввод.")


if __name__ == "__main__":
    main()