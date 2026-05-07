from fpdf import FPDF
from datetime import datetime
import os

class ReportBuilder(FPDF):
    """Construye un reporte PDF corporativo profesional con KPIs y graficos."""
    
    BLUE = (46, 134, 193)
    DARK = (44, 62, 80)
    LIGHT_GRAY = (245, 245, 245)
    WHITE = (255, 255, 255)
    
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
    
    def header(self):
        """Encabezado de cada pagina del PDF."""
        self.set_fill_color(*self.BLUE)
        self.rect(0, 0, 210, 25, 'F')
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(*self.WHITE)
        self.set_y(7)
        self.cell(0, 10, 'REPORTE EJECUTIVO DE VENTAS', align='C')
        self.ln(20)
    
    def footer(self):
        """Pie de pagina con numero de pagina y fecha."""
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Generado automaticamente el {datetime.now().strftime("%d/%m/%Y %H:%M")}  |  Pagina {self.page_no()}/{{nb}}', align='C')
    
    def add_kpi_section(self, summary: dict):
        """Agrega la seccion de KPIs principales al reporte."""
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(*self.DARK)
        self.cell(0, 10, 'Indicadores Clave (KPIs)', ln=True)
        self.ln(3)
        
        kpis = [
            ("Ingresos Totales", f"${summary['total_revenue']:,.2f}"),
            ("Total Transacciones", f"{summary['total_transactions']:,}"),
            ("Ticket Promedio", f"${summary['avg_ticket']:,.2f}"),
            ("Mejor Sucursal", summary['top_branch']),
            ("Mejor Categoria", summary['top_category']),
            ("Mejor Vendedor", summary['top_salesperson']),
        ]
        
        # Crear tabla de KPIs (2 columnas)
        self.set_font('Helvetica', '', 11)
        col_width = 90
        row_height = 10
        
        for i in range(0, len(kpis), 2):
            # Columna izquierda
            label, value = kpis[i]
            self.set_fill_color(*self.LIGHT_GRAY)
            self.set_text_color(*self.DARK)
            self.cell(col_width, row_height, f"  {label}: {value}", border=0, fill=True)
            
            # Columna derecha (si existe)
            if i + 1 < len(kpis):
                label2, value2 = kpis[i + 1]
                self.cell(col_width, row_height, f"  {label2}: {value2}", border=0, fill=True, ln=True)
            else:
                self.ln()
            
            self.ln(2)
        
        self.ln(5)
    
    def add_chart(self, chart_path: str, title: str):
        """Agrega un grafico al reporte con un titulo."""
        if not os.path.exists(chart_path):
            return
        
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(*self.DARK)
        self.cell(0, 10, title, ln=True)
        self.ln(2)
        
        # Verificar si hay espacio suficiente, si no, nueva pagina
        if self.get_y() > 180:
            self.add_page()
        
        self.image(chart_path, x=15, w=180)
        self.ln(10)
    
    def add_top_salespeople(self, data):
        """Agrega una tabla con el ranking de vendedores."""
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(*self.DARK)
        self.cell(0, 10, 'Top 5 Vendedores del Periodo', ln=True)
        self.ln(3)
        
        # Encabezados de tabla
        self.set_font('Helvetica', 'B', 10)
        self.set_fill_color(*self.BLUE)
        self.set_text_color(*self.WHITE)
        self.cell(15, 8, '#', border=1, fill=True, align='C')
        self.cell(80, 8, 'Vendedor', border=1, fill=True, align='C')
        self.cell(60, 8, 'Ingresos Generados', border=1, fill=True, align='C')
        self.ln()
        
        # Filas de datos
        self.set_font('Helvetica', '', 10)
        self.set_text_color(*self.DARK)
        for idx, row in data.iterrows():
            if idx % 2 == 0:
                self.set_fill_color(*self.LIGHT_GRAY)
            else:
                self.set_fill_color(*self.WHITE)
            
            self.cell(15, 8, str(idx + 1), border=1, fill=True, align='C')
            self.cell(80, 8, str(row['Salesperson']), border=1, fill=True)
            self.cell(60, 8, f"${row['Total']:,.2f}", border=1, fill=True, align='R')
            self.ln()
        
        self.ln(5)
    
    def build_report(self, summary, chart_paths, top_salespeople, output_path="reports/reporte_ejecutivo.pdf"):
        """Ensambla todas las secciones y genera el PDF final."""
        self.alias_nb_pages()
        self.add_page()
        
        # Seccion 1: KPIs
        self.add_kpi_section(summary)
        
        # Seccion 2: Graficos
        for title, path in chart_paths.items():
            self.add_chart(path, title)
        
        # Seccion 3: Ranking de vendedores
        if self.get_y() > 180:
            self.add_page()
        self.add_top_salespeople(top_salespeople)
        
        # Guardar el PDF
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        self.output(output_path)
        print(f"\nReporte PDF generado exitosamente: {output_path}")
        return output_path

if __name__ == "__main__":
    print("ReportBuilder listo para usar.")
