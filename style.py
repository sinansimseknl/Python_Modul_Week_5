# Her pencere ve kendi vurgu rengi
PAGES = {
    'LoginWindow': "#2563eb",         # mavi
    'PreferencesWindow': "#16a34a",   # yeşil
    'PreferencesWindow[windowTitle="CRM - ADMIN MENU"]': "#ea580c",
    'AdminWindow': "#ea580c",         # turuncu
    'ApplicationsWindow': "#7c3aed",  # mor
    'MentorWindow': "#db2777",        # pembe
    'InterviewsWindow': "#0d9488",    # turkuaz
}

TEMPLATE = """
{w}, {w} QWidget {{ background: #d1d5db; color: #1f2937; font-size: 14px; }}
{w} QFrame#card {{ background: white; border: 2px solid {c};
                   border-radius: 16px; }}
{w} QLabel {{ background: transparent; color: {c};
              font-size: 24px; font-weight: bold; }}
{w} QLineEdit, {w} QComboBox {{ background: white; padding: 8px;
              border: 1px solid #d1d5db; border-radius: 8px; }}
{w} QLineEdit:focus {{ border: 2px solid {c}; }}
{w} QPushButton {{ background: white; border: 2px solid {c};
                   border-radius: 10px; padding: 9px; }}
{w} QPushButton:hover {{ background: {c}; color: white; }}
{w} QPushButton:pressed {{ background: #1f2937; color: white; }}
{w} QTableWidget {{ background: white; border: 1px solid #d1d5db; }}
{w} QHeaderView::section {{ background: {c}; color: white;
                            padding: 6px; border: none; }}
"""


def build_style():
    style = ""
    for window, color in PAGES.items():
        style += TEMPLATE.format(w=window, c=color)
    return style