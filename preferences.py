from PyQt6.QtWidgets import QWidget, QFrame, QLabel, QPushButton, QVBoxLayout


class PreferencesWindow(QWidget):
    def __init__(self, is_admin=False):
        super().__init__()
        self.is_admin = is_admin
        self.resize(420, 480)

        accent = "#f97316" if is_admin else "#22c55e"
        title_text = "ADMIN MENU" if is_admin else "Preferences"
        self.setWindowTitle("CRM - " + title_text)

        frame = QFrame()
        frame.setObjectName("card")
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(12)

        title = QLabel(title_text)
        title.setObjectName("title")
        layout.addWidget(title)

        self.applications_button = QPushButton("Applications")
        self.applications_button.clicked.connect(self.open_applications)
        self.mentor_button = QPushButton("Mentor Interview")
        self.mentor_button.clicked.connect(self.open_mentor)
        self.interviews_button = QPushButton("Interviews")
        self.interviews_button.clicked.connect(self.open_interviews)
        layout.addWidget(self.applications_button)
        layout.addWidget(self.mentor_button)
        layout.addWidget(self.interviews_button)

        if is_admin:
            self.admin_button = QPushButton("Admin")
            self.admin_button.clicked.connect(self.open_admin)
            layout.addWidget(self.admin_button)

        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)
        layout.addWidget(close_button)
        layout.addStretch()

        outer = QVBoxLayout(self)
        outer.addWidget(frame)

        

    def show_page(self, page):
        self.page = page
        self.page.show()
        self.close()

    def open_applications(self):
        from applications import ApplicationsWindow
        self.show_page(ApplicationsWindow(self.is_admin))

    def open_mentor(self):
        from mentor import MentorWindow
        self.show_page(MentorWindow(self.is_admin))

    def open_interviews(self):
        from interviews import InterviewsWindow
        self.show_page(InterviewsWindow(self.is_admin))

    def open_admin(self):
        from admin import AdminWindow
        self.show_page(AdminWindow())