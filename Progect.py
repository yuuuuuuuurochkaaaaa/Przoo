import sys
import sqlite3
import datetime as dt
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QMessageBox, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QComboBox
)


def init_db():  # создание таблиц
    con = sqlite3.connect('profile.db')
    cur = con.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value INTEGER)")

    # Таблица покупок создается, если её нет , история сохраняется
    cur.execute("""CREATE TABLE IF NOT EXISTS purchases (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT,
                    breed TEXT,
                    price INTEGER,
                    purchase_date TEXT)""")

    cur.execute("CREATE TABLE IF NOT EXISTS used_promos (code TEXT PRIMARY KEY)")

    # Проверка баланса. Если пусто - 5000 рублей
    cur.execute("SELECT value FROM settings WHERE key='balance'")
    res = cur.fetchone()
    if res is None:
        cur.execute("INSERT INTO settings (key, value) VALUES ('balance', 5000)")
    con.commit()
    con.close()


def get_b():  # Получение текущего баланса
    con = sqlite3.connect('profile.db')
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='balance'")
    bal = cur.fetchone()[0]
    con.close()
    return bal


def upd_b(nb):  # Обновление баланса в БД
    con = sqlite3.connect('profile.db')
    cur = con.cursor()
    cur.execute("UPDATE settings SET value=? WHERE key='balance'", (nb,))
    con.commit()
    con.close()


class ZooWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui()
        self.crt_dbs()
        init_db()

    def ui(self):  # Создание интерфейса главного окна
        self.setGeometry(300, 300, 400, 400)
        self.setWindowTitle('Зоомагазин')

        self.lbl = QLabel('Зоомагазин', self)
        self.lbl.setStyleSheet("font-size: 32px; font-weight: bold;")
        self.lbl.adjustSize()
        self.lbl.move((400 - self.lbl.width()) // 2, 20)

        self.b_pet = QPushButton('Питомцы', self)
        self.b_pet.resize(100, 50)
        self.b_pet.move(50, 100)
        self.b_pet.clicked.connect(self.o_pet)

        self.b_prof = QPushButton('Профиль', self)
        self.b_prof.resize(100, 50)
        self.b_prof.move(250, 100)
        self.b_prof.clicked.connect(self.o_prof)

        self.cb = QComboBox(self)
        self.cb.move(50, 180)
        self.cb.resize(300, 30)
        self.cb.addItems(["Кошки/Собаки", "Птицы", "Грызуны"])

        self.t_id = QLineEdit(self)
        self.t_id.move(50, 220)
        self.t_id.resize(150, 30)
        self.t_id.setPlaceholderText("Введите ID...")

        self.b_buy = QPushButton('Купить', self)
        self.b_buy.resize(150, 30)
        self.b_buy.move(210, 220)
        self.b_buy.clicked.connect(self.buy)

    def crt_dbs(self):  # Вызов функций создания баз данных
        self.crt_pt()
        self.crt_br()
        self.crt_gr()

    def crt_pt(self):  # База кошек и собак
        con = sqlite3.connect('pets.db')
        cur = con.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS pets (
                        id INTEGER PRIMARY KEY, type TEXT, breed TEXT, price INTEGER)""")
        cur.execute("SELECT COUNT(*) FROM pets")
        if cur.fetchone()[0] == 0:  # Заполнение при первом запуске
            an = [
                (1, 'Кошка', 'Британская короткошерстная', 15000),
                (2, 'Кошка', 'Шотландская вислоухая', 20000),
                (3, 'Кошка', 'Мейн-кун', 25000),
                (4, 'Кошка', 'Сфинкс', 18000),
                (5, 'Кошка', 'Бенгальская', 30000),
                (6, 'Собака', 'Лабрадор', 25000),
                (7, 'Собака', 'Хаски', 30000),
                (8, 'Собака', 'Немецкая овчарка', 20000),
                (9, 'Собака', 'Корги', 35000),
                (10, 'Собака', 'Пудель', 15000)
            ]
            cur.executemany("INSERT INTO pets VALUES (?, ?, ?, ?)", an)
        con.commit()
        con.close()

    def crt_br(self):  # База птиц
        con = sqlite3.connect('birds.db')
        cur = con.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS birds (
                        id INTEGER PRIMARY KEY, type TEXT, breed TEXT, price INTEGER)""")
        cur.execute("SELECT COUNT(*) FROM birds")
        if cur.fetchone()[0] == 0:
            br = [
                (1, 'Птица', 'Попугай', 5000),
                (2, 'Птица', 'Канарейка', 3000),
                (3, 'Птица', 'Волнистый попугай', 2000),
                (4, 'Птица', 'Голубь', 1500),
                (5, 'Птица', 'Сова', 10000),
                (6, 'Птица', 'Ара', 25000),
                (7, 'Птица', 'Жако', 35000),
                (8, 'Птица', 'Амазон', 28000),
                (9, 'Птица', 'Нимфа', 8000),
                (10, 'Птица', 'Чиж', 2000)
            ]
            cur.executemany("INSERT INTO birds VALUES (?, ?, ?, ?)", br)
        con.commit()
        con.close()

    def crt_gr(self):  # База грызунов
        con = sqlite3.connect('griz.db')
        cur = con.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS griz (
                        id INTEGER PRIMARY KEY, type TEXT, breed TEXT, price INTEGER)""")
        cur.execute("SELECT COUNT(*) FROM griz")
        if cur.fetchone()[0] == 0:
            gr = [
                (1, 'Грызун', 'Хомяк джунгарский', 1500),
                (2, 'Грызун', 'Хомяк сирийский', 2000),
                (3, 'Грызун', 'Морская свинка', 3500),
                (4, 'Грызун', 'Мышь белая', 500),
                (5, 'Грызун', 'Крыса декоративная', 1200),
                (6, 'Грызун', 'Шиншилла', 8000),
                (7, 'Грызун', 'Джунгарский хомяк', 1500),
                (8, 'Грызун', 'Морская свинка', 3500),
                (9, 'Грызун', 'Крыса декоративная', 1200),
                (10, 'Грызун', 'Шиншилла', 8000)
            ]
            cur.executemany("INSERT INTO griz VALUES (?, ?, ?, ?)", gr)
        con.commit()
        con.close()

    def buy(self):  # Логика покупки
        t = self.t_id.text().strip()
        if not t or not t.isdigit():
            QMessageBox.warning(self,
                                "Ошибка", "Введите корректный числовой ID.")
            return

        aid = int(t)
        cat = self.cb.currentText()

        # Определение базы по категории
        if "Кошки" in cat:
            db = 'pets'
        elif "Птицы" in cat:
            db = 'birds'
        else:
            db = 'griz'

        con = sqlite3.connect(f'{db}.db')
        cur = con.cursor()
        cur.execute(f"SELECT * FROM {db} WHERE id=?", (aid,))
        an = cur.fetchone()
        con.close()

        if not an:
            QMessageBox.warning(self,
                                "Ошибка", f"В категории '{cat}' нет ID {aid}.")
            return

        bal = get_b()
        pr = an[3]

        if bal < pr:
            QMessageBox.critical(self,
                                 "Ошибка", f"Не хватает денег!\nЦена: {pr}, баланс: {bal}")
            return

        r = QMessageBox.question(
            self,
            "Подтверждение", f"Купить {an[1]} ({an[2]}) за {pr} руб.?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if r == QMessageBox.StandardButton.Yes:
            nb = bal - pr
            upd_b(nb)

            # Удаление из каталога
            con = sqlite3.connect(f'{db}.db')
            cur = con.cursor()
            cur.execute(f"DELETE FROM {db} WHERE id=?", (aid,))
            con.commit()
            con.close()

            d = dt.datetime.now().strftime("%d.%m.%Y")# получение даты

            # Запись в историю
            con = sqlite3.connect('profile.db')
            cur = con.cursor()
            cur.execute("INSERT INTO purchases (type, breed, price, purchase_date) VALUES (?, ?, ?, ?)",
                        (an[1], an[2], pr, d))
            con.commit()
            con.close()

            self.t_id.clear()
            QMessageBox.information(self,
                                    "Успех",
                                    f"Вы купили {an[1]} ({an[2]})!\nОстаток: {nb} руб.")

    def o_pet(self):  # Открытие окна питомцев
        self.w = PetsWindow()
        self.w.show()

    def o_prof(self):  # Открытие профиля
        self.w = ProfWindow()
        self.w.show()

    def closeEvent(self, e):  # Подтверждение выхода
        r = QMessageBox.question(
            self, 'Выход', 'Закрыть Зоомагазин?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if r == QMessageBox.StandardButton.Yes:
            e.accept()
        else:
            e.ignore()


class ProfWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(350, 350, 300, 200)
        self.setWindowTitle('Профиль')

        self.b_h = QPushButton('История покупок', self)
        self.b_h.resize(200, 50)
        self.b_h.move(50, 30)
        self.b_h.clicked.connect(self.o_h)

        self.b_b = QPushButton('Баланс', self)
        self.b_b.resize(200, 50)
        self.b_b.move(50, 100)
        self.b_b.clicked.connect(self.o_b)

    def o_h(self):
        self.w = HistWindow()
        self.w.show()

    def o_b(self):
        self.w = BalWindow()
        self.w.show()






class HistWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 400, 450, 300)
        self.setWindowTitle('История покупок')

        ly = QVBoxLayout()
        self.t = QTableWidget()
        self.t.setColumnCount(4)
        self.t.setHorizontalHeaderLabels(["Тип", "Порода", "Цена", "Дата"])
        ly.addWidget(self.t)
        self.setLayout(ly)

        self.ld()  # Вызов метода загрузки

    def ld(self):  # Загрузка истории из БД
        con = sqlite3.connect('profile.db')
        cur = con.cursor()
        cur.execute("SELECT type, breed, price, purchase_date FROM purchases")
        rs = cur.fetchall()
        con.close()

        self.t.setRowCount(len(rs))

        # i это номер строки, row эт список значений в этой строке
        for i, row in enumerate(rs):
            for j, val in enumerate(row):
                self.t.setItem(i, j, QTableWidgetItem(str(val)))


class BalWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 400, 400, 300)
        self.setWindowTitle('Баланс и промокоды')

        self.p = ["DAY", "DEMOCHKA", "NEW YEAR"]

        self.l1 = QLabel('Ваш баланс:', self)
        self.l1.move(50, 30)
        self.l1.setStyleSheet("font-size: 16px;")

        self.l2 = QLabel(f'{get_b()} руб.', self)
        self.l2.move(50, 60)
        self.l2.setStyleSheet("font-size: 24px; font-weight: bold; color: green;")# Красивая надпись

        self.l3 = QLabel('Введите промокод:', self)
        self.l3.move(50, 120)

        self.inp = QLineEdit(self)
        self.inp.move(50, 150)
        self.inp.resize(280, 30)

        self.b = QPushButton('Активировать', self)
        self.b.move(50, 200)
        self.b.resize(280, 40)
        self.b.clicked.connect(self.check)

    def check(self):  # Проверка промокода
        c = self.inp.text().strip().upper()

        if c not in self.p:
            QMessageBox.warning(self, 'Ошибка', 'Неверный промокод.')
            return

        con = sqlite3.connect('profile.db')
        cur = con.cursor()
        cur.execute("SELECT code FROM used_promos WHERE code=?", (c,))
        us = cur.fetchone()
        con.close()

        if us is not None:
            QMessageBox.warning(self,
                                'Ошибка', 'Этот промокод уже был использован!')
            self.inp.clear()
            return

        nb = get_b() + 50000
        upd_b(nb)

        con = sqlite3.connect('profile.db')
        cur = con.cursor()
        cur.execute("INSERT INTO used_promos (code) VALUES (?)", (c,))
        con.commit()
        con.close()

        self.l2.setText(f'{nb} руб.')
        QMessageBox.information(self,
                                'Успех!', f'Промокод "{c}" активирован!\n+50 000 руб.')
        self.inp.clear()


class PetsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(350, 350, 300, 200)
        self.setWindowTitle('Наши питомцы')

        self.b1 = QPushButton('Птицы', self)
        self.b1.resize(100, 50)
        self.b1.move(20, 30)
        self.b1.clicked.connect(self.o_b)

        self.b2 = QPushButton('Грызуны', self)
        self.b2.resize(100, 50)
        self.b2.move(175, 30)
        self.b2.clicked.connect(self.o_g)

        self.b3 = QPushButton('Кошки/Собаки', self)
        self.b3.resize(200, 50)
        self.b3.move(50, 100)
        self.b3.clicked.connect(self.o_p)

    def o_p(self):
        self.w = PetsWin()
        self.w.show()

    def o_b(self):
        self.w = BirdsWin()
        self.w.show()

    def o_g(self):
        self.w = GrizWin()
        self.w.show()


class PetsWin(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 400, 400, 300)
        self.setWindowTitle('Кошки и Собаки')

        ly = QVBoxLayout()
        self.t = QTableWidget()
        ly.addWidget(self.t)
        self.setLayout(ly)
        self.ld()  # Загрузка данных

    def ld(self):
        con = sqlite3.connect('pets.db')
        cur = con.cursor()
        cur.execute("SELECT * FROM pets")
        rs = cur.fetchall()
        con.close()

        self.t.setColumnCount(4)
        self.t.setHorizontalHeaderLabels(["ID", "Тип", "Порода", "Цена"])
        self.t.setRowCount(len(rs))

        for i, row in enumerate(rs):
            for j, val in enumerate(row):
                self.t.setItem(i, j, QTableWidgetItem(str(val)))


class BirdsWin(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 400, 400, 300)
        self.setWindowTitle('Птицы')

        ly = QVBoxLayout()
        self.t = QTableWidget()
        ly.addWidget(self.t)
        self.setLayout(ly)
        self.ld()  # Загрузка данных

    def ld(self):
        con = sqlite3.connect('birds.db')
        cur = con.cursor()
        cur.execute("SELECT * FROM birds")
        rs = cur.fetchall()
        con.close()

        self.t.setColumnCount(4)
        self.t.setHorizontalHeaderLabels(["ID", "Тип", "Порода", "Цена"])
        self.t.setRowCount(len(rs))

        for i, row in enumerate(rs):
            for j, val in enumerate(row):
                self.t.setItem(i, j, QTableWidgetItem(str(val)))


class GrizWin(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 400, 400, 300)
        self.setWindowTitle('Грызуны')

        ly = QVBoxLayout()
        self.t = QTableWidget()
        ly.addWidget(self.t)
        self.setLayout(ly)
        self.ld()  # Загрузка данных

    def ld(self):
        con = sqlite3.connect('griz.db')
        cur = con.cursor()
        cur.execute("SELECT * FROM griz")
        rs = cur.fetchall()
        con.close()

        self.t.setColumnCount(4)
        self.t.setHorizontalHeaderLabels(["ID", "Тип", "Порода", "Цена"])#
        self.t.setRowCount(len(rs))

        for i, row in enumerate(rs):
            for j, val in enumerate(row):
                self.t.setItem(i, j, QTableWidgetItem(str(val)))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ZooWindow()
    window.show()
    sys.exit(app.exec())
