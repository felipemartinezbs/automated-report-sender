"""
=================================================================
  AUTOMATED REPORT SENDER
  Generador automatico de reportes ejecutivos en PDF con envio
  por correo electronico.
  
  Autor: Felipe Martinez
=================================================================
"""
from src.data_processor import DataProcessor
from src.chart_generator import ChartGenerator
from src.report_builder import ReportBuilder
from src.email_sender import EmailSender

def main():
    print("\n" + "=" * 60)
    print("  AUTOMATED REPORT SENDER - Pipeline Iniciado")
    print("=" * 60 + "\n")
    
    # --- Paso 1: Procesar los datos ---
    print("[1/4] Procesando datos de ventas...")
    processor = DataProcessor("data/corporate_sales.csv")
    summary = processor.get_summary()
    
    print(f"  -> Ingresos Totales: ${summary['total_revenue']:,.2f}")
    print(f"  -> Transacciones:    {summary['total_transactions']:,}")
    print(f"  -> Mejor Sucursal:   {summary['top_branch']}")
    
    # --- Paso 2: Generar graficos ---
    print("\n[2/4] Generando graficos...")
    charts = ChartGenerator(output_dir="reports")
    
    branch_data = processor.get_revenue_by_branch()
    category_data = processor.get_revenue_by_category()
    monthly_data = processor.get_monthly_trend()
    
    chart_paths = {
        "Ingresos por Sucursal": charts.create_revenue_by_branch(branch_data),
        "Distribucion por Categoria": charts.create_revenue_by_category(category_data),
        "Tendencia Mensual": charts.create_monthly_trend(monthly_data),
    }
    
    # --- Paso 3: Construir el PDF ---
    print("\n[3/4] Construyendo reporte PDF...")
    top_sales = processor.get_top_salespeople(top_n=5)
    
    report = ReportBuilder()
    pdf_path = report.build_report(
        summary=summary,
        chart_paths=chart_paths,
        top_salespeople=top_sales,
        output_path="reports/reporte_ejecutivo.pdf"
    )
    
    # --- Paso 4: Enviar por email ---
    print("\n[4/4] Enviando reporte por correo electronico...")
    sender = EmailSender()
    sender.send_report(
        recipient="gerencia@empresa.com",
        pdf_path=pdf_path
    )
    
    print("\n" + "=" * 60)
    print("  Pipeline completado exitosamente!")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
