import pandas as pd, numpy as np

np.random.seed(42)
dateRange = pd.date_range(start="2021-01-01", end="2026-02-19")
data = pd.DataFrame({
    "orderID": np.random.choice(np.arange(101, 99999999), size=1000000, replace=False),
    "date": np.random.choice(dateRange, size=1000000),
    "product": np.random.choice(["chips", "kurkure", "piecake", "oreo", "dairymilk"], size=1000000),
    "category": np.random.choice(["packed", "unpacked"], size=1000000),
    "price": np.random.choice([20, 50, 30], size=1000000),
    "quantity": np.random.randint(20, 100, size=1000000),
    "city": np.random.choice(["east", "west", "north", "south"], size=1000000),
    "customerAge": np.random.randint(16, 62, size=1000000),
    "paymentMethod": np.random.choice(["UPI", "Cash"], size=1000000),
})
print(data.head())
data.to_excel("TenLakhRowsDataset.xlsx", index=False)