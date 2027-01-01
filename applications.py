from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton,
                             QTableWidget, QVBoxLayout, QHBoxLayout)


class ApplicationsWindow(QWidget):
    def __init__(self, is_admin=False):
        super().__init__()
        self.is_admin = is_admin
        self.setWindowTitle("CRM - Applications")
        self.resize(900, 500)

        title = QLabel("Applications")
        title.setObjectName("title")

        # Arama satırı (yan yana)
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        self.search_button = QPushButton("Search")
        search_row = QHBoxLayout()
        search_row.addWidget(self.search_input)
        search_row.addWidget(self.search_button)

        # Üç filtre butonu (yan yana)
        self.all_button = QPushButton("All Applications")
        self.defined_button = QPushButton("Mentor Meeting Defined")
        self.not_defined_button = QPushButton("Mentor Meeting Not Defined")
        filter_row = QHBoxLayout()
        filter_row.addWidget(self.all_button)
        filter_row.addWidget(self.defined_button)
        filter_row.addWidget(self.not_defined_button)

        # 7 sütunlu boş tablo
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            ["Date", "Name", "Email", "Phone",
             "Postcode", "Province", "Status"])
        self.table.horizontalHeader().setStretchLastSection(True)

        back_button = QPushButton("Return to Preferences Screen")
        back_button.clicked.connect(self.go_back)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addLayout(filter_row)
        layout.addWidget(self.table)
        layout.addWidget(back_button)

        # Geçici stil, tasarımı en sonda yapacağız
       
    

    def go_back(self):
        from preferences import PreferencesWindow
        self.preferences = PreferencesWindow(self.is_admin)
        self.preferences.show()
        self.close()