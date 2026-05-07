import pandas as pd

class DataProcessor:
    """Procesa y analiza los datos de ventas corporativas para generar KPIs."""
    
    def __init__(self, filepath: str):
        self.df = pd.read_csv(filepath)
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df['Month'] = self.df['Date'].dt.month
        self.df['Month_Name'] = self.df['Date'].dt.strftime('%B')
    
    def get_summary(self) -> dict:
        """Calcula los KPIs principales del período."""
        total_revenue = self.df['Total'].sum()
        total_transactions = len(self.df)
        avg_ticket = self.df['Total'].mean()
        top_branch = self.df.groupby('Branch')['Total'].sum().idxmax()
        top_category = self.df.groupby('Category')['Total'].sum().idxmax()
        top_salesperson = self.df.groupby('Salesperson')['Total'].sum().idxmax()
        
        return {
            "total_revenue": total_revenue,
            "total_transactions": total_transactions,
            "avg_ticket": avg_ticket,
            "top_branch": top_branch,
            "top_category": top_category,
            "top_salesperson": top_salesperson
        }
    
    def get_revenue_by_branch(self) -> pd.DataFrame:
        """Ingresos agrupados por sucursal."""
        return self.df.groupby('Branch')['Total'].sum().sort_values(ascending=False).reset_index()
    
    def get_revenue_by_category(self) -> pd.DataFrame:
        """Ingresos agrupados por categoría de producto."""
        return self.df.groupby('Category')['Total'].sum().sort_values(ascending=False).reset_index()
    
    def get_monthly_trend(self) -> pd.DataFrame:
        """Tendencia mensual de ingresos."""
        return self.df.groupby('Month')['Total'].sum().reset_index()
    
    def get_top_salespeople(self, top_n: int = 5) -> pd.DataFrame:
        """Ranking de los mejores vendedores."""
        return self.df.groupby('Salesperson')['Total'].sum().sort_values(ascending=False).head(top_n).reset_index()

if __name__ == "__main__":
    processor = DataProcessor("data/corporate_sales.csv")
    summary = processor.get_summary()
    print("=== KPIs del Periodo ===")
    for key, value in summary.items():
        print(f"  {key}: {value}")
