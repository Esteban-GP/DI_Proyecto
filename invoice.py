from PyQt6 import QtWidgets, QtCore

import globals
from conexion import Conexion
from events import Events


class Invoice():
    @staticmethod
    def buscaCli(dni):
        try:
            if dni == "" or Conexion.buscaCli(dni):
                if dni == "":
                    dni = "000000000T"
                record = Conexion.dataOneCustomer(dni)
                globals.ui.lblNamefac.setText(record[2] + ' ' + record[3])
                globals.ui.lblTypefac.setText(record[9])
                globals.ui.lblDirfac.setText(record[6] + ", " + record[8] + ', ' + record[7])
                globals.ui.lblMobilefac.setText(record[5])
                if record[10] == "True":
                    globals.ui.lblStatusfac.setText("Activo")
                else:
                    globals.ui.lblStatusfac.setText("Inactivo")
                return True
            else:
                print("No existe el Usuario")
            return False
        except Exception as error:
            print("No se pudo obtener la factura", error)


    def cleanFac(self):
        try:
            boxes = [globals.ui.txtDnifac, globals.ui.lblNamefac, globals.ui.lblTypefac,
                     globals.ui.lblDirfac, globals.ui.lblMobilefac, globals.ui.lblStatusfac]
            for box in boxes:
                box.setText("")
        except Exception as e:
            print("Error en limpiar factura", e)

    def saveInvoice(self):
        dni = globals.ui.txtDnifac.text().upper()
        try:
            if Invoice.buscaCli(dni):
                if Conexion.insertInvoice(dni):
                    mbox = QtWidgets.QMessageBox()
                    mbox.setWindowTitle("Information")
                    mbox.setIcon(QtWidgets.QMessageBox.Icon.Information)
                    mbox.setText("The invoice has been saved")
                    mbox.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Ok)
                    if mbox.exec():
                        mbox.hide
                else:
                    mbox = QtWidgets.QMessageBox()
                    mbox.setWindowTitle("Warning")
                    mbox.setIcon(QtWidgets.QMessageBox.Icon.Warning)
                    mbox.setText("Error saving the invoice.")
                    mbox.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Ok)
                    if mbox.exec():
                        mbox.hide
            else:
                mbox = QtWidgets.QMessageBox()
                mbox.setWindowTitle("Warning")
                mbox.setIcon(QtWidgets.QMessageBox.Icon.Warning)
                mbox.setText("The user is not registered")
                mbox.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Ok)
                if mbox.exec():
                    mbox.hide

            Invoice.loadInvoices(self)
        #    Invoice.activeSales()

        except Exception as e:
            print("Error en guardar factura", e)

    def loadInvoices(self):
        try:
            records = Conexion.allInvoices(self)
            index = 0
            for record in records:
                globals.ui.tblFaclist.setRowCount(index + 1)
                globals.ui.tblFaclist.setItem(index, 0, QtWidgets.QTableWidgetItem(str(record[0])))
                globals.ui.tblFaclist.setItem(index, 1, QtWidgets.QTableWidgetItem(str(record[1])))
                globals.ui.tblFaclist.setItem(index, 2, QtWidgets.QTableWidgetItem(str(record[2])))
                index += 1

        except Exception as e:
            print("Error en guardar factura", e)

    def selectInvoice(self):
        try:
            row = globals.ui.tblFaclist.selectedItems()
            dni = row[1].text()
            globals.ui.lblNumfac.setText(row[0].text())
            globals.ui.txtDnifac.setText(row[1].text())
            globals.ui.lblFechafac.setText(row[2].text())
            Invoice.buscaCli(dni)
        except Exception as e:
            print("error en selectInvoice ", e)


    @staticmethod
    def activeSales(self=None, row=None):
        try:
            # Si no se pasa fila, añadimos la primera fila
            if row is None:
                row = 0
                globals.ui.tblSales.setRowCount(1)
            else:
                # Si es fila nueva, aumentamos el rowCount
                if row >= globals.ui.tblSales.rowCount():
                    globals.ui.tblSales.setRowCount(row + 1)
            globals.ui.tblSales.setStyleSheet("""
                                               /* Fila seleccionada */
                                               QTableWidget::item:selected {
                                                   background-color: rgb(255, 255, 202);  /* Color pálido amarillo */
                                                   color: black;                          /* Color del texto al seleccionar */
                                               }
                                               """)

            # Columna 0 (código)
            globals.ui.tblSales.setItem(row, 0, QtWidgets.QTableWidgetItem(""))
            globals.ui.tblSales.item(row, 0).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

            # Columna 2 (price)
            globals.ui.tblSales.setItem(row, 2, QtWidgets.QTableWidgetItem(""))

            # Columna 3 (cantidad)
            globals.ui.tblSales.setItem(row, 3, QtWidgets.QTableWidgetItem(""))
            globals.ui.tblSales.item(row, 3).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

            # Columna 4 (total)
            globals.ui.tblSales.setItem(row, 4, QtWidgets.QTableWidgetItem(""))

        except Exception as e:
            print("Error en guardar factura", e)

    def selectProduct(self=None, item=None):
        try:
            Conexion.selectProduct(item)
        except Exception as e:
            print("Error en guardar factura", e)

    def cellsChanged(self, item):
        try:
            iva = 0.21
            row = item.row()
            col = item.column()

            # Solo reaccionar en columnas código (0) o cantidad (3)
            if col not in (0, 3):
                return

            value = item.text().strip()
            if not value:
                return

            globals.ui.tblSales.blockSignals(True)

            if col == 0:
                data = Conexion.selectProduct(value)
                if not data:
                    QtWidgets.QMessageBox.critical(None, "Error", "Product not found")
                    globals.ui.tblSales.blockSignals(False)
                    return
                # data: (nombre, precio)
                globals.ui.tblSales.setItem(row, 1, QtWidgets.QTableWidgetItem(str(data[0])))
                globals.ui.tblSales.setItem(row, 2, QtWidgets.QTableWidgetItem(str(data[1])))

            # Si ya hay producto, nombre, precio, cantidad y total
            items = [globals.ui.tblSales.item(row, c) for c in range(5)]
            if all(i and i.text().strip() for i in items):
                code = items[2].text().strip()
                name = items[3].text().strip()
                price = float(items[4].text().strip())
                qty = float(items[5].text().strip())
                tot = round(price * qty, 2)
                globals.ui.tblSales.setItem(row, 4, QtWidgets.QTableWidgetItem(f"{tot:.2f}"))

                line = [globals.ui.lblNumfac.text(), code, name, price, qty, tot]
                globals.linesales.append(line)
                print(globals.linesales)

                # Calcular subtotal acumulado
                globals.subtotal += tot
                globals.ui.lblSubtotal.setText(f"{globals.subtotal:.2f} €")
                globals.ui.lblIva.setText(f"{globals.subtotal * iva:.2f} €")
                total = round(globals.subtotal + (globals.subtotal * iva))
                globals.ui.lblTotal.setText(f"{total:.2f} €")

        except Exception as e:
            print("Error en guardar factura", e)

        finally:
            globals.ui.tblSales.blockSignals(False)

    @staticmethod
    def saveSales():
        try:
            for data in globals.linesales:
                correct = Conexion.saveSales(data)
                if globals.linesales[-1] and correct:
                    mbox = QtWidgets.QMessageBox()
                    mbox.setWindowTitle("Sales Saved")
                    mbox.setIcon(QtWidgets.QMessageBox.Icon.Information)
                    mbox.setText("Sales saved")
                    mbox.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Ok)
                    if mbox.exec():
                        print("NO ENTIENDO NADA")

        except Exception as e:
            print("Error en guardar factura", e)