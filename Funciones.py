from PyQt6.QtWidgets import ( QMessageBox,QApplication )
from PyQt6.QtCore import QDate
from sqlite import (datos_Empleados,eliminacion,actualizar_Datos
                    ,updateDatos1,datosUnicos,creacionTablaNomina
                    ,actualizar_DatosNominal,dolares,insertar_nomina,Faltas,Config)
from excel import (xlsx_nomina)
from BotTelegram import(TelegramWorker)



    
def Nomina(self):
    
    self.btn_Gn_nomina.setEnabled(False)
    self.btn_Gn_nomina.setText("Procesando...")
    
    # Procesos previos (BD, Excel, etc.)
    ref1 = self.label_Monto.text().strip() or str(dolares())
    Config(self)
    insertar_nomina(ref1, self)
    xlsx_nomina(self, ref1)
    actualizar_DatosNominal(self.tablahistorico,self)
    # Inicia el hilo sin conexiones a widgets
    self.worker = TelegramWorker(tasa_cambio=ref1)
    self.worker.finished.connect(lambda:_on_nomina_finished(self))
    self.worker.start()

    
def _on_nomina_finished(self):
    self.btn_Gn_nomina.setEnabled(True)
    self.btn_Gn_nomina.setText("Generar Nómina")
    Faltas(self)
    QMessageBox.information(self, "Éxito", "Nóminas enviadas por Telegram")
    
def Seleccion(self):
    existe = self.tabla.selectedItems()
    seleccion=self.tabla.currentRow()
    if not existe :
        self.txt_CEDULA.clear()
        self.txt_nombre.clear()
        self.txt_nombre1.clear()
        self.txt_Monto.clear()
        self.cmb_Banco.setCurrentIndex(0)
        self.cmb_categoria.setCurrentIndex(0)
        self.date_Edit.setDate(QDate.currentDate())
        self.cmb_tienda.setCurrentIndex(0)
        self.txt_DiasFaltante.clear()
        self.txt_HorasFaltante.clear()
        self.txt_Tlf.clear()
        return
    
    self.txt_CEDULA.setText(self.tabla.item(seleccion,0).text() )
    self.txt_nombre.setText(self.tabla.item(seleccion,1).text() )
    self.txt_nombre1.setText(self.tabla.item(seleccion,2).text() )
    self.txt_Monto.setText(self.tabla.item(seleccion,3).text() )
    self.cmb_Banco.setCurrentIndex(self.cmb_Banco.findText(self.tabla.item(seleccion,4).text()))
    self.cmb_categoria.setCurrentIndex(self.cmb_categoria.findText(self.tabla.item(seleccion,5).text()))
    self.date_Edit.setDate(QDate.fromString(self.tabla.item(seleccion,6).text(),"dd/MM/yyyy"))
    self.cmb_tienda.setCurrentIndex(self.cmb_tienda.findText(self.tabla.item(seleccion,7).text()))   
    self.txt_DiasFaltante.setText(self.tabla.item(seleccion,9).text() )
    self.txt_HorasFaltante.setText(self.tabla.item(seleccion,10).text() )
    self.txt_Tlf.setText(self.tabla.item(seleccion,8).text() )
    
def Update_datos(self):
    cedula= self.txt_CEDULA.text()
    nombre = self.txt_nombre.text()
    apellido = self.txt_nombre1.text()
    banco = self.cmb_Banco.currentText()
    monto = self.txt_Monto.text()
    categoria = self.cmb_categoria.currentText()  
    ingreso=self.date_Edit.text() 
    tienda = self.cmb_tienda.currentText()
    diasfaltantes= self.txt_DiasFaltante.text()
    horasfaltantes= self.txt_HorasFaltante.text()
    telefono= self.txt_Tlf.text()
    informacion=(nombre,apellido,banco,monto,categoria,ingreso,tienda,diasfaltantes,horasfaltantes,telefono,cedula)
    if not nombre or not cedula or banco=="Banco" :
        QMessageBox.warning(self, "Advertencia", "Debe ingresar los campos")
        return
    if  datosUnicos(cedula,self) == False :
        QMessageBox.warning(self, "Advertencia", "Cedula inexistente")
        return False
    
    updateDatos1(informacion,self)
    actualizar_Datos(self.tabla,self)
        
def agregar_Trabajador(self):
    cedula= self.txt_CEDULA.text()
    nombre = self.txt_nombre.text()
    apellido = self.txt_nombre1.text()
    banco = self.cmb_Banco.currentText()
    monto = self.txt_Monto.text()
    categoria = self.cmb_categoria.currentText()
    ingreso=self.date_Edit.text()
    tienda = self.cmb_tienda.currentText()
    diasfaltantes= self.txt_DiasFaltante.text()
    horasfaltantes= self.txt_HorasFaltante.text()
    telefono= self.txt_Tlf.text()
    Informacion=(cedula,nombre,apellido,monto,banco,categoria,ingreso,tienda,diasfaltantes,horasfaltantes,telefono)
    if not nombre or not cedula or banco=="Banco" :
        QMessageBox.warning(self, "Advertencia", "Debe ingresar los campos")
        return
    try: 
        float(monto)
    except:
        QMessageBox.warning(self, "Advertencia", "Monto en numeros")
        return
    
    if datosUnicos(cedula,self):
        QMessageBox.warning(self, "Advertencia", "Cedula duplicada")
        return
    
    datos_Empleados(Informacion,self)
    actualizar_Datos(self.tabla,self)
    
    
    self.txt_CEDULA.clear()
    self.txt_nombre.clear()
    self.txt_nombre1.clear()
    self.txt_Monto.clear()
    self.cmb_Banco.setCurrentIndex(0)
    self.cmb_categoria.setCurrentIndex(0)
    self.cmb_tienda.setCurrentIndex(0)    
def Borrar_Datos(self):
    a=self.tabla.selectedItems()
    item=a[0]
    cedula=item.text()
    eliminacion(cedula,self)
    actualizar_Datos(self.tabla,self)
        
def referencia (self):
    self.label_Monto.setText(str(dolares()))
        
    
        
   