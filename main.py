from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout
from PyQt6.QtGui import QFont
from random import choice

app = QApplication([])
mainWindow = QWidget()

font = QFont("Arial", 40)

mainWindow.setWindowTitle("daatriale marwyvebi")
mainWindow.resize(300, 200)

maintext = QLabel("daddy is proud of u son")

text1 = QLabel("?")
text2 = QLabel("?")
text3 = QLabel("?")

for t in (text1, text2, text3):
    t.setFont(font)
    t.setAlignment(Qt.AlignmentFlag.AlignCenter)

button1 = QPushButton("click")

mainlayout = QVBoxLayout()
row1 = QHBoxLayout()
row2 = QHBoxLayout()
row3 = QHBoxLayout()

row1.addWidget(maintext, alignment=Qt.AlignmentFlag.AlignCenter)
row2.addWidget(text1)
row2.addWidget(text2)
row2.addWidget(text3)
row3.addWidget(button1, alignment=Qt.AlignmentFlag.AlignCenter)

mainlayout.addLayout(row1)
mainlayout.addLayout(row2)
mainlayout.addLayout(row3)

mainWindow.setLayout(mainlayout)

myWords = ['🍓',  '🍌',  '🍒']

timer1 = QTimer()
timer2 = QTimer()
timer3 = QTimer()

def spin1():
    text1.setText(choice(myWords))

def spin2():
    text2.setText(choice(myWords))

def spin3():
    text3.setText(choice(myWords))

timer1.timeout.connect(spin1)
timer2.timeout.connect(spin2)
timer3.timeout.connect(spin3)

def start_spin():
    button1.setEnabled(False)

    timer1.start(100)
    timer2.start(100)
    timer3.start(100)

    QTimer.singleShot(500, stop1)
    QTimer.singleShot(1000, stop2)
    QTimer.singleShot(1500, stop3)

def stop1():
    timer1.stop()

def stop2():
    timer2.stop()

def stop3():
    timer3.stop()
    button1.setEnabled(True)
    check_win()

def check_win():
    if text1.text() == text2.text() == text3.text():
        maintext.setText("dope asf")
    else:
        maintext.setText("ur deadazz")

button1.clicked.connect(start_spin)

mainWindow.show()
app.exec()