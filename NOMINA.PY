from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QPushButton, QLabel, QLineEdit, 
                            QTableWidget, QTableWidgetItem, QStatusBar, 
                            QMessageBox, QComboBox,QDateEdit,QStackedWidget,QSizePolicy,QHeaderView)

from PyQt6.QtGui import QIcon, QFont
from PyQt6.QtCore import Qt, QSize,QDate
import sys
from sqlite import (datos_Empleados,eliminacion,actualizar_Datos,creacionTabla
                    ,updateDatos1,datosUnicos,creacionTablaNomina
                    ,actualizar_DatosNominal,dolares,insertar_nomina,eliminacion1,Config,CmbDatos,Sustituir)
from Funciones import (Nomina,Seleccion,Update_datos
                       ,agregar_Trabajador,Borrar_Datos,referencia)
from excel import (xlsx_historico)
from BotTelegram import TelegramWorker

class ModernWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("NOMINA") 
        self.setGeometry(100, 100, 900, 950)
        self.setWindowIcon(QIcon("icon.png"))  
        
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QLabel {
                font-size: 14px;
                color: #333;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QLineEdit, QComboBox {
                padding: 6px;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-size: 14px;
            }
            QTableWidget {
                background-color: white;
                alternate-background-color: #f9f9f9;
                gridline-color: #eee;
                color: negro;
            }
            QHeaderView::section {
                background-color: #4CAF50;
                color: white;
                padding: 6px;
            }
            QDateEdit {
        min-width: 10px;
        min-height: 01px;
        max-width: 163px;
        max-height: 25px;
        padding: 1px;
        font-size: 14px;
            }   
            QMessageBox {
                background-color: #f5f5f5;
                color: white;
                padding: 6px;
            }
        """)
        
        # Widget central
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Crear páginas
        self.PrincipalPg = self.Principal()
        self.HistoricoNominalPg =self.HistoricoNominal()
        self.ConfigPage =self.Configpg()
        
        # Añadir páginas al stacked widget
        self.stacked_widget.addWidget(self.PrincipalPg)
        self.stacked_widget.addWidget(self.HistoricoNominalPg)
        self.stacked_widget.addWidget(self.ConfigPage)
    def Principal(self):
        
        pagina=QWidget()
        layout = QVBoxLayout()
        # 1. Barra de herramientas superior
        toolbar = QWidget()
        toolbar_layout = QHBoxLayout()
        toolbar.setLayout(toolbar_layout)
        
        
        self.btn_Dolares = QPushButton("Ref Dolares")
        self.btn_Dolares.setIconSize(QSize(16, 16))
        
        self.btn_actualizar = QPushButton("Actualizar Datos")
        self.btn_actualizar.setIconSize(QSize(16, 16))
        
        self.label_Monto= QLineEdit()
        self.label_Monto.setPlaceholderText("Referencia")
        
        toolbar_layout.addWidget(self.btn_Dolares)
        toolbar_layout.addWidget(self.btn_actualizar)
        toolbar_layout.addStretch()
        toolbar_layout.addStretch()
        toolbar_layout.addWidget(self.label_Monto)
        
        # 2. Formulario de entrada
        form_widget = QWidget()
        form_layout = QVBoxLayout()
        form_widget.setLayout(form_layout)
        
        # Campos del formulario
        formulario = QHBoxLayout()
        
        self.lbl_titulo = QLabel("Registro de Productos")
        self.lbl_titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        formulario.addWidget(self.lbl_titulo)

        # Fila 1
        row1 = QHBoxLayout()
        self.lbl_nombre = QLabel("Nombre y apellido:              ")
        self.txt_nombre = QLineEdit()
        self.txt_nombre.setPlaceholderText("Ingrese nombre")
        row1.addWidget(self.lbl_nombre)
        row1.addWidget(self.txt_nombre)

        self.txt_nombre1 = QLineEdit()
        self.txt_nombre1.setPlaceholderText("Ingrese apellido")
        row1.addWidget(self.txt_nombre1)        
        # Fila CEDULA
        row4 = QHBoxLayout()
        self.cmb_Banco = QComboBox()
        self.lbl_CEDULA = QLabel("Datos:")
        self.txt_CEDULA = QLineEdit()
        self.txt_CEDULA.setPlaceholderText("Ingrese cedula")
        
        self.txt_Tlf = QLineEdit()
        self.txt_Tlf.setPlaceholderText("Ingrese telefono")
        
        self.txt_Monto = QLineEdit()
        self.txt_Monto.setPlaceholderText ("Ingrese monto")
        
        row4.addWidget(self.lbl_CEDULA)
        row4.addWidget(self.cmb_Banco)
        row4.addWidget(self.txt_CEDULA)
        row4.addWidget(self.txt_Tlf)
        row4.addWidget(self.txt_Monto)
        
        # Fila 2
        row2 = QHBoxLayout()
        self.lbl_categoria = QLabel("Fecha de ingreso:")
        self.cmb_categoria = QComboBox()
        
        self.cmb_tienda = QComboBox()
        
        self.txt_DiasFaltante = QLineEdit()
        self.txt_DiasFaltante.setFixedSize(150, 35)
        self.txt_DiasFaltante.setPlaceholderText("Dias Faltantes")
        
        self.txt_HorasFaltante = QLineEdit()
        self.txt_HorasFaltante.setFixedSize(150, 35)
        self.txt_HorasFaltante.setPlaceholderText("Horas Faltantes")
        
        self.date_Edit= QDateEdit () 
        self.date_Edit.setCalendarPopup(True)
        self.date_Edit.setDate(QDate.currentDate())
        
        row2.addWidget(self.txt_HorasFaltante)
        row2.addWidget(self.txt_DiasFaltante)
        row2.addWidget(self.date_Edit)
        row2.addWidget(self.cmb_tienda)
        row2.addWidget(self.cmb_categoria)
        
        # Fila 3
        row3 = QHBoxLayout()
        self.btn_agregar = QPushButton("Agregar personal")
        self.btn_BorrarDatos = QPushButton("Borrar Registros")
        self.btn_Historico = QPushButton("Historial De Nomina")
        self.btn_Historico.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        self.btn_Gn_nomina = QPushButton("Generador De Nomina")
        row3.addWidget(self.btn_agregar)
        row3.addWidget(self.btn_BorrarDatos)
        row3.addWidget(self.btn_Gn_nomina)
        row3.addWidget(self.btn_Historico)
        
        # Fila 4
        row5= QHBoxLayout()
        self.Btn_configuracion = QPushButton("Configuracion")
        self.Btn_configuracion.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))
        row5.addWidget(self.Btn_configuracion)
        
        #layout
        form_layout.addLayout(formulario)
        form_layout.addLayout(row1)
        form_layout.addLayout(row4)
        form_layout.addLayout(row2)
        form_layout.addLayout(row3)
        form_layout.addLayout(row5)
        
       
        self.tabla = QTableWidget()

        def creacionTablad (tabla):
            
            tabla.setColumnCount(11)
            tabla.setHorizontalHeaderLabels(["CEDULA", "NOMBRE","APELLIDO", "MONTO","BANCO","CARGO","INGRESO","TIENDA","TELEFONO","DIAS FALTANTE","HORAS FALTANTE"])
            tabla.setAlternatingRowColors(True)
            tabla.verticalHeader().setVisible(True)
            tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            
        creacionTabla(self)
        creacionTablad(self.tabla)
        actualizar_Datos(self.tabla,self)
        
        
        layout.addWidget(toolbar)
        layout.addWidget(form_widget)
        layout.addWidget(self.tabla)
        
        Config(self)
        self.btn_agregar.clicked.connect(lambda: agregar_Trabajador(self))
        self.btn_BorrarDatos.clicked.connect(lambda:Borrar_Datos(self))
        self.btn_actualizar.clicked.connect(lambda:Update_datos(self))
        self.btn_Dolares.clicked.connect(lambda:referencia(self))
        self.btn_Gn_nomina.clicked.connect(lambda:Nomina(self))
        self.tabla.itemSelectionChanged.connect(lambda:Seleccion(self))
        
        pagina.setLayout(layout)
        return pagina

    def HistoricoNominal(self):
        
        pagina = QWidget()
        layout_principal = QVBoxLayout(pagina)  
    
      
        titulo_container = QHBoxLayout()
        titulo_container.addStretch()  
    
        self.lbl_titulo = QLabel("Histórico Nominal")
        self.lbl_titulo.setFont(QFont("Arial", 48, QFont.Weight.Bold)) 
        titulo_container.addWidget(self.lbl_titulo)
    
        titulo_container.addStretch()  
   
        Botones=QHBoxLayout()
        self.btn_exportar = QPushButton("Exportar Datos")
        self.btn_exportar.clicked.connect(lambda: xlsx_historico(self) )
        self.btn_tlf = QPushButton("Borrar Historico")
        self.btn_tlf.clicked.connect(lambda: eliminacion1(self) )
        self.back_pg = QPushButton("Pagina Nominal")
        self.back_pg.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        Botones.addWidget(self.back_pg)
        Botones.addWidget(self.btn_exportar)
        Botones.addWidget(self.btn_tlf)
        
        
     
        layout_principal.setSpacing(20) 
        layout_principal.setContentsMargins(20, 20, 20, 20)  
    
        #Tabla de datos

        self.tablahistorico = QTableWidget()
        def Creacion_tablahistorico (tablahistorico):
            tablahistorico.setColumnCount(13)
            tablahistorico.setHorizontalHeaderLabels(["Cedula", "Nombre","Apellido","MontoDl","MontoBs", "Banco","Cargo","Fecha Nomina","Tienda","Tasa Del Dia","ID","Diasfaltantes","Horas faltantes","TasaDeCambio"])
            tablahistorico.setAlternatingRowColors(True)
            tablahistorico.verticalHeader().setVisible(True)
            tablahistorico.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
            tablahistorico.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        creacionTablaNomina(self)
        Creacion_tablahistorico(self.tablahistorico)
        actualizar_DatosNominal(self.tablahistorico,self)
        
      
        layout_principal.addLayout(titulo_container)
        layout_principal.addLayout(Botones) 
        layout_principal.addWidget(self.tablahistorico)
      
        
    
        return pagina

    def Configpg(self):
        pagina = QWidget()


        main_layout = QVBoxLayout(pagina)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)  

        titulo_layout = QHBoxLayout()
        titulo_layout.addStretch()

        lbl_titulo = QLabel("Configuraciones")
        lbl_titulo.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        titulo_layout.addWidget(lbl_titulo)

        titulo_layout.addStretch()
        main_layout.addLayout(titulo_layout)

        form_container = QWidget()
        form_layout = QVBoxLayout(form_container)
        form_layout.setSpacing(10)

        form_container.setSizePolicy(
            QSizePolicy.Policy.Expanding, 
            QSizePolicy.Policy.Fixed
        )

        def crear_fila_con_etiqueta(texto, line_edit, button,dele):
            fila = QHBoxLayout()
            etiqueta = QLabel(texto)
            etiqueta.setFixedWidth(150)  
            fila.addWidget(etiqueta)
            fila.addWidget(line_edit)
            fila.addWidget(button)
            fila.addWidget(dele)
            return fila

        self.txt_IDTelegram = QLineEdit()
        self.txt_IDTelegram.setPlaceholderText("Ej: +584241234567")
        self.txt_IDTelegram.setFixedSize(650, 35)
        self.btn_IDTelegram = QPushButton("Agregar")
        self.btn_IDTelegram.setFixedSize(200, 35)
        
        self.btn_IDTelegram.clicked.connect(lambda:CmbDatos(self,self.txt_IDTelegram.text(),"telegram"))
        self.btn_IDTelegramdel = QPushButton("Agregar")
        self.btn_IDTelegramdel.setFixedSize(0, 0)
        self.btn_IDTelegramdel.clicked.connect(lambda:Sustituir(self,self.txt_IDTelegram.text(),"telegram"))
        
        self.txt_Departamentos = QLineEdit()
        self.txt_Departamentos.setPlaceholderText("Ej: vendedora,cajera,encargada,depositario,etc")
        self.btn_Departamentos = QPushButton("Agregar")
        self.btn_Departamentos.setFixedSize(100, 35)
        self.btn_Departamentos.clicked.connect(lambda:CmbDatos(self,self.txt_Departamentos.text(),"departamento"))
        self.btn_Departamendel = QPushButton("Sustituir")
        self.btn_Departamendel.setFixedSize(100, 35)
        self.btn_Departamendel.clicked.connect(lambda:Sustituir(self,self.txt_Departamentos.text(),"departamento"))
        
        self.txt_bancos = QLineEdit()
        self.txt_bancos.setPlaceholderText("Ej: venezuela 0102,mercantil 1031,etc")
        self.btn_bancos = QPushButton("Agregar")
        self.btn_bancos.setFixedSize(100, 35)
        self.btn_bancos.clicked.connect(lambda:CmbDatos(self,self.txt_bancos.text(),"banco"))
        self.btn_bancosdel = QPushButton("Sustituir")
        self.btn_bancosdel.setFixedSize(100, 35)
        self.btn_bancosdel.clicked.connect(lambda:Sustituir(self,self.txt_bancos.text(),"banco"))
        
        self.txt_Tiendas = QLineEdit()
        self.txt_Tiendas.setPlaceholderText("Ej: DTB,SAAS,ect")
        self.btn_Tiendas = QPushButton("Agregar")
        self.btn_Tiendas.setFixedSize(100, 35)
        self.btn_Tiendas.clicked.connect(lambda:CmbDatos(self,self.txt_Tiendas.text(),"tienda"))
        self.btn_Tiendasdel = QPushButton("Sustituir")
        self.btn_Tiendasdel.setFixedSize(100, 35)
        self.btn_Tiendasdel.clicked.connect(lambda:Sustituir(self,self.txt_Tiendas.text(),"tienda"))
        
        form_layout.addLayout(crear_fila_con_etiqueta("Teléfono Telegram:", self.txt_IDTelegram, self.btn_IDTelegram,self.btn_IDTelegramdel))
        form_layout.addLayout(crear_fila_con_etiqueta("Departamentos:", self.txt_Departamentos, self.btn_Departamentos,self.btn_Departamendel))
        form_layout.addLayout(crear_fila_con_etiqueta("Bancos:", self.txt_bancos, self.btn_bancos,self.btn_bancosdel))
        form_layout.addLayout(crear_fila_con_etiqueta("Tiendas:", self.txt_Tiendas, self.btn_Tiendas,self.btn_Tiendasdel))

        main_layout.addWidget(form_container)

        btn_container = QWidget()
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.addStretch()

        self.BackBtn = QPushButton("Regresar a Nómina")
        self.BackBtn.setFixedSize(200, 40)
        self.BackBtn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        btn_layout.addWidget(self.BackBtn)

        btn_layout.addStretch()
        main_layout.addWidget(btn_container)

        main_layout.addStretch()

        return pagina

if __name__ == "__main__":
    app = QApplication(sys.argv)
    

    app.setStyle("Fusion")
    
    window = ModernWindow()
    window.show()
    sys.exit(app.exec())