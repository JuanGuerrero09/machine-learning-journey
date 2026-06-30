import numpy as np

# def random_search():

func = lambda x: x[0] ** 2 + x[1] ** 2 + 2
vec = [3, 4]

alpha = 1
# d - descent direction
# alpha - learning rate
best_d = None
min_loss = float("inf")

for i in range(3):
    d = np.random.default_rng().integers(-10, 10)

    loss_func = func(vec) + d * alpha

    print("Loss function", loss_func)

    if loss_func < min_loss:
        min_loss = loss_func
        best_d = d

    print(loss_func, d)

print("Final best d and min_loss", best_d, min_loss)

print(func([3, 4]))
# def func(w1, w2):
