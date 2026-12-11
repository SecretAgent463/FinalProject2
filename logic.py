import csv

from PyQt6.QtWidgets import *
from gui import *
from pathlib import Path

class Logic(QMainWindow, Ui_ATM):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.label_4.setText("Welcome")


        self.layout = QVBoxLayout(self.frame)
        self.layout.addWidget(self.label_5)
        self.layout.addWidget(self.radioButton)
        self.layout.addWidget(self.radioButton_2)
        self.layout.addWidget(self.lineEdit_4)
        self.layout.addWidget(self.label_6)
        self.layout.addWidget(self.label_7)
        self.layout.addWidget(self.pushButton_3)
        self.layout.addWidget(self.pushButton_4)


        self.frame.hide()

        self.pushButton.clicked.connect(lambda : self.login())
        self.pushButton_2.clicked.connect(lambda : self.create_account())

        self.pushButton_4.clicked.connect(lambda : self.logout())



    def login(self):
        path = Path("Users.csv")
        header = ["Full Name", "PIN", "Balance"]
        first: str = self.lineEdit.text().strip()
        last: str = self.lineEdit_2.text().strip()
        name: str = first + " " + last
        pin = self.lineEdit_3.text()
        account = False

        if path.exists():
            with open("Users.csv", "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    if name == row[0] and pin == row[1]:
                        self.frame.show()
                        self.label_4.setText(f"Welcome {name}")
                        account = True
                if account == False:
                    self.label_4.setText(f"Account not found. Please create an account.")
        else:
            self.label_4.setText(f"Account not found. Please create an account.")
            with open("Users.csv", "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)


    def create_account(self):
        path = Path("Users.csv")
        header = ["Full Name", "PIN", "Balance"]
        first: str = self.lineEdit.text().strip()
        last: str = self.lineEdit_2.text().strip()
        name: str = self.lineEdit.text() + " " + self.lineEdit_2.text()
        pin = self.lineEdit_3.text()
        user_info = [name, pin, "0"]

        try:
            pin = int(pin)
        except ValueError:
            self.label_4.setText(f"PIN should be four numbers.")
            return

        if path.exists():
            if first.isalpha() and last.isalpha() and len(str(pin)) == 4 and type(pin) == int:
                self.label_4.setText(f"Account Created Successfully. Please Log in.")
                with open("Users.csv", "a", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(user_info)
            elif first.isalpha() == False or last.isalpha() == False:
                self.label_4.setText(f"Both names should be alphabetic.")
            elif len(str(pin)) != 4 or type(pin) != int:
                self.label_4.setText(f"PIN should be four numbers.")

        else:
            with open("Users.csv", "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)
            if first.isalpha() and last.isalpha() and len(str(pin)) == 4 and type(pin) == int:
                self.label_4.setText(f"Account Created Successfully. Please Log in.")
                with open("Users.csv", "a", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(user_info)
            elif first.isalpha() == False or last.isalpha() == False:
                self.label_4.setText(f"Both names should be alphabetic.")
            elif len(str(pin)) != 4 or type(pin) != int:
                self.label_4.setText(f"PIN should be four numbers.")

    def logout(self):
        self.lineEdit.clear()
        self.lineEdit_2.clear()
        self.lineEdit_3.clear()
        self.frame.hide()

    def enter(self):
        pass
