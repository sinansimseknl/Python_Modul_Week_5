from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
                             QTableWidget, QVBoxLayout, QHBoxLayout)


class AdminWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CRM - Admin Menu")
        self.resize(800, 500)

        title = QLabel("Admin Menu")
        self.event_button = QPushButton("Event Record")
        self.mail_button = QPushButton("Mail")
        button_row = QHBoxLayout()
        button_row.addWidget(self.event_button)
        button_row.addWidget(self.mail_button)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(
            ["Event", "Date", "Participant", "Email"])
        self.table.horizontalHeader().setStretchLastSection(True)

        back_button = QPushButton("Preferences - Return to Admin Screen")
        back_button.clicked.connect(self.go_back)
        exit_button = QPushButton("Exit")
        exit_button.clicked.connect(QApplication.quit)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addLayout(button_row)
        layout.addWidget(self.table)
        layout.addWidget(back_button)
        layout.addWidget(exit_button)

    def go_back(self):
        from preferences import PreferencesWindow
        self.preferences = PreferencesWindow(True)
        self.preferences.show()
        self.close()