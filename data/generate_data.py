import pandas as pd
import numpy as np

def generate_corporate_data():
    """Genera un dataset realista de ventas corporativas con múltiples sucursales."""
    np.random.seed(42)
    
    branches = ["Buenos Aires", "Cordoba", "Rosario", "Mendoza", "Tucuman"]
    categories = ["Software", "Hardware", "Consulting", "Support", "Training"]
    salespeople = [
        "Ana Garcia", "Carlos Lopez", "Maria Rodriguez",
        "Juan Martinez", "Laura Fernandez", "Pedro Sanchez",
        "Sofia Diaz", "Diego Torres", "Valentina Ruiz", "Lucas Moreno"
    ]
    
    records = []
    dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
    
    for date in dates:
        num_transactions = np.random.randint(5, 15)
        for _ in range(num_transactions):
            branch = np.random.choice(branches)
            category = np.random.choice(categories)
            salesperson = np.random.choice(salespeople)
            
            # Precios base por categoría
            base_prices = {
                "Software": 1500, "Hardware": 800, 
                "Consulting": 2000, "Support": 500, "Training": 1200
            }
            base = base_prices[category]
            amount = round(base * np.random.uniform(0.5, 2.5), 2)
            quantity = np.random.randint(1, 10)
            
            records.append({
                "Date": date,
                "Branch": branch,
                "Category": category,
                "Salesperson": salesperson,
                "Quantity": quantity,
                "Unit_Price": amount,
                "Total": round(amount * quantity, 2)
            })
    
    df = pd.DataFrame(records)
    df.to_csv("data/corporate_sales.csv", index=False)
    df.to_excel("data/corporate_sales.xlsx", index=False)
    print(f"Dataset corporativo generado: {len(df)} registros.")
    return df

if __name__ == "__main__":
    generate_corporate_data()
