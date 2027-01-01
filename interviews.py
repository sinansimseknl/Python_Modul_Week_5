from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QHBoxLayout)


class InterviewsWindow(QWidget):
    def __init__(self, is_admin=False):
        super().__init__()
        self.is_admin = is_admin
        self.setWindowTitle("CRM - Interviews")
        self.resize(700, 400)

        title = QLabel("Interviews")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        self.search_button = QPushButton("Search")
        search_row = QHBoxLayout()
        search_row.addWidget(self.search_input)
        search_row.addWidget(self.search_button)

        self.sent_button = QPushButton("Project Sent")
        self.received_button = QPushButton("Project Received")

        back_button = QPushButton("Return to Preferences Screen")
        back_button.clicked.connect(self.go_back)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addWidget(self.sent_button)
        layout.addWidget(self.received_button)
        layout.addStretch()
        layout.addWidget(back_button)

    def go_back(self):
        from preferences import PreferencesWindow
        self.preferences = PreferencesWindow(self.is_admin)
        self.preferences.show()
        self.close()