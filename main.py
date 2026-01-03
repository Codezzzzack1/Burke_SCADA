from scada_package import main_window, QApplication
import sys


if __name__ == "__main__":
    app = QApplication(sys.argv)

    main_window()

    sys.exit(app.exec())