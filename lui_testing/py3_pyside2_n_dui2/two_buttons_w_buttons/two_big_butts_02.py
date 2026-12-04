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

        self.small = QPushButton("⚙")
        self.small.setFixedSize(32, 32)
        inner.addWidget(self.small, alignment=Qt.AlignTop | Qt.AlignRight)


class Demo(QWidget):
    def __init__(self):
        super().__init__()
        h_layout = QHBoxLayout(self)

        B_butt_Left = BigButton("Left")
        B_butt_Right = BigButton("Right")

        h_layout.addWidget(B_butt_Left)
        h_layout.addWidget(B_butt_Right)
        B_butt_Right.clicked.connect(self.on_big_rg_clicked)
        B_butt_Right.small.clicked.connect(self.on_small_rg_clicked)
        B_butt_Left.clicked.connect(self.on_big_lf_clicked)
        B_butt_Left.small.clicked.connect(self.on_small_lf_clicked)
        h_layout.setStretchFactor(B_butt_Left, 2)
        h_layout.setStretchFactor(B_butt_Right, 3)

    def on_big_rg_clicked(self):
        print(" big Right clicked")

    def on_small_rg_clicked(self):
        print(" small Right clicked")

    def on_big_lf_clicked(self):
        print(" big Left clicked")

    def on_small_lf_clicked(self):
        print(" small Left clicked")


app = QApplication(sys.argv)
w = Demo()
w.show()
sys.exit(app.exec())
