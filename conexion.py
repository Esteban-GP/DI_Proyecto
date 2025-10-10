import os
from PyQt6  import QtSql, QtWidgets

class Conexion:
    def db_conexion(self = None):
        ruta_db = './data/bbdd.sqlite'

        if not os.path.isfile(ruta_db):
            QtWidgets.QMessageBox.critical(None, 'Error', 'El archivo de la base de datos no existe.',
                                           QtWidgets.QMessageBox.StandardButton.Cancel)
            return False
        db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
        db.setDatabaseName(ruta_db)

        if db.open():
            query = QtSql.QSqlQuery()
            query.exec("SELECT name FROM sqlite_master WHERE type='table';")

            if not query.next():  # Si no hay tablas
                QtWidgets.QMessageBox.critical(None, 'Error', 'Base de datos vacía o no válida.',
                                               QtWidgets.QMessageBox.StandardButton.Cancel)
                return False
            else:
                QtWidgets.QMessageBox.information(None, 'Aviso', 'Conexión Base de Datos realizada',
                                                  QtWidgets.QMessageBox.StandardButton.Ok)
                return True
        else:
            QtWidgets.QMessageBox.critical(None, 'Error', 'No se pudo abrir la base de datos.',
                                           QtWidgets.QMessageBox.StandardButton.Cancel)
            return False

    def listProv(self):
        listprov= []
        query  = QtSql.QSqlQuery()
        query.prepare("SELECT * FROM provincias")
        if query.exec():
            while query.next():
                listprov.append(query.value(1))
        return listprov

    @staticmethod
    def listMuniProv(province):

        try:
            listaMunicipios = []
            query = QtSql.QSqlQuery()
            query.prepare("SELECT * FROM municipios WHERE idprov = (SELECT idprov FROM provincias WHERE provincia = :province)")
            query.bindValue(":province", province)
            if query.exec():
                while query.next():
                    listaMunicipios.append(query.value(1))

            print(query.lastError().text())
            return  listaMunicipios
        except Exception as e:
            print("Error lista municipios", e)


    def listCustomers(self=None):
        list = []
        query = QtSql.QSqlQuery()
        query.prepare("SELECT * FROM customers WHERE historical = :true order by surname")
        query.bindValue(":true", str(True))
        if query.exec():
            while query.next():
                row = [query.value(i) for i in range(query.record().count())]
                list.append(row)
        return list

    def dataOneCustomer(dato):
        try:
            list = []
            data = str(dato).strip()
            query = QtSql.QSqlQuery()
            query.prepare("SELECT * FROM customers WHERE mobile = :data")
            query.bindValue(":data", str(data))
            if query.exec():
                while query.next():
                    for i in range(query.record().count()):
                        list.append(str(query.value(i)))
            return list
        except Exception as e:
            print("Error data", e)