
import pandas as pd

# Customer support ticket data
data = {
    "ticket_id": [1, 2, 3, 4, 5],
    "customer_ticket": [
        "Login button not working",
        "Refund not received",
        "Product damaged",
        "Payment failed",
        "Order not delivered"
    ],
    "status": [
        "Open",
        "Open",
        "Resolved",
        "Open",
        "Resolved"
    ]
}

keywords = [
    "refund",
    "order",
    "payment",
    "login",
    "delivery",
    "damaged"
]

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

print("\n===== CUSTOMER SUPPORT DATA =====")
print(df)

print("\n===== FIRST 3 ROWS =====")
print(df.head(3))

print("\n===== DATA INFORMATION =====")
print(df.info())

print("\n===== DATA SUMMARY =====")
print(df.describe(include="all"))


print("\n======Total Counts=========")
print(len(df))

# Count ticket statuses
print("\n===== STATUS ANALYSIS =====")
print(df["status"].value_counts())


# Find open tickets
print("\n===== OPEN TICKETS =====")
open_tickets = df[
    df["status"] == "Open"
]
print(open_tickets)


# Find resolved tickets
print("\n===== RESOLVED TICKETS =====")
resolved_tickets = df[
    df["status"] == "Resolved"
]
print(df[df["status"] == "Resolved"])


# Calculate resolution percentage
total_tickets =  len(df)

if total_tickets > 0:
    resolved_tickets = len(df[df["status"] == "Resolved"])

    resolution_percentage = (resolved_tickets/total_tickets)*100

    print("\n===== RESOLUTION RATE =====")
    print(f"{resolution_percentage:.2f}%")


    for word in keywords:
        count = df['customer_ticket'].str.contains(word ,   case=False,
    na=False).sum()

        print(f"{word}: {count}")
