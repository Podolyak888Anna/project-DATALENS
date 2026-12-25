import numpy as np
import os
import sys
sys.path.append(os.path.dirname(__file__))
from load_data import load_rows
from analysis import get_age, get_engine


def main():
    records = load_rows()

    ages = []
    for r in records:
        a = get_age(r)
        if a is not None and a > 0:
            ages.append(a)

    values = np.array(ages)

    print("shape:", values.shape)
    print("mean:", values.mean())
    print("max:", values.max())

    above_average = values[values > values.mean()]
    print("above average:", len(above_average))

    caps = []
    ages2 = []
    for r in records:
        c = get_engine(r)
        a = get_age(r)
        if c is not None and c > 0 and a is not None and a > 0:
            caps.append(c)
            ages2.append(a)

    table = np.array([caps[:100], ages2[:100]]).T
    print("table shape:", table.shape)
    print(table[:3, :2])


if __name__ == "__main__":
    main() 