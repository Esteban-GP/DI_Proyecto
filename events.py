import sys
import time

import conexion
import globals

from PyQt6 import  QtCore, QtGui, QtWidgets

class Events:
    @staticmethod
    def messageExit():
        mbox = QtWidgets.QMessageBox()
        mbox.setIcon(QtWidgets.QMessageBox.Icon.Question)
        mbox.setWindowIcon(QtGui.QIcon('./img/logo.png'))
        mbox.setWindowTitle('Exit')
        mbox.setText('Are you sure you want to exit?')
        mbox.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No)
        mbox.setDefaultButton(QtWidgets.QMessageBox.StandardButton.No)
        mbox.resize(600, 800)
        if mbox.exec() == QtWidgets.QMessageBox.StandardButton.Yes:
            sys.exit()
        else:
            mbox.hide()

    def openCalendar(self):
        try:
            globals.vencal.show()

        except Exception as e:
            print("Error en calendario", e)

    def loadData(qDate):
        try:
            data = ('{:02d}/{:02d}/{:4d}'.format(qDate.day(), qDate.month(), qDate.year()))
            if globals.ui.panPrincipal.currentIndex() == 0:
                globals.ui.txtAltacli.setText(data)
            time.sleep(0.3)
            globals.vencal.hide()

        except Exception as e:
            print("error en cargar Data", e)

    def loadProv(self):
        try:
            globals.ui.cmbProvcli.clear()
            list = conexion.Conexion().listProv()
            globals.ui.cmbProvcli.addItems(list)
        except Exception as e:
            print("Error en cargar Provincias", e)

    def loadMunicli(self):
        try:
            province = globals.ui.cmbProvcli.currentText()
            list = conexion.Conexion.listMuniProv(province)
            globals.ui.cmbMunicli.clear()
            globals.ui.cmbMunicli.addItems(list)

        except Exception as e:
            print("Error en cargar Municipios", e)

    def messageAbout(self):
        try:
            globals.about.show()
        except Exception as e:
            print("Error en about", e)

    def closeAbout(self):
        try:
            globals.about.hide()
        except Exception as e:
            print("Error en about", e)

    def resizeTabCustomer(self):
        try:
            header = globals.ui.tblCustomerlist.horizontalHeader()
            for i in range(header.count()):
                if i == 6:
                    header.setSelectionResizeMode(i, QtWidgets.QHeaderView.ResizeMode.ResizeToContents)
                else:
                    header.setSectionResizeMode(i, QtWidgets.QHeaderView.ResizeMode.Stretch)
                header_items = globals.ui.tblCustomerlist.horizontalHeaderItem(i)
                # negrita cabecera
                font = header_items.font()
                font.setBold(True)
                header_items.setFont(font)
        except Exception as e:
            print("error en resize tabla clients: ", e)