import sys
from PyQt6.QtWidgets import QApplication
from logic import Logic

def main() -> None:
    """Launch the voting application"""

    app = QApplication(sys.argv)
    window = Logic()
    window.setWindowTitle("Voting System")
    window.setFixedSize(400,500)
    window.show()
    app.exec()

if __name__ == "__main__":
    main()