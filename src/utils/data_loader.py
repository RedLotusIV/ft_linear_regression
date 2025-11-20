def load_dataset(file_path):
    import pandas as pd
    
    data = pd.read_csv(file_path)
    
    mileage = data['mileage'].values
    price = data['price'].values
    
    return mileage, price

def save_dataset(file_path, mileage, price):
    import pandas as pd
    
    data = pd.DataFrame({'mileage': mileage, 'price': price})
    
    data.to_csv(file_path, index=False)