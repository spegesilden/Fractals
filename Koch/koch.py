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
        plt.plot(data['x'], data['y'])

    plt.show()

def plotPoints(points, samples):
    data = pd.DataFrame()
    data = getLines(points, samples)

    plt.plot(data['x'], data['y'])

    plt.yticks(np.arange(0, 1, 0.25))
    plt.show()

def getLine(start, end, samples):
    X = np.array(np.linspace(start[0], end[0], samples))
    Y = np.array(np.linspace(start[1], end[1], samples))

    line = pd.DataFrame({'x': X, 'y': Y})

    return line

def getLines(points, samples):
    lines = pd.DataFrame()
    #print(points)

    for i in range(1, len(points)):
        start = points[i - 1]
        end = points[i]

        newLine = getLine(start, end, samples)
        #print(newLine)
        #newLine = {'x': newLine[:, 0], 'y': newLine[:, 1]}
        lines = pd.concat([lines, newLine], ignore_index=True, sort=False)
        #print(lines)

    #print(lines)
    return lines

def findBreakingPoint(start, end, distanceModifier):
    midPoint = ((end + start) / 2.0)
    translatedMidPoint = midPoint - start
    dilatedMidPoint = translatedMidPoint * distanceModifier

    return distanceModifier + start

    return ((end[0] - start[0]) * distanceModifier, (end[1] - start[1]) * distanceModifier)

def plotLines(points, samples):
    lines = getLines(points, samples)
    #print(lines)

    plt.plot(lines['x'], lines['y'])
    plt.show()

def normal(v):
    n = np.linalg.norm(v)
    return np.array((-v[1], v[0])) / n

def translate(v1, v2):
    return v1 + v2

#def triangle(start, end, breakingPoint, distance):

def addTriangle(start, end, breakingPointsDistanceModifier, distanceModifier):
    breakingPoint = np.array(findBreakingPoint(start, end, distanceModifier))
    d1 = np.linalg.norm(breakingPoint - start)
    d2 = np.linalg.norm(end - breakingPoint)

    if d1 <= d2:
        d = d1
    else:
        d = d2

    distance = d / 3.0
    distanceVector = np.array([distance, distance]) / 2.0
    breakingPoints = []

    length = np.linalg.norm(end - start)
    origin = translate(end - breakingPoint, -breakingPoint)
    originNormed = origin / np.linalg.norm(origin)

    # Leftmost point
    bpOrigin = breakingPoint - start
    bp = bpOrigin - distanceVector
    bp = bp + start
    breakingPoints.append(bp)

    # Mid point
    normalVector = normal(end - start)
    bp = normalVector * np.cos(np.pi / 2.0)
    bp = bpOrigin + bp
    breakingPoints.append(bp)

    # Rightmost point
    bp = bpOrigin + distanceVector
    bp = bp + start
    breakingPoints.append(bp)

    return breakingPoints

def addTriangles(points, breakingPointsDistanceModifier, distanceModifier):
    verticies = []

    for i in range(1, len(points)):
        start = points[i - 1]
        end = points[i]

        breakingPoints = addTriangle(start, end, breakingPointsDistanceModifier, distanceModifier)

        verticies.append(start)
        for v in breakingPoints:
            verticies.append(v)

    verticies.append(end)

    return verticies

def iterate(points, breakingPointsDistanceModifier, distanceModifier, iterations):
    if iterations == 0:
        return points

    triangles = addTriangles(points, breakingPointsDistanceModifier, distanceModifier)
    return iterate(triangles, breakingPointsDistanceModifier, distanceModifier, iterations - 1)

samples = 10000

start = (0, 0)
end = (1, 1)
line = getLine(start, end, samples)
#tline = addTriangle(line, 1.0/3.0)

dataSets = [line]

points = [(0,0), (1,1), (2,0)]
points = [(0,0), (1,0)]
lines = getLines(points, samples)
#plotLines(points, samples)

start = np.array([0,0])
end = np.array([1,0])
distanceModifier = 1.0/2.0
#distanceModifier = 1.0
breakingPointsDistanceModifier = 0.5

m = findBreakingPoint(start, end, distanceModifier)

n = normal(end - start)
point = {'x': [end[0] - start[0]], 'y': [end[1] - start[1]]}
normalPoint = {'x': [n[0] - start[0]], 'y': [n[1] - start[1]]}

iterations = 1
points = np.array([start, end])
triangles = iterate(points, breakingPointsDistanceModifier, distanceModifier, iterations)
print(triangles)

plotLines(triangles, samples)

#plotData(dataSets)
