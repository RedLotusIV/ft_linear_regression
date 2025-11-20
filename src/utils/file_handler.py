def read_theta_values(file_path):
    import json
    with open(file_path, 'r') as file:
        return json.load(file)

def write_theta_values(file_path, theta0, theta1):
    import json
    with open(file_path, 'w') as file:
        json.dump({'theta0': theta0, 'theta1': theta1}, file)