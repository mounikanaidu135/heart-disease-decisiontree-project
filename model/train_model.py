import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load dataset
data = pd.read_csv(r"C:\Users\HP\Documents\Projects\Heart_Disease_Prediction(Decision_tree)\dataset\heart.csv")

# Select simple features
X = data[['Age','Cholesterol','MaxHR']]
y = data['HeartDisease']

# Split dataset
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

# Train model
model = DecisionTreeClassifier()
model.fit(X_train,y_train)

# Save model
pickle.dump(model,open("model.pkl","wb"))

print("Decision Tree model trained and saved")