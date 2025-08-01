from PyQt6.QtWidgets import (  QMessageBox)
import sqlite3
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment, Border, Side

def xlsx_historico (self) :
    try:
        with sqlite3.connect('mi_base_de_datos.db') as conn:
            cursor=conn.cursor()

            cursor.execute("select Cedula,Nombre,Apellido,Montodl,Montobs,Banco,Departamento,fecha_Nomina,id from nomina")
            datos= cursor.fetchall()
            columnas=[desc[0] for desc in cursor.description]
        wb=Workbook()
        ws=wb.active
        ws.title="Nomina"

        alineacion_centro = Alignment(horizontal="center")

        borde = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
        )

        for col_num , col_nombre in enumerate(columnas, 1):
            celda=ws.cell(row=1,column=col_num,value=col_nombre)
            celda.font= Font(bold=True)
            celda.alignment=alineacion_centro
            celda.border = borde
        for fila in datos:
            ws.append (fila)

        for fila in ws.iter_rows(min_row=2,max_row=ws.max_row, min_col=1,max_col=len(columnas)):
            for celda in fila:
                celda.alignment=alineacion_centro
                celda.border=borde

        for col in ws.columns:
            max_length = max(len(str(cell.value)) for cell in col) if col else 0
            ws.column_dimensions[col[0].column_letter].width=max_length +5        


        wb.save ("HistoricoNominal.xlsx")
        QMessageBox.warning(self,"Exito","HistoricoNominal Generado con exito")

    except Exception  as e:
        QMessageBox.warning(self,"Advertencia",f"Error de : {e}")

def xlsx_nomina (self,Referencia) :
    try:
        with sqlite3.connect('mi_base_de_datos.db') as conn:
            cursor=conn.cursor()

            cursor.execute("select Cedula,Nombre,Apellido,Monto,round(Monto * ?,2) as Bolivares,Banco,Departamento,fecha_contratacion from empleados",(Referencia,))
            datos= cursor.fetchall()
            columnas=[desc[0] for desc in cursor.description]
        wb=Workbook()
        ws=wb.active
        ws.title="Nomina"

        alineacion_centro = Alignment(horizontal="center")

        borde = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
        )

        for col_num , col_nombre in enumerate(columnas, 1):
            celda=ws.cell(row=1,column=col_num,value=col_nombre)
            celda.font= Font(bold=True)
            celda.alignment=alineacion_centro
            celda.border = borde
        for fila in datos:
            ws.append (fila)

        for fila in ws.iter_rows(min_row=2,max_row=ws.max_row, min_col=1,max_col=len(columnas)):
            for celda in fila:
                celda.alignment=alineacion_centro
                celda.border=borde

        for col in ws.columns:
            max_length = max(len(str(cell.value)) for cell in col) if col else 0
            ws.column_dimensions[col[0].column_letter].width=max_length +5        


        wb.save ("xlsx_nomina.xlsx")
        QMessageBox.warning(self,"Exito","Nomina Generado con exito")

    except Exception  as e:
        QMessageBox.warning(self,"Advertencia",f"Error de : {e}")