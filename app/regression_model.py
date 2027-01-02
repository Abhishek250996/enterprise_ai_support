import pandas as pd
from pathlib import Path
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,r2_score
import joblib

# Step 1: Load dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data"/ "tickets" / "support_tickets.csv"

print(file_path)

df = pd.read_csv(file_path)
print(df)

# Step 2: Separate features and target
X  = df[['category','priority']]
y = df["resolution_hours"]
 

# Step 3: Split dataset

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# Step 4: Create encoder
encoder = OneHotEncoder(handle_unknown="ignore",sparse_output=False)

# Step 5: Fit on training data and transform
X_train_encoded = encoder.fit_transform(X_train)

# Step 6: Transform test data
X_test_encoded = encoder.transform(X_test)

# Step 7: Get encoded column names

encoded_columns = encoder.get_feature_names_out(X_train.columns)


# Step 8: Convert arrays into DataFrames

encoded_train_df = pd.DataFrame(X_train_encoded,columns=encoded_columns,index=X_train.index)
encoded_test_df = pd.DataFrame(
    X_test_encoded,
    columns=encoded_columns,
    index=X_test.index
)


# Step 9: Display results
print("\n===== TRAINING FEATURES =====")
print(encoded_train_df.head())

print("\n===== TESTING FEATURES =====")
print(encoded_test_df.head())

print("\n===== DATA SHAPES =====")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("X_train_encoded:", X_train_encoded.shape)
print("X_test_encoded:", X_test_encoded.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

# Step 10: Create Linear Regression model
model = LinearRegression()


# Step 11: Train the model
model.fit(X_train_encoded, y_train)

print("\nModel training completed!")


# Step 12: Make predictions
y_pred = model.predict(X_test_encoded)

print("\n===== ACTUAL VS PREDICTED =====")

results = pd.DataFrame({
    "Actual Hours": y_test.values,
    "Predicted Hours": y_pred
})

print(results)

# Step 13: Evaluate model
mae = mean_absolute_error(y_test,y_pred)
r2 = r2_score(y_test,y_pred)

print("\n===== MODEL EVALUATION =====")
print("MAE:", mae)
print("R2 Score:", r2)

# Save regression model and encoder
BASE_DIR = Path(__file__).resolve().parent.parent

model_dir = BASE_DIR / "models"
model_dir.mkdir(exist_ok=True)

joblib.dump(model,model_dir / "regression_model.pkl")
joblib.dump(encoder,model_dir / "regression_encoder.pkl")
print("Regression model saved successfully!")