# Sales Analysis

import numpy as np

sales=np.array([
    [100,120,340,160,135],
    [141,152,169,163,110],
    [132,156,174,152,105]
])
print(sales)

products=np.array(["laptop","Mouse","headphones","mobile","laptop stand"])

# total sales per product
total_sales=sales.sum(axis=1)
print(total_sales)

# average sales per day
daily_avg=sales.mean(axis=0)
print(daily_avg)

#best selling product
print(products[np.argmax(total_sales)])