from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton,
                             QComboBox, QVBoxLayout, QHBoxLayout)


class MentorWindow(QWidget):
    def __init__(self, is_admin=False):
        super().__init__()
        self.is_admin = is_admin
        self.setWindowTitle("CRM - Mentor Interview")
        self.resize(700, 400)

        title = QLabel("Mentor Interview")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        self.search_button = QPushButton("Search")
        search_row = QHBoxLayout()
        search_row.addWidget(self.search_input)
        search_row.addWidget(self.search_button)

        self.all_button = QPushButton("All Conversations")
        self.combo = QComboBox()  # ileride filtre için
        self.combo.addItems(["Category 1", "Category 2", "Category 3"])
        self.combo.setEditable(True)

        back_button = QPushButton("Return to Preferences Screen")
        back_button.clicked.connect(self.go_back)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addWidget(self.all_button)
        layout.addWidget(self.combo)
        layout.addStretch()
        layout.addWidget(back_button)

    def go_back(self):
        from preferences import PreferencesWindow
        self.preferences = PreferencesWindow(self.is_admin)
        self.preferences.show()
        self.close()