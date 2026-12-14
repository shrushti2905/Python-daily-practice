import pandas as pd

data = {
    "python": [78, 82, 72, 89],
    "DSA": [89, 88, 66, 90],
    "ADBMS": [88, 92, 56, 77],
    "NT": [35, 35, 34, 45]
}

df = pd.DataFrame(data)

print(df)