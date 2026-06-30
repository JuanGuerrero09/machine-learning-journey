import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

print("Hola mundo")
# Download and prepare the data
data_root = "https://github.com/ageron/data/raw/main/"
lifesat = pd.read_csv(data_root + "lifesat/lifesat.csv")
X = lifesat[["GDP per capita (USD)"]].values
y = lifesat[["Life satisfaction"]].values


model = LinearRegression()
print(model)

model.fit(X, y)

print(model.get_params())

X_new = [[33442.8]]
print(model.predict(X_new))
print(model.predict(X_new), flush=True)
