
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QRadioButton,
    QGroupBox, QLabel, QVBoxLayout, QHBoxLayout, QButtonGroup
) 

from random import shuffle, randint

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

question_list = []
q1 = Question("корінь з 9 це?", "3", "4", "2", "5")
q2 = Question("3 в треті степені це?", "27", "17", "20", "9")
q3 = Question("5 помножити на 6 це?", "30", "11", "56", "28")

question_list.append(q1)
question_list.append(q2)
question_list.append(q3)

app = QApplication([])
window = QWidget()
window.setWindowTitle("memory card")

btn_ok = QPushButton("vidpovid")
lb_question = QLabel("dushe skladne zapitania?")
radiogroupbox = QGroupBox("varianti vidpovidey")

rbtn_1 = QRadioButton("1")
rbtn_2 = QRadioButton("2")
rbtn_3 = QRadioButton("3")
rbtn_4 = QRadioButton("4")

layaut_ans1 = QHBoxLayout()

layaut_ans2 = QVBoxLayout()
layaut_ans3 = QVBoxLayout()

layaut_ans2.addWidget(rbtn_1)
layaut_ans2.addWidget(rbtn_2)
layaut_ans3.addWidget(rbtn_3)
layaut_ans3.addWidget(rbtn_4)

layaut_ans1.addLayout(layaut_ans2)
layaut_ans1.addLayout(layaut_ans3)

radiogroupbox.setLayout(layaut_ans1)

ansGroupbox = QGroupBox("rezultat vidpovidi")
lb_result = QLabel("pravylno")
lb_correct = QLabel("pravylna vidpovid")

layaut_res = QVBoxLayout()
layaut_res.addWidget(lb_result, 0, (Qt.AlignLeft | Qt.AlignTop))
layaut_res.addWidget(lb_correct, 0, Qt.AlignHCenter)
ansGroupbox.setLayout(layaut_res)

layaut_line1 = QHBoxLayout()
layaut_line2 = QHBoxLayout()
layaut_line3 = QVBoxLayout()

layaut_line1.addWidget(lb_question, 0, Qt.AlignHCenter)
layaut_line2.addWidget(radiogroupbox)
layaut_line2.addWidget(ansGroupbox)
ansGroupbox.hide()

layaut_line3.addStretch(1)
layaut_line3.addWidget(btn_ok, 2)
layaut_line3.addStretch(1)

layaut_card = QVBoxLayout()
layaut_card.addLayout(layaut_line1, 2)
layaut_card.addLayout(layaut_line2, 8)
layaut_card.addStretch(1)
layaut_card.addLayout(layaut_line3, 1)
layaut_card.addStretch(1)
layaut_card.setSpacing(5)

window.setLayout(layaut_card)
window.resize(400, 300)
window.show()

radiogroup = QButtonGroup()
radiogroup.addButton(rbtn_1)
radiogroup.addButton(rbtn_2)
radiogroup.addButton(rbtn_3)
radiogroup.addButton(rbtn_4)

def show_result():
    radiogroupbox.hide()
    ansGroupbox.show()
    btn_ok.setText("nastupne zapitania")

def show_qesion():  
    radiogroupbox.show()
    ansGroupbox.hide()
    btn_ok.setText("vidpovid")
    radiogroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    radiogroup.setExclusive(True)

answer = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

def ask(q):
    shuffle(answer)
    answer[0].setText(q.right_answer)
    answer[1].setText(q.wrong1)
    answer[2].setText(q.wrong2)
    answer[3].setText(q.wrong3)
    lb_question.setText(q.question)
    lb_correct.setText(q.right_answer)
    show_qesion()

def show_correct(res):
    lb_result.setText(res)
    show_result()

def check_answer():
    if answer[0].isChecked():
        window.score += 1
        show_correct("pravylno")
    else:
        if answer[1].isChecked() or answer[2].isChecked() or answer[3].isChecked():
            window.score -= 1
            show_correct("nepravylno")
    

def next_question():
    window.total += 1
    cur_question = randint(0, len(question_list) - 1)
    q = question_list[cur_question]
    ask(q)

def click_ok():
    if btn_ok.text() == "vidpovid":
        check_answer()
        print("score", window.score, "z", window.total)
    else:
        next_question()

window.score = 0
window.total = 0


btn_ok.clicked.connect(click_ok)
next_question()




app.exec_()
