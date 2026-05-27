#Task 1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

'''
Description: Function to read a csv file and return lines of data
params: in: filename
        out: lines
'''
def open_file(file_name):
    db = []
    try:
        f = open(file_name, "r")
        for row in f:
            row_mod = row.strip().split(',')
            db.append(row_mod)
    except FileNotFoundError:
        print("File " + file_name + " not found.")
    return db


db_data = open_file("inc_subset.csv")
if db_data:
    # Extract column names and data rows
    columns = db_data[0]
    data_rows = db_data[1:]
    df = pd.DataFrame(data_rows, columns=columns)

df.rename(columns={df.columns[0]: 'index', df.columns[1]: 'age', df.columns[2]: 'income'}, inplace=True)

#Convert age and income columns in int and float type
df["age"] = df["age"].astype(int)
df["income"] = df["income"].astype(float)

print(df)

"""
Debugger: it is useful to analyse the steps of your programme and see what happen 
at a certain line, inside or outside a function, and which values the variables
assumes at every step.

Ex. I want to know what happens inside my function, especially when there are loops
and conditions.

Print function: useful to quickly verify the values of variables or print error 
messages. 

Ex. A multiplication between two sums is 0. I print the values of the sums to understand
where is the error and on which one I should focus.
"""

#Task 2
#2.1
#Perform linear regression on training data

# Yes , random samples are better.

'''
Description: Function to take 2 arrays of data and calculate linear regression coefficients
params: in: x[] , y[]
        out: a, b -> Regression co-efficients
'''
def lin_reg(x,y):
    n = len(x)
    sum_xy = sum(x[i] * y[i] for i in range(n))
    sum_x = sum(x)
    sum_y = sum(y)
    sum_squared_x = sum(x[i]*x[i] for i in range(n))
    sum_x_squared = sum_x * sum_x

    b = (n * sum_xy -(sum_x * sum_y)) / (n * sum_squared_x - sum_x_squared)
    a = (sum_y - b*sum_x)/n
    return a,b


#Division 80/20 of db in training and validation datasets
validation_proportion=0.2
# random state gives the same random samples of data with seed 42
validation_data = df.sample(frac=validation_proportion, random_state=42)
training_data = df.drop(validation_data.index)
#training_data = df.sample(frac=training_proportion, random_state=42)
training_data = training_data.reset_index()
validation_data = validation_data.reset_index()

# dependent variable = income, independent variable = age
x_train = training_data["age"].astype(int)
y_train = training_data["income"].astype(float)

a,b = lin_reg(x_train,y_train)
#print the estimated intercept and coefficient
print(a,b)

#2.2
fig, ax = plt.subplots()
ax.plot(training_data["age"], training_data["income"], "ro", label="training points")
ax.plot(training_data["age"], a + b * training_data["age"], "g", label="regression line")
ax.legend()
ax.set_xlabel("Age")
ax.set_ylabel("Income")

plt.show()

#2.3
x_validation = validation_data["age"].astype(int)
y_validation = validation_data["income"].astype(float)
pred_validation_income = a + b * x_validation
real_pred = pd.DataFrame({"Real income values": y_validation, "Predicted income values": pred_validation_income})
print(real_pred)

"""
The values are similar but not equal. 
"""

#2.4

"""
Description: Function to calculate MSE of given input
params: in: x[] , y[]
        out: MSE
"""
def calculate_MSE(x,y):
    y_predicted = a + b * x
    mse = (sum(((y[i] - y_predicted[i]) ** 2) for i in range(len(y))))/len(y)
    return mse

#x = df["age"].astype(int)
#y = df["income"].astype(float)


mse = calculate_MSE(x_validation,y_validation)
print("MSE is: " + str(mse))

#2.5
"""
MSE indicates how accurate the predicted model is.
In this case a MSE = 342.6809991571685 and RMSE = 18.

Yes, For the data set it is predecting well when the age range is between 30 to 45. 
To improve we can use poly regression.
"""

#Task 3
db_data = open_file("inc_utf.csv")
if db_data:
    # Extract column names and data rows
    columns = db_data[0]
    data_rows = db_data[1:]
    df = pd.DataFrame(data_rows, columns=columns)
df["age"] = df["age"].str.replace(" years", '')
df["age"] = df["age"].str.replace("+", '')
df["age"] = df["age"].astype(int)
df["2020"] = df["2020"].astype(float)
print(df)

#3.1
df_grouped = df.groupby("age")["2020"].mean().reset_index()
df_grouped.rename(columns={"2020": "mean_income"}, inplace=True)
print(df_grouped)

#3.2
validation_proportion=0.2
validation_data = df_grouped.sample(frac=validation_proportion,random_state=42)
training_data = df_grouped.drop(validation_data.index)
validation_data = validation_data.reset_index()
#training_proportion= 1 - validation_proportion
#training_data = df_grouped.sample(frac=training_proportion,random_state=42)
training_data = training_data.reset_index()

x_train = training_data["age"].astype(int)
y_train = training_data["mean_income"].astype(float)

a,b = lin_reg(x_train,y_train)
print(a,b)

#3.3

fig, ax = plt.subplots()
ax.plot(training_data["age"], training_data["mean_income"], 'ro', label='training points')
ax.plot(training_data["age"], a + b * training_data["age"], 'g', label='regression line')
ax.legend()
ax.set_xlabel("Age")
ax.set_ylabel("Mean income")
plt.show()

#3.4
x_validation = validation_data["age"].astype(int)
y_validation = validation_data["mean_income"].astype(float)
pred_validation_income = a + b * x_validation
real_pred = pd.DataFrame({'Real income values': y_validation, 'Predicted income values': pred_validation_income})
print(real_pred)

"""
The difference between the real and predicted income values is significant.
"""

#3.5

"""
MSE is 12007.559314396383 and RMSE is 109 which is high compared to the previous data set. 
Hence this model will not fit well.
"""
#x = df_grouped["age"].astype(int)
#y = df_grouped["mean_income"].astype(float)
mse = calculate_MSE(x_validation,y_validation)
print("MSE is: " + str(mse))

#3.6
"""
In this case, MSE is higher because, as we can see from the previous graph,
a liner regression model is not the best way to represent the relationship 
between Age and Income.
"""

#Task 4
#4.1
"""
Graph: task 3.6
MSE: this MSE is higher.
Predicted values: these are less accurate compared to the first values.
"""
#4.2
"""
A non-linear regression model should be performed. (polynomial regression)
"""

#Task 5
def poly_reg(x, y, degrees):
    results = []

    for i in degrees:
        #initilize polynomial feature class
        poly_features = PolynomialFeatures(degree=i, include_bias=False)
        # Learn the parameters and apply the transformation to new data
        X_poly = poly_features.fit_transform(x.values.reshape(-1, 1))
        #initialize the linear regression model
        lin_reg = LinearRegression()
        #Learn and estimate the parameters of the transformation
        lin_reg.fit(X_poly, y)

        x_validation_poly = poly_features.transform(x_validation.values.reshape(-1, 1))
        y_pred = lin_reg.predict(x_validation_poly)

        mse = mean_squared_error(y_validation, y_pred)
        results.append({
            "degree": i,
            "coefficients": lin_reg.coef_,
            "intercept": lin_reg.intercept_,
            "mse": mse
        })
    return results

degree_test = [2,3,4,8,10,12,16,32]
results = poly_reg(x_train, y_train, degree_test)
for result in results:
    print(f"Degree {result['degree']}: MSE = {result['mse']}")

#5.3
"""
Validation dataset to choose the best hyperparameters. To tune Hyperparameter the training data set is used.
"""

#5.4
"""
To do that we need to compare MSE values. In this case the polynomial
regression model with degree = 8 is the best.
"""

#5.5
best_degree = None
best_coefficients = None
best_intercept = None
best_mse = float('inf')
x = df_grouped["age"].astype(int)
y = df_grouped["mean_income"].astype(float)

for result in results:
    degree = result['degree']
    mse = result['mse']

    if mse < best_mse:
        best_degree = degree
        best_mse = mse
        best_coefficients = result["coefficients"]
        best_intercept = result["intercept"]

print(f"Best Degree: {best_degree}")
print(f"Best Coefficients: {best_coefficients}")
print(f"Best Intercept: {best_intercept}")

# Generate polynomial features for plotting
x_poly = PolynomialFeatures(degree=best_degree, include_bias=False).fit_transform(x.values.reshape(-1, 1))

# Predictions from the optimal polynomial regression model
y_poly_pred = np.dot(x_poly, best_coefficients)
y_poly_pred = y_poly_pred + best_intercept

# Linear regression predictions
y_linear_pred = a + b * x
plt.plot(x, y_linear_pred, color="g", label="Linear Regression")

# Plot the data points
plt.scatter(x, y, color="r", label="Data Points")

# Plot the polynomial regression line
plt.plot(x, y_poly_pred, color="b", label=f"Polynomial Degree {best_degree} Regression")

# Labels and legend
plt.xlabel("Age")
plt.ylabel("Mean Income")
plt.legend()
plt.title("Polynomial Regression vs. Linear Regression")
plt.show()
