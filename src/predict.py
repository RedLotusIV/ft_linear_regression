import json

def load_theta_values(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def estimate_price(mileage, theta):
    return theta['theta0'] + (theta['theta1'] * mileage)

def main():
    theta = load_theta_values('../models/theta_values.json')
    
    mileage = float(input("Enter the mileage of the car: "))
    estimated_price = estimate_price(mileage, theta)
    
    print(f"The estimated price for a car with {mileage} mileage is: ${estimated_price:.2f}")

if __name__ == "__main__":
    main()