## import modul
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
    QRadioButton, QGroupBox, QButtonGroup, QVBoxLayout, QHBoxLayout)
import random


APLIKASI = QApplication([])
JENDELA = QWidget()
JENDELA.setFixedSize(500, 500)
class Question:
    def __init__(self, tanya, benar, salah1, salah2, salah3):
        self.tanya = tanya
        self.benar = benar
        self.salah1 = salah1
        self.salah2 = salah2
        self.salah3 = salah3

list_kumpulan_soal = list()
list_kumpulan_soal.append(Question("planet mana yang disebut planet merah", "mars", "venus", "satrunus ", "bumi"))
list_kumpulan_soal.append(Question("yang di sebut bintang fajar", "venus", "uranus", "merku", "jupiter"))
list_kumpulan_soal.append(Question("planet apa yang besar??", "jupiter", "bumi", "neptunus", "mars"))
list_kumpulan_soal.append(Question("karakter sanrio apa yang berbentuk telur?", "gudetama", "kiki n lala", "kuromi", "pompompurin"))
list_kumpulan_soal.append(Question("karakter sanrio apa yang paling populer?", "Hello kitty", "Rilakkuma", "keropi", "Gudetama"))


soal = QLabel("karakter sanrio apa yang berbentuk telur?")
tombol = QPushButton("JAWAB")
tombol_r1 = QRadioButton("gudetama")
tombol_r2 = QRadioButton("cinamorol")
tombol_r3 = QRadioButton("kuromi")
tombol_r4 = QRadioButton("pompompurin")
grup_radio = QGroupBox("manaa yang benar yee")
benarsalah = QLabel("BENAR/SALAH")
jawaban_benar = QLabel("JAWABAN BENAR")
grup_jawaban = QGroupBox("HASILNYA")

garis_v_grupjawaban = QVBoxLayout()
garis_v_grupjawaban.addWidget(benarsalah)
garis_v_grupjawaban.addWidget(jawaban_benar, alignment=Qt.AlignHCenter)
grup_jawaban.setLayout(garis_v_grupjawaban)

garis_v_grupradio = QVBoxLayout() 
garis_h1_grupradio = QHBoxLayout()
garis_h2_grupradio = QHBoxLayout()
garis_h1_grupradio.addWidget(tombol_r1)
garis_h1_grupradio.addWidget(tombol_r2)
garis_h2_grupradio.addWidget(tombol_r3)
garis_h2_grupradio.addWidget(tombol_r4)
garis_v_grupradio.addLayout(garis_h1_grupradio)
garis_v_grupradio.addLayout(garis_h2_grupradio)
grup_radio.setLayout(garis_v_grupradio) 

garis_v_utama = QVBoxLayout() 
garis_v_utama.addWidget(soal, alignment=Qt.AlignHCenter) 
garis_v_utama.addWidget(grup_radio) 
garis_v_utama.addWidget(grup_jawaban) 
garis_v_utama.addWidget(tombol)
JENDELA.setLayout(garis_v_utama)


grup_radio.show()
grup_jawaban.hide()



kelompok_radio = QButtonGroup()
kelompok_radio.addButton(tombol_r1)
kelompok_radio.addButton(tombol_r2)
kelompok_radio.addButton(tombol_r3)
kelompok_radio.addButton(tombol_r4)


def show_result():
    grup_radio.hide()
    grup_jawaban.show()
    tombol.setText("PERTANYAAN BERIKUTNYA")


def show_question():
    grup_jawaban.hide() 
    grup_radio.show() 
    tombol.setText("JAWAB") 
    kelompok_radio.setExclusive(False)
    tombol_r1.setChecked(False)
    tombol_r2.setChecked(False)
    tombol_r3.setChecked(False)
    tombol_r4.setChecked(False)
    kelompok_radio.setExclusive(True)


def start_test():
    if tombol.text() == "JAWAB":
        check_answer()
    else:
        next_question()


list_tombol_radio = [tombol_r1, tombol_r2, tombol_r3, tombol_r4]
def ask(pertanyaan):
    random.shuffle(list_tombol_radio)
    list_tombol_radio[0].setText(pertanyaan.benar)
    list_tombol_radio[1].setText(pertanyaan.salah1)
    list_tombol_radio[2].setText(pertanyaan.salah2)
    list_tombol_radio[3].setText(pertanyaan.salah3)
    soal.setText(pertanyaan.tanya)
    jawaban_benar.setText(pertanyaan.benar)
    show_question()


def check_answer():
    if list_tombol_radio[0].isChecked(): 
        benarsalah.setText("BETULLLLL")
        JENDELA.yang_benar += 1
        print("--------------------")
        print("Total benar:", JENDELA.yang_benar)
        print("Total soal:", JENDELA.jumlah_soal)
        print("Rating:",  (JENDELA.yang_benar/JENDELA.jumlah_soal)*100)
    else:
        benarsalah.setText("YAHHH SALAH!!!")
    show_result()
JENDELA.soal_saat_ini = -1

def next_question():
    #JENDELA.soal_saat_ini += 1
    #if JENDELA.soal_saat_ini == len(list_kumpulan_soal):
       # JENDELA.soal_saat_ini = 0
    #ask(list_kumpulan_soal [JENDELA.soal_saat_ini])
    JENDELA.jumlah_soal += 1
    soal_acak = random.randint(0, len(list_kumpulan_soal)-1)
    ask(list_kumpulan_soal[soal_acak])
    print("--------------------")
    print("Total benar:", JENDELA.yang_benar)
    print("Total soal:", JENDELA.jumlah_soal)

JENDELA.yang_benar = 0
JENDELA.jumlah_soal = 0
next_question()

tombol.clicked.connect(start_test)

JENDELA.show()
APLIKASI.exec_()
