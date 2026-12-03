import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout


class BigButton(QPushButton):
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.setMinimumSize(200, 150)

        # A layout inside the big button holds the small one
        inner = QHBoxLayout(self)
        #inner.setContentsMargins(8, 8, 8, 8)

        self.small = QPushButton("⚙")
        self.small.setFixedSize(32, 32)
        inner.addWidget(self.small, alignment=Qt.AlignTop | Qt.AlignRight)

        self.clicked.connect(self.on_big_clicked)
        self.small.clicked.connect(self.on_small_clicked)

    def on_big_clicked(self):
        print(f"{self.name} big clicked")

    def on_small_clicked(self):
        print(f"{self.name} small clicked")


class Demo(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.addWidget(BigButton("Left"))
        layout.addWidget(BigButton("Right"))


app = QApplication(sys.argv)
w = Demo()
w.show()
sys.exit(app.exec())
