import sys
from tkinter import Image

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QDialog, QApplication

from layout import Ui_Dialog


class My_Dialog(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.downloadLabel.setText("2")
        self.ui.downloadButton.clicked.connect(self.download)


        self.show()


    #def previous(self):

    #def next(self):

    def download(self):
        newDownload = int(self.ui.downloadLabel.text())
        newDownload += 1

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = My_Dialog()
    sys.exit(app.exec())