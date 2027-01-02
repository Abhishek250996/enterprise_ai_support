import pandas as pd
from pathlib  import Path

data = {
    "ticket_id": list(range(1, 21)),

    "customer_ticket": [
        "My order has not arrived",
        "Refund not received",
        "Payment failed",
        "Login is not working",
        "Product arrived damaged",
        "Where is my delivery",
        "Please process my refund",
        "Unable to login",
        "Money deducted but order failed",
        "Received broken product",
        "Order delivery is delayed",
        "Refund is still pending",
        "Payment transaction failed",
        "Cannot access my account",
        "Product quality is poor",
        "Package not delivered",
        "Refund amount not credited",
        "Login password not working",
        "Payment deducted twice",
        "Received damaged item"
    ],

    "category": [
        "Delivery", "Refund", "Payment", "Account",
        "Product", "Delivery", "Refund", "Account",
        "Payment", "Product", "Delivery", "Refund",
        "Payment", "Account", "Product", "Delivery",
        "Refund", "Account", "Payment", "Product"
    ],

    "priority": [
        "High", "Medium", "High", "Low", "High",
        "Medium", "Medium", "Low", "High", "High",
        "High", "Medium", "High", "Low", "Medium",
        "High", "Medium", "Low", "High", "High"
    ],

    "resolution_hours": [
        24, 12, 8, 4, 18,
        20, 10, 3, 6, 16,
        22, 14, 7, 5, 12,
        26, 15, 4, 9, 19
    ]
}


df  = pd.DataFrame(data)

BASE_DIR = Path(__file__).resolve().parent

output_path = BASE_DIR / "tickets" / "support_tickets.csv"
output_path.parent.mkdir(parents = True,exist_ok=True)

df.to_csv(output_path, index=False)


print("Dataset created successfully!")
print("Dataset location:", output_path)
print(df.head())