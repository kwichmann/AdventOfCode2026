import pandas as pd
from math import prod

df = pd.read_csv("../data/day01.txt", names = ["id"])

# Part 1
top_ids = list(df["id"].value_counts().head(3).index)

print(prod(top_ids))

# Part 2
bottom_ids = list(df["id"].value_counts().tail(3).index)

print(prod(bottom_ids))
