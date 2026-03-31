from PyQt6.QtWidgets import (QWidget, QLineEdit, QLabel,
                             QPushButton, QVBoxLayout)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QAction

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Вход')
        self.setMinimumSize(300, 300)
        self.setup_ui()
        self.configuration_widgets()
        self.styles()
        self.setup_layouts()
        self.connect_signals()


    def setup_ui(self):
        self.title_label = QLabel('Вход', self)
        self.login_label = QLabel('Логин', self)
        self.login_edit = QLineEdit(self)
        self.password_label = QLabel('Пароль', self)
        self.password_edit = QLineEdit(self)
        self.password_action = QAction(QIcon('icons/eye-fill.svg'), 'Показать пароль', self.password_edit)
        self.error_label = QLabel(self)
        self.login_btn = QPushButton('Войти', self)


    def configuration_widgets(self):
        self.title_label.setObjectName('title_label')
        self.login_label.setProperty('class', 'form_label')
        self.login_edit.setPlaceholderText('Введите логин')
        self.login_edit.setMaximumWidth(400)
        self.password_label.setProperty('class', 'form_label')
        self.password_edit.setPlaceholderText('Введите пароль')
        self.password_edit.setMaximumWidth(400)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.addAction(self.password_action, QLineEdit.ActionPosition.TrailingPosition)
        self.password_action.setCheckable(True)
        self.error_label.hide()
        self.login_btn.setObjectName('login_btn')
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)

    def styles(self):
        self.error_label.setStyleSheet("""color: red; font-size: 9px;""")

        self.setStyleSheet("""
            QWidget {
                font-size: 14px;           
                           }
            
            #title_label {
                font-size: 30px;
                font-weight: bold;          
                           }

            [class='form_label'] {
                font-size: 15px;           
                           }

            QLineEdit {
                border: 1px solid black;
                border-radius: 7px;
                padding: 5px;             
                           }

            #login_btn {
                border: 1px solid black;
                border-radius: 7px;
                padding: 5px;         
                           }
""")

    def setup_layouts(self):
        main_vbox = QVBoxLayout(self)
        main_vbox.setContentsMargins(15, 15, 15, 15)
        main_vbox.setSpacing(15)
        main_vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_vbox.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        login_vbox = QVBoxLayout()
        login_vbox.setSpacing(5)
        login_vbox.addWidget(self.login_label, alignment=Qt.AlignmentFlag.AlignLeft)
        login_vbox.addWidget(self.login_edit)
        main_vbox.addLayout(login_vbox)
        password_layout = QVBoxLayout()
        password_layout.setSpacing(5)
        password_layout.addWidget(self.password_label, alignment=Qt.AlignmentFlag.AlignLeft)
        password_layout.addWidget(self.password_edit)
        password_layout.addWidget(self.error_label, alignment=Qt.AlignmentFlag.AlignRight)
        main_vbox.addLayout(password_layout)
        main_vbox.addWidget(self.login_btn, alignment=Qt.AlignmentFlag.AlignCenter)


    def connect_signals(self):
        self.password_action.triggered.connect(self.password_visibility)

    def password_visibility(self):
        if self.password_action.isChecked():
            self.password_action.setIcon(QIcon('icons/eye-slash-fill.svg'))
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_action.setIcon(QIcon('icons/eye-fill.svg'))
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)

    def login(self):
        pass

