import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.animation as animation

import asyncio
import svgwrite
from svgwrite import cm, mm, px

from tabulate import tabulate
import pandas as pd

def plotData(dataSets):
    for data in dataSets:
        plt.plot(data[0], data[1])

    plt.show()

samples = 10000
x = np.linspace(0, 1, samples)
X = np.array(x)
Y = np.zeros(samples)
#line = [X, np.array(X)]
line = [X, Y]

dataSets = [line]

plotData(dataSets)
