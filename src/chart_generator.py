import matplotlib
matplotlib.use('Agg')  # Evitar errores de display en servidores sin GUI
import matplotlib.pyplot as plt
import seaborn as sns
import os

class ChartGenerator:
    """Genera graficos profesionales y los guarda como imagenes PNG."""
    
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        sns.set_theme(style="whitegrid")
        self.colors = ['#2E86C1', '#1ABC9C', '#F39C12', '#E74C3C', '#8E44AD']
    
    def create_revenue_by_branch(self, data, filename="chart_branches.png"):
        """Grafico de barras horizontales: Ingresos por Sucursal."""
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(data=data, x='Total', y='Branch', palette=self.colors, ax=ax)
        ax.set_title('Ingresos por Sucursal', fontsize=14, fontweight='bold')
        ax.set_xlabel('Ingresos Totales ($)')
        ax.set_ylabel('')
        
        # Formatear los numeros del eje X
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
        
        plt.tight_layout()
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        print(f"  Grafico generado: {path}")
        return path
    
    def create_revenue_by_category(self, data, filename="chart_categories.png"):
        """Grafico de torta: Distribucion por Categoria."""
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.pie(
            data['Total'], labels=data['Category'], autopct='%1.1f%%',
            colors=self.colors, startangle=90, textprops={'fontsize': 10}
        )
        ax.set_title('Distribucion de Ingresos por Categoria', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        print(f"  Grafico generado: {path}")
        return path
    
    def create_monthly_trend(self, data, filename="chart_monthly.png"):
        """Grafico de linea: Tendencia mensual de ingresos."""
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(data['Month'], data['Total'], marker='o', color='#2E86C1', linewidth=2)
        ax.fill_between(data['Month'], data['Total'], alpha=0.15, color='#2E86C1')
        ax.set_title('Tendencia Mensual de Ingresos', fontsize=14, fontweight='bold')
        ax.set_xlabel('Mes')
        ax.set_ylabel('Ingresos ($)')
        ax.set_xticks(range(1, 13))
        ax.set_xticklabels(['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
                            'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'])
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
        
        plt.tight_layout()
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        print(f"  Grafico generado: {path}")
        return path

if __name__ == "__main__":
    print("ChartGenerator listo para usar.")
