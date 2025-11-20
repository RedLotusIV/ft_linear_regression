class LinearRegression:
    def __init__(self, learning_rate=0.01, iterations=1000):
        self.learning_rate = learning_rate
        self.iterations = iterations
        self.theta0 = 0
        self.theta1 = 0

    def estimate_price(self, mileage):
        return self.theta0 + (self.theta1 * mileage)

    def train(self, mileage, price):
        m = len(price)
        for _ in range(self.iterations):
            tmp_theta0 = self.learning_rate * (1/m) * sum(self.estimate_price(mileage[i]) - price[i] for i in range(m))
            tmp_theta1 = self.learning_rate * (1/m) * sum((self.estimate_price(mileage[i]) - price[i]) * mileage[i] for i in range(m))
            self.theta0 -= tmp_theta0
            self.theta1 -= tmp_theta1

    def get_parameters(self):
        return self.theta0, self.theta1

    def set_parameters(self, theta0, theta1):
        self.theta0 = theta0
        self.theta1 = theta1