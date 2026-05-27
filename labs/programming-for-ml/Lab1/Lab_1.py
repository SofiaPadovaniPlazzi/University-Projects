# Task 1

import math


## Min function

def find_min(list1):
    minvalue = list1[0]
    for i in range(len(list1)):
        if list1[i] < minvalue:
            minvalue = list1[i]
    return minvalue


## Max function

def find_max(list1):
    maxvalue = list1[0]
    for i in range(len(list1)):
        if list1[i] > maxvalue:
            maxvalue = list1[i]
    return maxvalue


## Mean function

def calculate_mean(list1):
    if len(list1) > 0:
        mean = sum(list1) / len(list1)
        return mean


## Variance function

def calculate_variance(list1):
    temp_var = 0
    mean = sum(list1) / len(list1)
    for i in list1:
        temp_var += (i - mean) ** 2
    variance_var = temp_var / (len(list1) - 1)
    return variance_var


## Standard deviation function

def calculate_std(list1):
    variance = calculate_variance(list1)
    std = math.sqrt(variance)
    return std


## Median function

def calculate_median(list1):
    list1 = sorted(list1)
    n = len(list1)
    if (n % 2 == 0):
        i1 = int(n / 2)
        i2 = i1 - 1
        median = (list1[i1] + list1[i2]) / 2
        return median
    else:
        median = list1[int(n / 2)]
    return median


## Median absolute deviation

def calculate_median_abs_dev(list1):
    tot_sum = []
    median = calculate_median(list1)
    for i in list1:
        diff = abs(i - median)
        tot_sum.append(diff)
    median_ad = calculate_median(tot_sum)
    return median_ad


# Task 2

grades = [8, 6, 1, 7, 8, 9, 8, 7, 10, 7, 6, 9, 7]

## 2.1

min = find_min(grades)
max = find_max(grades)
mean = calculate_mean(grades)
variance = calculate_variance(grades)
std = calculate_std(grades)
median = calculate_median(grades)
median_abs_dev = calculate_median_abs_dev(grades)

print("The minimum value is: ", min, "\nThe maximum value is: ", max,
      "\nThe mean is: ", mean, "\nThe variance is: ", variance,
      "\nThe standard deviation is: ", std, "\nThe median is: ", median,
      "\nThe absolute median absolute deviation is: ", median_abs_dev)

## 2.2

"""
min is the minimum value of a set of numbers.
max is tha maximum value of a set of numbers.
mean is the average of a set of numbers.
variance is the dispersion of a set of numbers.
standard deviation is the amount of dispersion in a set of numbers.
median is the central number of a set of numbers.
median absolute deviation is the dispersion of a set of numbers.
"""

# Task 3

import pandas as pd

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


db_data = open_file("housing.csv")
if db_data:
    df = pd.DataFrame(db_data[1:], columns=db_data[0])

for x in db_data[:10]:
    print(x)

# Task 4
## 4.1

num_districts = len(df)
print(num_districts)

## 4.2
df["median_house_value"] = pd.to_numeric(df["median_house_value"])
house_value_list = df["median_house_value"].tolist()
mean_house_value = calculate_mean(house_value_list)
print(str(mean_house_value))

## 4.3
import matplotlib.pyplot as plt

df["households"] = pd.to_numeric(df["households"])
plt.hist(df["households"], bins=20)
plt.title("Households histogram")
plt.show()
df["median_income"] = pd.to_numeric(df["median_income"])
plt.hist(df["median_income"], bins=20)
plt.title("Median income histogram")
plt.show()
df["housing_median_age"] = pd.to_numeric(df["housing_median_age"])
plt.hist(df["housing_median_age"], bins=100)
plt.title("Housing median age histogram")
plt.show()
plt.hist(df["median_house_value"], bins=100)
plt.title("Median house value histogram")
plt.show()

## 4.4
"""
Housing median age: It can be noticed a peak in the last part of the
graph. This means that there is a significant number of old houses
compared to younger houses. 

Median house value histogram: It can be noticed a peak in the last part of the
graph. This means that, while in the first part of the graph the number of houses
increases and than decreases in relation to the value of the houses,
after a low frequency of mid_high value houses, there is a significant number of
high-value houses. 

It can be concluded that there probably is a maximum default value for both 
housing median age and median house vale, which means that after a certain 
value, they assume a decided maximum value.

"""
## 4.5

"""
Observing the median_income, it can be noticed that the unit used is different
from the unit used in median_house_value.
"""
n = 0
k = 0
sum_nearbay = 0
sum_island = 0
list_ocean_prox = df["ocean_proximity"]
house_value_list = df["median_house_value"]
for i in range(len(list_ocean_prox)):
    if list_ocean_prox[i] == "NEAR BAY":
        sum_nearbay = sum_nearbay + house_value_list[i]
        n += 1
    elif list_ocean_prox[i] == "ISLAND":
        sum_island = sum_island + house_value_list[i]
        k += 1
mean_nearbay_value = sum_nearbay / n
mean_island_value = sum_island / k

print("Mean value of houses near to the bay: " + str(mean_nearbay_value))
print("Mean value of houses in the island: " + str(mean_island_value))

## 4.6

"""
1. the mean and the standard deviation. Because the objective is to identify
with grades higher than the avg.
2. the median and the MAD. Because the median is less sensible to outliers.
"""
