# Car Price Predictor

This project implements a simple linear regression model to predict the price of a car based on its mileage. It consists of two main components: a training program to compute the model parameters and a prediction program to estimate car prices.

## Project Structure

```
car-price-predictor
├── src
│   ├── predict.py          # Main logic for predicting car prices based on mileage
│   ├── train.py            # Responsible for training the linear regression model
│   ├── models
│   │   └── linear_regression.py  # Defines the LinearRegression class for training
│   └── utils
│       ├── data_loader.py  # Functions for loading the dataset from CSV
│       └── file_handler.py  # Functions for reading/writing theta values
├── data
│   └── dataset.csv         # Dataset used for training the model
├── models
│   └── theta_values.json   # Stores trained values of θ0 and θ1
├── requirements.txt        # Lists project dependencies
└── README.md               # Project documentation
```

## Installation

To run this project, you need to have Python installed on your machine. You can install the required dependencies using the following command:

```
pip install -r requirements.txt
```

## Usage

### Training the Model

To train the linear regression model, run the following command:

```
python src/train.py
```

This will read the dataset from `data/dataset.csv`, compute the values of θ0 and θ1, and save them to `models/theta_values.json`.

### Predicting Car Prices

After training the model, you can predict the price of a car by running:

```
python src/predict.py
```

You will be prompted to enter the mileage of the car, and the program will output the estimated price based on the trained model.

## Files Overview

- **predict.py**: Contains the logic for user input and price estimation.
- **train.py**: Handles the training process and saves model parameters.
- **linear_regression.py**: Implements the linear regression algorithm.
- **data_loader.py**: Loads data from the CSV file for training.
- **file_handler.py**: Manages reading and writing of model parameters.
- **dataset.csv**: The dataset used for training the model.
- **theta_values.json**: Stores the trained parameters for future predictions.
- **requirements.txt**: Lists the necessary libraries for the project.

## Contributing

Feel free to contribute to this project by submitting issues or pull requests. Your feedback and suggestions are welcome!