import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.animation as animation

import asyncio
import svgwrite
from svgwrite import cm, mm, px

from tabulate import tabulate
import pandas as pd

def dddPlot(data, ax):
    #fig = plt.figure()
    ax.plot(data[:, 0], data[:, 1], data[:, 2])

def translate(p, a):
    return a + p

def rotationMatrixX(angle):
    R = np.zeros((3,3))
    R[0] = [1, 0, 0]
    R[1] = [0, np.cos(angle), -np.sin(angle)]
    R[2] = [0, np.sin(angle), np.cos(angle)]

    return R

def rotationMatrixY(angle):
    R = np.zeros((3,3))
    R[0] = [np.cos(angle), 0, np.sin(angle)]
    R[1] = [0, 1, 0]
    R[2] = [-np.sin(angle), 0, np.cos(angle)]

    return R

def rotationMatrixZ(angle):
    R = np.zeros((3,3))
    R[0] = [np.cos(angle), -np.sin(angle), 0]
    R[1] = [np.sin(angle), np.cos(angle), 0]
    R[2] = [0, 0, 1]

    return R

def rotationMatrix(angleX, angleY, angleZ):
    Rx = rotationMatrixX(angleX)
    Ry = rotationMatrixY(angleY)
    Rz = rotationMatrixZ(angleZ)

    return np.dot(Rx, np.dot(Ry, Rz))

def rotateX(points, angle):
    R = rotationMatrixX(angle)

    return np.array([np.dot(R, p) for p in points])

def rotateY(points, angle):
    R = rotationMatrixY(angle)

    return np.array([np.dot(R, p) for p in points])

def rotateZ(points, angle):
    R = rotationMatrixZ(angle)

    return np.array([np.dot(R, p) for p in points])

def rotate(points, angleX, angleY, angleZ):
    R = rotationMatrix(angleX, angleY, angleZ)

    return np.array([np.dot(R, p) for p in points])

def rotatePoint(points, angleX, angleY, angleZ, origin):
    translated = translate(points, -origin)

    rotated = rotate(translated, angleX, angleY, angleZ)

    return translate(rotated, origin)

def line(p1, p2, resolution):
    t = np.array(np.linspace(0, 1, resolution))
    return np.array([s * p2 - ( 1 - s ) * p1 for s in t])

def rotranslate(points, angleX, angleY, angleZ, iterations, ax):
    if iterations == 0:
        return

    origin = points[0, :]

    rotated = rotatePoint(points, angleX, angleY, angleZ, origin)

    endPoint = points[-1, :]

    translated = translate(rotated, -origin)
    translated = translate(translated, endPoint)

    dddPlot(translated, ax)

    rotranslate(translated, angleX, angleY, angleZ, iterations - 1, ax)


ax = plt.figure().add_subplot(projection='3d')

resolution = 1000
pi = np.pi

#p1 = np.array([0, 0, 0])
#p2 = np.array([1, 1, 1])
p1 = np.array([0, 0, 0])
p2 = np.array([1, 1, 1])

l = line(p1, p2, resolution)

origin = l[0, :]

Rx = rotationMatrixX(pi/2)
#rl = np.array([Rx * s for s in l])
rl = rotatePoint(l, 0, pi/2, 0, origin)

#print(l.shape)
#print(Rx.shape)
#print(rl.shape)

#dddPlot(ax, l)
#dddPlot(ax, rl)

angleX = (2*pi)*1.0/np.sqrt(2)
angleY = (2*pi)*1.0/pi
angleZ = (2*pi)*1.0/np.e
iterations = 10
rotranslate(l, angleX, angleY, angleZ, iterations, ax)
plt.show()
