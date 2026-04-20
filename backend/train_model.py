import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Simple realistic dataset
data = pd.DataFrame({
    "budget": [1000,2000,500,3000,1500,2500,800,1200,2200,2700],
    "interaction": [5,10,2,15,7,12,3,6,11,14],
    "time_spent": [30,60,10,90,45,70,20,35,65,80],
    "converted": [0,1,0,1,1,1,0,0,1,1]
})

X = data[["budget","interaction","time_spent"]]
y = data["converted"]

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "model.pkl")
print("Model trained!")
