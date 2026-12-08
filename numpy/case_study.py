# healthcare Analysis
import numpy as np

heart_rate=np.array([
[72,80,85],
[76,72,84],
[82,84,90]
])

#avergage hearate each patient
print(heart_rate.mean(axis=0))

#highest heart rate of each patient
print(heart_rate.max(axis=0))

#readings above threshold 80
print(heart_rate>80)

