from PyQt6.QtWidgets import (QApplication,QTableWidgetItem, 
                            QMessageBox)
import sqlite3
import requests

def creacionTabla (self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS empleados
               (Cedula TEXT PRIMARY KEY NOT NULL,
                Nombre TEXT NOT NULL,
                Apellido TEXT NOT NULL,
                Monto FLOAT,
                Banco TEXT NOT NULL,
                Departamento TEXT,
                fecha_contratacion DATE,
                TIENDA TEXT,
                Telefono int,
                Diasfaltantes float default 0,
                horasfaltantes float default 0)''')
            conn.commit()
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
        
        

def creacionTablaNomina (self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS NOMINA
               (Cedula TEXT NOT NULL,
                Nombre TEXT NOT NULL,
                Apellido TEXT NOT NULL,
                MontoDl DECIMAL(10, 2),
                MontoBs DECIMAL(10, 2),
                Banco TEXT NOT NULL,
                Departamento TEXT,
                fecha_Nomina DATE Default CURRENT_DATE,
                TIENDA TEXT,
                Telefono int,
                ID int,
                Diasfaltantes float default 0,
                Horasfaltantes float default 0,
                TasaDeCambio float)''')
            conn.commit()
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
        
def Config(self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
         
            cursor.execute('''CREATE TABLE IF NOT EXISTS CONFIG
               (IDTelegram  TEXT        DEFAULT "",
               Banco TEXT               DEFAULT "0191 Banco Nacional de Crédito,0174 Banplus,0172 Bancamiga,0168 Bancrecer,0163 Banco del Tesoro,0157 DelSur,0138 Banco Plaza,0134 Banesco,0128 Banco Caroní,0115 Banco Exterior,0114 Bancaribe,0102 Banco de Venezuela,0105 Banco MercantiL,0108 Banco Provincial",
               Departamento TEXT        DEFAULT "Vendedor,Depositario,Cajera",
               Tienda TEXT              DEFAULT "DTB,SAAS,LUNA,HM,DISTRI,BARATO,BOLIVAR,ATLANTICO",
               ID INTEGER               DEFAULT 1)''')
            
            cursor.execute("SELECT COUNT(*) FROM CONFIG")
            if cursor.fetchone()[0] == 0:
                cursor.execute("INSERT INTO CONFIG DEFAULT VALUES")
                conn.commit()
            
            cursor.execute("SELECT Banco, Departamento, Tienda FROM CONFIG LIMIT 1")
            datos = cursor.fetchone()
            
            if datos:
                bancos = datos[0].split(',') if datos[0] else []
                departamentos = datos[1].split(',') if datos[1] else []
                tiendas = datos[2].split(',') if datos[2] else []
                
                self.cmb_Banco.clear()
                self.cmb_categoria.clear()
                self.cmb_tienda.clear()
                
                self.cmb_Banco.addItems(bancos)
                self.cmb_categoria.addItems(departamentos)
                self.cmb_tienda.addItems(tiendas)
                
    except sqlite3.Error as e:
        QMessageBox.warning(self, "Advertencia", f"Error de base de datos: {e}")

            
def datosUnicos  (cedula,self):
    """
    Determina si la cedula existe 
    :param cedula: La cedula a Buscar
    """
    
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor= conn.cursor()
            
            cursor.execute("select 1 from empleados where cedula=(?)",
                           (cedula,))
            
            
            return cursor.fetchone () is not None  
        
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
    
    
def datos_Empleados (Informacion,self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute("""INSERT INTO empleados 
                           (Cedula,Nombre,Apellido ,Monto,Banco,Departamento,fecha_contratacion,TIENDA,Diasfaltantes,Horasfaltantes,telefono) VALUES (?, ?,?,?,?,?,?,?,?,?,?)""", 
            (Informacion))
            conn.commit()
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")

def eliminacion (cedula,self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE from EMPLEADOS WHERE CEDULA IN (?) ",
                   (cedula,))
            conn.commit()
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
    
def actualizar_Datos(tabla,self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT CEDULA,NOMBRE,APELLIDO,MONTO,BANCO,DEPARTAMENTO,fecha_contratacion,TIENDA,telefono,Diasfaltantes,Horasfaltantes FROM empleados")
            datos = cursor.fetchall()
            
            tabla.setRowCount(len(datos))
            
            for fila_idx, fila in enumerate(datos):
                for columna_idx, dato in enumerate(fila):
                    item = QTableWidgetItem(str(dato))
                    
                    tabla.setItem(fila_idx, columna_idx, item) 
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
        



def actualizar_DatosNominal(tablahistorico,self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            
            cursor.execute(
               """SELECT 
                Cedula ,
                Nombre ,
                Apellido ,
                MontoDl ,
                MontoBs ,
                Banco ,
                Departamento ,
                fecha_Nomina ,
                TIENDA TEXT,
                TasaDeCambio,
                ID ,
                Diasfaltantes ,
                Horasfaltantes ,
                TasaDeCambio FROM NOMINA""")
            
            datos = cursor.fetchall()
            tablahistorico.setRowCount(len(datos))
            
            for fila_idx, fila in enumerate(datos):
                for columna_idx, dato in enumerate(fila):
                    item = QTableWidgetItem(str(dato))
                    
                    tablahistorico.setItem(fila_idx, columna_idx, item) 
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")

def updateDatos1 (informacion,self): 
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            
            cursor.execute("""UPDATE EMPLEADOS SET NOMBRE=(?)
                           ,APELLIDO=(?)
                           ,BANCO=(?)
                           ,MONTO=(?)
                           ,Departamento=(?)
                           ,fecha_contratacion=(?)
                           ,tienda=(?)
                           ,Diasfaltantes=(?)
                           ,Horasfaltantes=(?) 
                           ,Telefono=(?) 
                           WHERE CEDULA=(?)""",
                           (informacion))
            conn.commit()
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")

def dolares ():
        response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
        data = response.json()
        ves_rate = data["rates"]["VES"] 
        return ves_rate 
    
def insertar_nomina(tasa_cambio,self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            
            
            QApplication.processEvents()
            Config(self)
            cursor = conn.cursor()
            cursor.execute("SELECT MAX(id) FROM Config")
            valor= cursor.fetchone()[0] or 0
            cursor.execute("""
                INSERT INTO NOMINA (
                    Cedula, 
                    Nombre, 
                    Apellido, 
                    MontoDl,
                    MontoBs, 
                    Banco, 
                    Departamento,
                    id,
                    tienda,
                    Telefono,
                    TasaDeCambio,
                    Diasfaltantes,
                    Horasfaltantes
                ) 
                SELECT 
                    e.CEDULA,
                    e.NOMBRE,
                    e.APELLIDO,
                    ROUND(e.Monto-((iif(Diasfaltantes>0,(e.Monto/15)*Diasfaltantes,0))+(iif(Horasfaltantes>0,(e.Monto/120)*Horasfaltantes,0)))),
                    ROUND((e.Monto-((iif(Diasfaltantes>0,(e.Monto/15)*Diasfaltantes,0))+(iif(Horasfaltantes>0,(e.Monto/120)*Horasfaltantes,0)))) * ?, 2),
                    e.BANCO,
                    e.Departamento,
                    ?,
                    tienda,
                    Telefono,
                    ?,
                    Diasfaltantes,
                    Horasfaltantes
                FROM EMPLEADOS e
            """, (float(tasa_cambio),valor,float(tasa_cambio)))
            conn.commit()  
            cursor.execute("update config set id=id+1")
            conn.commit()
            
            return True
            
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
        self.btn_Gn_nomina.setEnabled(True)
        self.btn_Gn_nomina.setText("Generar Nómina")
        return False
                
def eliminacion1 (self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE from nomina  ")
            conn.commit()
            actualizar_DatosNominal(self.tablahistorico,self)
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}")
          
def Faltas (self):
    try:
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            cursor.execute("update empleados set Diasfaltantes=0 , Horasfaltantes=0 ")
            conn.commit()
            actualizar_DatosNominal(self.tablahistorico,self)
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}") 
        
def CmbDatos (self,dato,campo):
    try:
        
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            if not dato :
                QMessageBox.information(self, "Error","Datos vacios")
                return
            else:
                match campo:
                    case "banco":
                        cursor.execute("""UPDATE CONFIG SET Banco = Banco +','+?""", (dato,))
                        conn.commit()
                        self.txt_bancos.clear()
                        QMessageBox.information(self, "Éxito", "Datos de Banco actualizados")

                    case "departamento":
                        cursor.execute("""UPDATE CONFIG SET Departamento = Departamento +','+?""", (dato,))
                        conn.commit()
                        self.txt_Departamentos.clear()
                        QMessageBox.information(self, "Éxito", "Datos de departamento actualizados")

                    case "tienda":
                        cursor.execute("""UPDATE CONFIG SET Tienda = Tienda +','+?""", (dato,))
                        conn.commit()
                        self.txt_Tiendas.clear()
                        QMessageBox.information(self, "Éxito", "Datos de tienda actualizados")

                    case "telegram":
                        cursor.execute("UPDATE CONFIG SET IDTelegram = ?", (dato,))
                        conn.commit()
                        self.txt_IDTelegram.clear()
                        QMessageBox.information(self, "Éxito", "Datos de telegram actualizados")

        Config(self)     
                    
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}") 


def Sustituir (self,dato,campo):
    try:
        
        with sqlite3.connect('Nomina.db') as conn:
            cursor = conn.cursor()
            if not dato :
                QMessageBox.information(self, "Error","Datos vacios")
                return
            else:
                match campo:
                    case "banco":
                        cursor.execute("""UPDATE CONFIG SET Banco = ?""", (dato,))
                        conn.commit()
                        self.txt_bancos.clear()
                        QMessageBox.information(self, "Éxito", "Datos de Banco actualizados")

                    case "departamento":
                        cursor.execute("""UPDATE CONFIG SET Departamento = ?""", (dato,))
                        conn.commit()
                        self.txt_Departamentos.clear()
                        QMessageBox.information(self, "Éxito", "Datos de departamento actualizados")

                    case "tienda":
                        cursor.execute("""UPDATE CONFIG SET Tienda = ? """, (dato,))
                        conn.commit()
                        self.txt_Tiendas.clear()
                        QMessageBox.information(self, "Éxito", "Datos de tienda actualizados")

                    case "telegram":
                        cursor.execute("UPDATE CONFIG SET IDTelegram = ?", (dato,))
                        conn.commit()
                        self.txt_IDTelegram.clear()
                        QMessageBox.information(self, "Éxito", "Datos de telegram actualizados")

        Config(self)     
                    
    except sqlite3.Error as e:
        QMessageBox.warning(self,"Advertencia",f"Error de base de datos: {e}") 
