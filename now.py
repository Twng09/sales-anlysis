from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

col_names = [
    "order_id",
    "date",
    "product",
    "category",
    "quantity",
    "unit_price",
    "discount",
    "total",
    "city",
    "customer",
    "channel",
]

df = pd.read_csv("sales.csv", header=None, names=col_names)
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["revenue"] = df["quantity"] * df["unit_price"]

print("Shape:", df.shape)
print(df.head())
print(df.dtypes)
print("Missing:\n", df.isna().sum())

out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)

summary = df.groupby("category", dropna=False)["revenue"].sum().reset_index()
summary.to_csv(out_dir / "revenue_by_category.csv", index=False)

plt.figure(figsize=(8, 4))
sns.barplot(data=summary, x="category", y="revenue")
plt.title("Revenue by Category")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(out_dir / "revenue_by_category.png", dpi=150)
print("Đã xuất file vào thư mục outputs/ thành công!")
