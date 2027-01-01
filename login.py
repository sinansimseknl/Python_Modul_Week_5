from PyQt6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit,
                             QPushButton, QVBoxLayout)


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CRM - Login")
        self.resize(420, 420)

        # Elemanların üzerine konacağı çerçeve
        frame = QFrame()
        frame.setObjectName("card")

        title = QLabel("CRM Login")
        title.setObjectName("title")

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)  # şifreyi gizler

        self.warning = QLabel("")  # ileride "giriş başarısız" yazacak

        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.open_preferences)

        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)  # pencereyi kapatır

        # Elemanları alt alta diz
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(12)
        for item in (title, self.username, self.password,
                     self.warning, self.login_button, close_button):
            layout.addWidget(item)
        layout.addStretch()

        outer = QVBoxLayout(self)
        outer.addWidget(frame)

        # Renkler ve şekiller
        

    def open_preferences(self):
        from preferences import PreferencesWindow
        # Şimdilik: kullanıcı adı "admin" ise admin menüsü açılır
        is_admin = self.username.text() == "admin"
        self.preferences = PreferencesWindow(is_admin)
        self.preferences.show()
        self.close()