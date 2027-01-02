
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (accuracy_score,confusion_matrix,classification_report)
import joblib

# Step 1: Load dataset
BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "tickets" / "support_tickets.csv"

df = pd.read_csv(file_path)

# Step 2: Separate input and target
X = df["customer_ticket"]
y = df["category"]


X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)


# Step 3: Create TF-IDF vectorizer
tfidf = TfidfVectorizer()

# Step 4: Convert text into numerical features
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# # Step 5: Display results
# print("\n===== TF-IDF FEATURES =====")
# print(X_train_tfidf.toarray())

# print("\n===== WORD FEATURES =====")
# print(tfidf.get_feature_names_out())

# print("\n===== TF-IDF SHAPE =====")
# print(X_train_tfidf.shape)

# print("Training shape:", X_train_tfidf.shape)
# print("Testing shape:", X_test_tfidf.shape)

# print("Training labels:", y_train.shape)
# print("Testing labels:", y_test.shape)



model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf,y_train)

print("Model training completed!")


y_predict = model.predict(X_test_tfidf)

print("\n===== ACTUAL CATEGORIES =====")
print(y_test.values)

print("\n===== PREDICTED CATEGORIES =====")
print(y_predict)

accuracy_score = accuracy_score(y_test,y_predict)

print("\n===== ACCURACY =====")
print(accuracy_score)


cm = confusion_matrix(y_test,y_predict,labels=model.classes_)
print("\n===== Confusion Matrix =====")
print(cm)

cr = classification_report(y_test,y_predict,  zero_division=0)
print("\n===== Classification Report =====")
print(cr)

# Step 13: Predict a new customer ticket
new_ticket = [
    "My payment was deducted but order was not placed"
]

# Convert text into TF-IDF features
new_ticket_tfidf =  tfidf.transform(new_ticket)

prediction = model.predict(new_ticket_tfidf)

print("\n===== NEW TICKET PREDICTION =====")
print("Customer Ticket:", new_ticket[0])
print("Predicted Category:", prediction[0])


# Step 14: Save trained model and TF-IDF vectorizer
BASE_DIR = Path(__file__).resolve().parent.parent

model_dir = BASE_DIR / "models"
model_dir.mkdir(exist_ok=True)

joblib.dump(model,model_dir  / "classification_model.pkl")
joblib.dump(tfidf,model_dir  / "tfidf_vectorizer.pkl")


print("\nClassification model saved successfully!")