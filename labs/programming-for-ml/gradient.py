import numpy as np

#We have a class for the model with its properties
class LinearRegression:

    #Parameters: problem dimension, training data, reference function
    def __init__(self, d, X, y_real):
        self.X = X
        self.y_real = y_real
        self.m = len(y_real)
        self.dim = d

    #Then we need various error functions
    #MSE for grid search
    def errorfunction(self, theta):
        X_b = np.c_[np.ones((self.m, 1)), self.X]
        y_pred = X_b.dot(theta).reshape(100, 1)
        mse = np.square(np.subtract(self.y_real,y_pred)).mean()
        return mse

    #Batch gradient for orignial gradient descent
    def gradient_batch(self, theta):
        X_b = np.c_[np.ones((self.m, 1)), self.X]
        grad = 2/self.m * X_b.T.dot(X_b.dot(theta) - self.y_real)
        return grad

    #Single sample gradient for stochastic gradient descent
    def gradient_single(self, theta, index):
        X_b = np.c_[np.ones((self.m, 1)), X]
        xi = X_b[index:index+1]
        yi = y_real[index:index+1]
        grad = 2 * xi.T.dot(xi.dot(theta) - yi)
        return grad

    #Random mini-batch for mini-batch gradient descent
    def gradient_mb(self, theta, mbsize):
        X_b = np.c_[np.ones((self.m, 1)), X]
        sample_indices = np.random.choice(self.m, mbsize)
        X_b_sample = X_b[sample_indices]
        y_b_sample = self.y_real[sample_indices]
        grad = 2/mbsize * X_b_sample.T.dot(X_b_sample.dot(theta) - y_b_sample)
        return grad

    #Can we do this smarter? Using a single gradient method?
    def gradient(self, theta, type, parameter = -1):
        if type == "single" and parameter >= 0 and parameter < self.m:
            return self.gradient_single(theta, parameter)
        elif type == "mb" and parameter >= 0 and parameter < self.m:
            return self.gradient_mb(theta, parameter)
        else:
            return self.gradient_batch(theta)

#Our first gradient descent algorithm
class GradientDescent:

    #Parameters: Learning rate, number of iterations, model
    def __init__(self, n, i, m):
        self.eta = n
        self.iterations = i
        self.model = m
        self.theta = np.random.randn(self.model.dim,1) #Random initialization

    def run(self):
        for i in range(self.iterations):
            #grad = self.model.gradient_batch(self.theta) #Alternative: calling the specific gradient function directly
            grad = self.model.gradient(self.theta, "full")
            self.theta = self.theta - self.eta * grad
        return self.theta

#The stochastic gradient descent method
#Can we make this a child class of GradientDescent?
class StochasticGradientDescent:

    #Parameters: Learning schedule hyperparameteres, number of epochs, model
    def __init__(self, t0, t1, i, m):
        self.t0 = t0
        self.t1 = t1
        self.iterations = i
        self.model = m
        self.theta = np.random.randn(self.model.dim,1)

    #How does this function look like? How does it change wrt to t?
    def learning_schedule(self, t):
        return self.t0 / (t + self.t1)

    def run(self):
        for i in range(self.iterations):
            for j in range(self.model.m):
                random_index = np.random.randint(self.model.m)
                #grad = self.model.gradient_single(self.theta, random_index) #Alternative: calling the specific gradient function directly
                grad = self.model.gradient(self.theta, "single", random_index)
                eta = self.learning_schedule(i * self.model.m + j)
                self.theta = self.theta - eta * grad
        return self.theta

#The minibatch gradient descent method
class MBGradient(StochasticGradientDescent):

    #Learning schedule hyperparameters, number of epochs, minibatch size, model
    def __init__(self, t0, t1, i, mb, m):
        self.mbsize = mb
        super().__init__(t0, t1, i, m) #Call the constructor of the parent class

    #Function override
    def run(self):
        for i in range(self.iterations):
            #grad = self.model.gradient_mb(self.theta, self.mbsize) #Alternative: calling the specific gradient function directly
            grad = self.model.gradient(self.theta, "mb", self.mbsize)
            eta = self.learning_schedule(i)
            self.theta = self.theta - eta * grad
        return self.theta


#This is our previous regression example
X = 2 * np.random.rand(100, 1)
y_real = 4 + 3 * X + np.random.randn(100, 1)

#We create an instance of the model with this example
reg = LinearRegression(2, X, y_real)

#We create an instance of the solution method
#grad = GradientDescent(0.1, 1000, reg)
#grad = StochasticGradientDescent(5, 50, 50, reg)
grad = MBGradient(200, 1000, 1000, 20, reg)

#And run it using the inherited or "interface" function
theta = grad.run()

print(theta)


