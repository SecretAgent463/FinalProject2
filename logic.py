import csv
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from gui import *
from pathlib import Path

class Logic(QMainWindow, Ui_ATM):
    def __init__(self):
        # sets the initial objects
        super().__init__()
        self.setupUi(self)
        self.label_4.setText("Welcome")

        self.frame.hide()

        # Connects the buttons to their functions
        self.pushButton.clicked.connect(lambda : self.login())
        self.pushButton_2.clicked.connect(lambda : self.create_account())
        self.pushButton_3.clicked.connect(lambda : self.enter())
        self.pushButton_4.clicked.connect(lambda : self.logout())

        self.lineEdit_3.setMaxLength(4)
        self.lineEdit_3.setEchoMode(QLineEdit.EchoMode.Password)

        # Set the deposit radioButton to default
        self.radioButton.setChecked(True)

    def login(self):
        """
        Defines what happens when the login button is clicked. The function
        can handle whether the file exists or not and will create the file
        if it doesn't.
        """
        path = Path("Users.csv")
        header = ["Full Name", "PIN", "Balance"]
        first: str = self.lineEdit.text()
        last: str = self.lineEdit_2.text()
        name: str = first.strip() + " " + last.strip()
        pin = self.lineEdit_3.text()
        account = False

        if path.exists():
            with open("Users.csv", "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    if name == row[0]:
                        if pin == row[1]:
                            self.frame.show()
                            self.label_4.setText(f"Welcome {name}")
                            account = True
                            self.label_7.setText(f"Your account balance is ${row[2]}")
                            self.frame_2.hide()
                if account == False:
                    self.label_4.setText(f"Account not found. Please create an account.")
        # Only runs if the file does not exist in the current directory
        else:
            self.label_4.setText(f"Account not found. Please create an account.")
            with open("Users.csv", "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)


    def create_account(self):
        """
        This function holds the logic for the create account button. It creates a file
        to hold accounts if it doesn't exist and only accepts valid input for account
        information.
        :return:
        """
        path = Path("Users.csv")
        header: list = ["Full Name", "PIN", "Balance"]
        first: str = self.lineEdit.text().strip()
        last: str = self.lineEdit_2.text().strip()
        name: str = first.strip() + " " + last.strip()
        pin = self.lineEdit_3.text()
        user_info: list = [name, pin, "0"]
        user = False

        try:
            pin = int(pin)
        except ValueError:
            self.label_4.setText(f"PIN should be four numbers.")
            return

        if path.exists():
            if first.isalpha() and last.isalpha() and len(str(pin)) == 4 and type(pin) == int:
                with open("Users.csv", "r", newline="") as f:
                    reader = csv.reader(f)
                    for row in reader:
                        if row[0] == name:
                            self.label_4.setText(f"User already has an account.")
                            user = True
                if user == False:
                    self.label_4.setText(f"Account Created Successfully. Please Log in.")
                    with open("Users.csv", "a", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow(user_info)
            elif first.isalpha() == False or last.isalpha() == False:
                self.label_4.setText(f"Both names should be alphabetic.")
            elif len(str(pin)) != 4 or type(pin) != int:
                self.label_4.setText(f"PIN should be four numbers.")
        # Only occurs if the csv file doesn't exist in the current directory
        else:
            with open("Users.csv", "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)
            if first.isalpha() and last.isalpha() and len(str(pin)) == 4 and type(pin) == int:
                self.label_4.setText(f"Account Created Successfully. Please Log in.")
                with open("Users.csv", "a", newline="") as t:
                    writer = csv.writer(t)
                    writer.writerow(user_info)
            elif first.isalpha() == False or last.isalpha() == False:
                self.label_4.setText(f"Both names should be alphabetic.")
            elif len(str(pin)) != 4 or type(pin) != int:
                self.label_4.setText(f"PIN should be four numbers.")



    def logout(self):
        """
        Clears the account information from the screed and brings the login screen back
        """
        self.lineEdit.clear()
        self.lineEdit_2.clear()
        self.lineEdit_3.clear()
        self.lineEdit_4.clear()
        self.frame.hide()
        self.label_4.setText("Welcome")
        self.label_5.setText("What would you like to do?")
        self.radioButton.setChecked(True)
        self.frame_2.show()

    def enter(self):
        """
        This function holds the logic for the enter button. User must have selected
        to deposit or withdraw and must have entered a valid amount for the action.
        """
        name = self.lineEdit.text() + " " + self.lineEdit_2.text()

        # This is done if "Deposit" is selected
        if self.radioButton.isChecked():
            self.deposit()
            with open("Users.csv", "r", newline="") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0] == name:
                        self.label_7.setText(f"Your account balance is ${row[2]}")
        # This is done if "Withdraw" is selected
        elif self.radioButton_2.isChecked():
            self.withdraw()

            with open("Users.csv", "r", newline="") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0] == name:
                        self.label_7.setText(f"Your account balance is ${row[2]}")
        else:
            self.label_5.setText("Please choose whether to deposit or withdraw.")


    def deposit(self):
        """
        If the user selects to deposit, the specified amount of money will be deposited
        into their account. Negative numbers are not accepted.
        """
        amount: int = self.lineEdit_4.text()
        name: str = self.lineEdit.text() + " " + self.lineEdit_2.text()

        # Creates a copy of account info to be updated
        with open("Users.csv", "r", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)

        try:
            amount = int(amount)
        except ValueError:
            self.label_5.setText(f"Please enter a valid amount to be deposited.")
            return

        # Updates the account balance
        for row in rows:
            if row[0] == name:
                num = int(row[2])
                num += amount
                num = str(num)
                row[2] = num

        if amount <= 0:
            self.label_4.setText(f"Please enter a valid amount to be deposited.")
        else:
            # saves the account balance
            with open("Users.csv", "w", newline="") as t:
                writer = csv.writer(t)
                writer.writerows(rows)
            self.label_5.setText("deposited Successfully.")




    def withdraw(self):
        """
        If the user decides to withdraw from their account, the specified amount will be
        taken out. Negative numbers are not accepted.
        :return:
        """
        amount: int = self.lineEdit_4.text()
        name: str = self.lineEdit.text() + " " + self.lineEdit_2.text()

        # Creates a copy of account info to be updated
        with open("Users.csv", "r", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)

        try:
            amount = int(amount)
        except ValueError:
            self.label_5.setText(f"Please enter a valid amount to be withdrawn.")
            return

        # Updates the account balance
        for row in rows:
            if row[0] == name:
                num = int(row[2])
                num -= amount
                row[2] = str(num)

        if amount <= 0:
            self.label_4.setText(f"Please enter a valid amount to be withdrawn.")
        else:
            with open("Users.csv", "r", newline="") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0] == name:
                        num = int(row[2])
                        if num < amount:
                            self.label_4.setText(f"Please enter a valid amount to be withdrawn")
                            return
                        else:
                            # Saves the updated account balance
                            with open("Users.csv", "w", newline="") as t:
                                writer = csv.writer(t)
                                writer.writerows(rows)
                            self.label_5.setText("Withdrawn Successfully.")
