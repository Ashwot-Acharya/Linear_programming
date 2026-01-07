import pandas as pd

file_path = "./audi_data.csv"   

df = pd.read_csv(file_path)

def normalize(col):
    return (col - col.min()) / (col.max() - col.min())

df["Price_n"]   = df["Price"]
df["Mileage_n"] = df["Mileage"]
df["Tax_n"]     = df["Road_Tax"]
df["MPG_n"]     = df["MPG"]


alpha = 0.4   # Price
beta  = 0.3   # Mileage
gamma = 0.1   # Road tax
delta = 0.2   # MPG

df["Objective_Coeff"] = (
    -alpha * df["Price_n"]
    -beta  * df["Mileage_n"]
    -gamma * df["Tax_n"]
    +delta * df["MPG_n"]
)
df["Objective_Coeff"].to_csv(
    "objective_coefficients.csv",
    index=False,
    header=False
)
def compute_means(csv_path):
    df = pd.read_csv(csv_path)

    means = {
        "Mean_Price": df["Price"].mean(),
        "Mean_Mileage": df["Mileage"].mean(),
        "Mean_Road_Tax": df["Road_Tax"].mean(),
        "Mean_MPG": df["MPG"].mean()
    }
    return means
print(compute_means(file_path))
df["Price"].to_csv("price.csv",
    index=False,
    header=False)
df["Mileage"].to_csv("m.csv",
    index=False,
    header=False)
df["MPG"].to_csv("mpg.csv",
    index=False,
    header=False)
df["Road_Tax"].to_csv("Road_Tax.csv",
    index=False,
    header=False)



print("Objective Function:")
for i, coeff in enumerate(df["Objective_Coeff"], start=1):
    print(f"{coeff:.4f} * x{i}")

print("\nMaximize Z = " + " + ".join(
    [f"{coeff:.4f}x{i}" for i, coeff in enumerate(df["Objective_Coeff"], start=1)]
))
