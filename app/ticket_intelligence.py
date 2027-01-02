
import joblib
from pathlib import Path

from database import create_database, insert_db


# =====================================
# STEP 1: Load saved ML models
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

classification_model = joblib.load(
    MODEL_DIR / "classification_model.pkl"
)

tfidf_vectorizer = joblib.load(
    MODEL_DIR / "tfidf_vectorizer.pkl"
)

regression_model = joblib.load(
    MODEL_DIR / "regression_model.pkl"
)

regression_encoder = joblib.load(
    MODEL_DIR / "regression_encoder.pkl"
)

print("All ML models loaded successfully!")


# =====================================
# STEP 2: Customer tickets
# =====================================

customer_tickets = [
    "My payment failed",
    "My order is delayed",
    "Refund not received"
]

priority = "High"


# =====================================
# STEP 3: Create database
# =====================================

create_database()


# =====================================
# STEP 4: Process multiple tickets
# =====================================

print("\n===== AI SUPPORT TICKET INTELLIGENCE =====")

for customer_ticket in customer_tickets:

    ticket_tfidf = tfidf_vectorizer.transform(
        [customer_ticket]
    )
    # Predict category
    predicted_category = classification_model.predict(
        ticket_tfidf
    )[0]

    # Prepare regression input
    new_ticket_data = [
        [predicted_category, priority]
    ]

    # Encode regression input
    encoded_ticket = regression_encoder.transform(
        new_ticket_data
    )

    # Predict resolution hours
    predicted_hours = regression_model.predict(
        encoded_ticket
    )[0]

    # Save ticket in database
    ticket_id = insert_db(
        customer_ticket=customer_ticket,
        status="Open",
        category=predicted_category,
        priority=priority,
        resolution_hours=round(
            float(predicted_hours), 2
        )
    )

    # Display result
    print("\n------------------------------")

    print("Ticket ID:", ticket_id)
    print("Customer Ticket:", customer_ticket)
    print("Predicted Category:", predicted_category)
    print("Priority:", priority)

    print(
        "Resolution Hours:",
        round(float(predicted_hours), 2)
    )

    print("Status: Saved Successfully")


print("\nAll customer tickets processed successfully!")
