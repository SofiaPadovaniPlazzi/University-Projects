import numpy as np
from tabulate import tabulate
import math

# COLLECT THE DATA
# Generate 50 random numbers between 0 and 1, rounded to 4 decimals
random_numbers = np.round(np.random.rand(50),4)

# To visualize the numbers as a table
random_numbers_array = random_numbers.reshape(-1,1)
print(tabulate(random_numbers_array, headers=["Generated Random Numbers"], tablefmt="grid"))

# Calculate mean, std, first quantile, third quantile, median
def calculate_mean(X):
    return sum(X)/len(X)
def calculate_std(X):
    mean_value = calculate_mean(X)
    return math.sqrt(sum((x - mean_value)**2 for x in X)/(len(X)-1))
def calculate_quartile(X, n):
    index = int(n * len(X))
    return sorted(X)[index]
def calculate_median(X):
    X_sorted = sorted(X)
    if len(X_sorted)%2 == 0:
        midpoint = len(X_sorted)//2
        return (X_sorted[midpoint-1]+X_sorted[midpoint])/2
    else:
        return X_sorted[len(X_sorted)//2]


mean_value = calculate_mean(random_numbers)
print(f'The average value is: {mean_value}')
standard_dev = calculate_std(random_numbers)
print(f'The standard deviation is: {standard_dev}')
first_quartile = calculate_quartile(random_numbers,0.25)
print(f'The first quantile is: {first_quartile}')
third_quartile = calculate_quartile(random_numbers,0.75)
print(f'The third quantile is: {third_quartile}')
median_value = calculate_median(random_numbers)
print(f'The median value is: {median_value}')

    
#ORGANIZE THE DATA
import matplotlib.pyplot as plt

# Construct a histogram of the empirical data. Make eight bars.
plt.hist(random_numbers,8, edgecolor='black')
plt.title('Histogram of Random Numbers with 8 Bars')
plt.show()

# Construct a histogram of the empirical data. Make five bars.
plt.hist(random_numbers,5, edgecolor='black')
plt.title('Histogram of Random Numbers with 5 Bars')
plt.show()

"""
Describe the Data
In two to three complete sentences, describe the shape of each graph. (Keep it simple. 
Does the graph go straight across, does it have a V shape, does it have a hump in the middle or at either end, and so on. 
One way to help you determine a shape is to draw a smooth curve roughly through the top of the bars.)
Describe how changing the number of bars might change the shape.

"""

# THEORETICAL DISTRIBUTION

"""
X = the sample
μ = mean = 0.5
σ = standard deviation = 0.28
first quartile = 0.25
third quartile = 0.75
median = 0.5

The values obtained for a set of 50 random numbers are similar to the ones above.
"""

# PLOT THE DATA
plt.boxplot(random_numbers)
plt.xlabel('Data')
plt.ylabel('Values')
plt.title('BoxPlot of Random Numbers')

# Calulcate IQR
iqr = third_quartile - first_quartile 
print(f'IQR: {iqr}')

# Outliers thresholds
low_t = first_quartile - 1.5*iqr
high_t = third_quartile + 1.5*iqr

outliers = [x for x in random_numbers if x < low_t or x > high_t]

if outliers:
    plt.plot(np.ones_like(outliers), outliers, 'ro', label='outliers')

plt.show()

# There is no outlier

# COMPARE THE DATA

print(f'min value {min(random_numbers)}')
print(f'max value {max(random_numbers)}')

"""
min value: it should be close to zero, as it is also for random numbers.
first quartile: it should be close to 0.25, as it is also for random numbers.
median: it should be close to 0.5, as it is also for random numbers.
third quartile: it should be close to 0.75, as it is also for random numbers.
maximum value: it should be close to 1, as it is also for random numbers.
width of IQR: it should be close to 0.5, as it is also for random numbers.
overall shape: it should be evenly spread, as it is also for random numbers.
"""

# DISCUSSION QUESTION
"""
Estimated statistics would be closer to theoretical ones, as well for the graph, which would be more evenly distributed.
"""

# NORMAL DISTRIBUTION

import pandas as pd
laps_data = {
    'Lap 1': [135, 134, 129, 125, 133, 130, 132, 127, 132, 135, 132, 134, 128, 132, 136, 129, 134, 129, 130, 131],
    'Lap 2': [130, 131, 128, 125, 132, 130, 131, 128, 130, 131, 131, 130, 127, 131, 129, 129, 131, 129, 129, 128],
    'Lap 3': [131, 131, 127, 126, 132, 130, 133, 127, 127, 131, 132, 130, 128, 131, 129, 129, 132, 130, 129, 130],
    'Lap 4': [132, 129, 127, 125, 132, 129, 131, 130, 128, 132, 131, 130, 128, 131, 129, 128, 131, 130, 129, 128],
    'Lap 5': [130, 128, 130, 124, 131, 129, 134, 128, 126, 130, 130, 131, 128, 132, 129, 128, 132, 129, 129, 129],
    'Lap 6': [131, 128, 127, 125, 130, 130, 134, 126, 127, 131, 129, 130, 129, 130, 129, 129, 132, 129, 129, 130],
    'Lap 7': [133, 129, 129, 125, 132, 129, 131, 128, 124, 130, 129, 130, 128, 130, 129, 129, 132, 128, 128, 130]
}

df = pd.DataFrame(laps_data, index=[f'Race {i}' for i in range(1, 21)])
print(df)

import random 
import seaborn as sns
# Stratified sampling
strat_samples = []
for lap, lap_time in laps_data.items():
    if lap != 'Lap 2':
        sampled_lap_time = random.sample(lap_time, 6)
        strat_samples.append(sampled_lap_time)

for lap_num, sampled_lap_time in enumerate(strat_samples, 2):
     print(f"Lap {lap_num}: {sampled_lap_time}")

# Construct a histogram. Make five to six intervals. Scale the axes.
plt.hist(lap_time, 6,edgecolor='black')
plt.title('Six Intervals Histogram')
plt.xlabel('Lap Time')
plt.ylabel('Frequency')



mean_value = calculate_mean([value for sublist in laps_data.values() for value in sublist])
print(f'The average value is: {mean_value}')
standard_dev = calculate_std([value for sublist in laps_data.values() for value in sublist])
print(f'The standard deviation is: {standard_dev}')

sns.kdeplot([value for sublist in laps_data.values() for value in sublist], color='red')
plt.show()

# Gaussian curve

# ANALYSE THE DISTRIBUTION

# N(130,2)
# With the Histogram I can see where the values are concentrated and the normal distribution of the values

values_laps = [value for sublist in laps_data.values() for value in sublist]

first_quartile_laps = calculate_quartile(values_laps, 0.25)
print(f'Q1: {first_quartile_laps}')
third_quartile_laps = calculate_quartile(values_laps, 0.75)
print(f'Q3: {third_quartile_laps}')
iqr_laps = third_quartile_laps - first_quartile_laps
print(f'IQR: {iqr_laps}')
fifteen_percentile_laps = calculate_quartile(values_laps, 0.15)
print(f'15th percentile: {fifteen_percentile_laps}')
eightyfive_percentile_laps = calculate_quartile(values_laps, 0.85)
print(f'85th percentile: {eightyfive_percentile_laps}')
# This value indicates the lap time below which 85% of the obvservations in the ds fall.

median_value_laps = calculate_median(values_laps)
print(f'Median value: {median_value_laps}')

laps_greater_130 = sum(value > 130 for value in values_laps)
total_lap_time = len(values_laps)
prob_greater_130 = laps_greater_130 / total_lap_time
print(f'Empirical probability time is higher than 130: {prob_greater_130}')


# THEORETICAL DISTRIBUTION
from scipy.stats import norm

# Fit normal distribution
lap_values = np.concatenate(list(laps_data.values()))
normal_mean = np.mean(lap_values)
normal_std = np.std(lap_values)
theoretical_25th_percentile = norm.ppf(0.25, loc=normal_mean, scale=normal_std)
theoretical_75th_percentile = norm.ppf(0.75, loc=normal_mean, scale=normal_std)

print(f'Theoretical 25th Percentile: {theoretical_25th_percentile}')
print(f'Theoretical 75th Percentile: {theoretical_75th_percentile}')

print(f'Normal Distribution Parameters:')
print(f'Mean (and Median): {normal_mean}')
print(f'Standard Deviation: {normal_std}')


"""
15th percentile = 130 - 1.036 * 2.2 = 127.4 
85th percentile = 130 + 1.036 * 2.2 = 132
Median = Mean = 129.7
Prob grater than 130 s (using CDF) = 1 - (0.5 + 0.5 * error function(129.7 - 130 / 2 * sqare root (2))) = 0.56
What highly change is the probability a value is higher than 130 seconds, as in the theoretical distribution
the CDF is used, while before we used the data to calculate the proportion.
"""

# CENTRAL LIMIT THEOREM (COOKIE RECIPES)

recipe_dict = {1:1,2:5,3:2,4:5,5:6,6:1,7:2,8:6,9:5,10:2,11:5,12:1,13:1,14:3,15:2,16:2,17:2,18:4,19:6,20:1,21:6,
               22:5,23:2,24:5,25:1,26:6,27:4,28:1,29:6,30:2,31:3,32:4,33:5,34:6,35:6,36:1,37:1,38:2,39:1,40:6,
               41:1,42:6,43:2,44:6,45:2,46:2,47:2,48:11,49:5,50:5,51:4,52:6,53:5,54:1,55:1,56:2,57:4,58:3,59:6,60:5}

values_recipe = list(recipe_dict.values())

mean_value_rec = calculate_mean(values_recipe)
print(f'Mean value of recipes is: {mean_value_rec}')
std_value_rec = calculate_std(values_recipe)
print(f'The standard deviation of recipes is: {std_value_rec}')

# COLLECT DATA
samples = []
averages_5 = []

for i in range(4):
    sample = random.sample(values_recipe, 5)
    samples.append(sample)
    print(f'sample {i}: {sample}')
    print(f'Avergae value of sample {i}: {round(calculate_mean(sample),1)}')
    averages_5.append(round(calculate_mean(sample),1))

random_values = [value for sublist in samples for value in sublist ]
mean_value = calculate_mean(random_values)
print(f'Total mean of random values: {mean_value}')
std_value = calculate_std(random_values)
print(f'Standard deviation: {std_value}')
print(f'Standard error of the mean: {std_value/math.sqrt(len(random_values))}')

# Histogram
plt.hist(averages_5,width=0.5,edgecolor='black')
plt.xlabel('Time (days)')
plt.ylabel('Frequency')
plt.title('Histogram n=5')
sns.kdeplot(values_recipe, color='red')
plt.show()

# Again, use a random number generator to randomly select four samples from the population. 
# This time, make the samples of size n = 10. 
averages_10 = []
sample = []
for i in range(4):
    sample = random.sample(values_recipe, 10)
    samples.append(sample)
    print(f'sample {i}: {sample}')
    print(f'Avergae value of sample {i}: {round(calculate_mean(sample),1)}')
    averages_10.append(round(calculate_mean(sample),1))

random_values = [value for sublist in samples for value in sublist ]
mean_value = calculate_mean(random_values)
print(f'Total mean of random values: {mean_value}')
std_value = calculate_std(random_values)
print(f'Standard deviation: {std_value}')
print(f'Standard error of the mean: {std_value/math.sqrt(len(random_values))}')

# Histogram with averages
plt.hist(averages_10,width=0.5,edgecolor='black')
plt.xlabel('Time (days)')
plt.ylabel('Frequency')
plt.title('Histogram n=10')
sns.kdeplot(values_recipe, color='red')
plt.show()

# For the original population, construct a histogram. Make intervals with a bar width of one day.

plt.hist(values_recipe,width=1,edgecolor='black')
plt.xlabel('Time (days)')
plt.ylabel('Frequency')
plt.title('Histogram original population')
sns.kdeplot(values_recipe, color='red')
plt.show()

# DISCUSSION QUESTIONS
"""
All three the histograms look similar. The red line can be observed to analyse the explainatory curve.
In all histograms the values are more distributed on the center, while not many values can be found in the margins.
This is more noticeable in the population histogram.

n = 5:x-bar ~ N(3.57,0.97)
n = 10:x-bar ~ N(3.57,0.68) -- smaller std because n is greater

In simpler terms, when you have more data points in each sample (larger n each sample mean tends to be 
closer to the population mean, resulting in less variability in the distribution of sample means, hence 
a smaller standard deviation.

The shape of the distribution of the data changed because, as n increased from 5 to 10, the Central Limit 
Theorem became more applicable,  and the distribution more closely approximated to normal distribution. 
With a larger sample size, the sample means fall around the population mean, resulting in a more symmetric 
distribution.

"""


