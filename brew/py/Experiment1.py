import numpy as np
import math
from matplotlib import pyplot as plt

def identity(x):
    return x

def binaryStep(x, thres):
    return 1 if x > thres else 0

def sigmoid(x, thres):
    return (1/(1+math.exp(-thres * x)))

def bipolarStep(x, thres):
    return 1 if x > thres else -1

def ramp(x):
    if x < 0: return 0
    if x >=0 and x <= 1: return x
    if x > 1: return 1

def relu(x):
    return max(0, x)

def main():
    x = [i for i in range(-10, 10)]
    idres = np.array([identity(i) for i in x])
    binres = np.array([binaryStep(i, 0) for i in x])
    sigres = np.array([sigmoid(i, 1) for i in x])
    bipres = np.array([bipolarStep(i, 0) for i in x])
    rpres = np.array([ramp(i) for i in x])
    rlures = np.array([relu(i) for i in x])

    plt.plot(x, idres, color="red")
    plt.show()

if __name__ == "__main__":
    main()