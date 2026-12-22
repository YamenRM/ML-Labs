import numpy as np

random_numbers = np.random.rand(20)
min_value = np.min(random_numbers)
max_value = np.max(random_numbers)

random_numbers_mean = np.mean(random_numbers)
random_numbers_median = np.median(random_numbers)
random_numbers_std = np.std(random_numbers)

values_greater_than_mean = random_numbers[random_numbers > random_numbers_mean]

normalized_values = (random_numbers - min_value) / (max_value - min_value)

print("Random Numbers:", random_numbers)
print("Mean:", random_numbers_mean)
print("Median:", random_numbers_median)
print("Standard Deviation:", random_numbers_std)
print("Values Greater Than Mean:", values_greater_than_mean)
print("Normalized Values:", normalized_values)