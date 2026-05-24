import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton
from super_saiya import play_gif


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("GIF GUI App")
        self.setFixedSize(400, 400)

        layout = QVBoxLayout()

        # Label GIF
        self.label = QLabel()
        self.label.setFixedSize(300, 300)
        self.label.setStyleSheet("background-color: black;")
        self.label.setScaledContents(True)

        # Tombol
        btn_ssj = QPushButton("Super Saiyan")
        btn_loading = QPushButton("Loading")

        # Event
        btn_ssj.clicked.connect(lambda: play_gif(self.label, "ssj"))
        btn_loading.clicked.connect(lambda: play_gif(self.label, "loading"))

        layout.addWidget(self.label)
        layout.addWidget(btn_ssj)
        layout.addWidget(btn_loading)

        self.setLayout(layout)

        # default GIF
        play_gif(self.label, "loading")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())