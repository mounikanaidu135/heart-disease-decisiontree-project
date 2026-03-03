# Heart Disease Prediction using Decision Tree

This project predicts whether a person has heart disease using the Decision Tree machine learning algorithm. The system includes a machine learning model, a Flask API backend, a Streamlit frontend interface, and MongoDB for storing prediction history.

## Technologies Used

- Python
- Scikit-learn
- Flask
- Streamlit
- MongoDB
- Pandas

## Machine Learning Algorithm

Decision Tree is a supervised learning algorithm used for classification and regression tasks. It splits the dataset into branches based on feature values to make predictions.

## Project Architecture

User Input (Streamlit UI) → Flask API → Decision Tree Model → MongoDB Database → Prediction Result

## Project Structure

Heart-Disease-DecisionTree-Project  
│  
├── backend/app.py  
├── frontend/app.py  
├── dataset/heart.csv  
├── model/train_model.py  
├── model/model.pkl  
├── requirements.txt  
├── README.md  
└── .gitignore  

## Dataset

Dataset: Heart Disease Dataset from Kaggle.

Features used:
- Age
- Cholesterol
- Max Heart Rate

Target:
- Heart Disease (0 = No, 1 = Yes)

## How to Run the Project

Train the model:

python model/train_model.py

Start the Flask backend:

python backend/app.py

Run the Streamlit frontend:

streamlit run frontend/app.py

## MongoDB Storage

Database Name: heartDB  
Collection Name: predictions

## Example Input

Age: 35  
Cholesterol: 180  
Max Heart Rate: 170  

Output:

No Heart Disease

