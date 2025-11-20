import pandas as pd
import json
from models.linear_regression import LinearRegression
from utils.data_loader import load_data
from utils.file_handler import save_theta_values

def train_model():
    mileage, price = load_data('data/dataset.csv')
    
    model = LinearRegression(learning_rate=0.01, iterations=1000)
    
    model.fit(mileage, price)
    
    save_theta_values(model.theta0, model.theta1, 'models/theta_values.json')

if __name__ == "__main__":
    train_model()