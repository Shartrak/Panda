import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import fsolve
from scipy.special import roots_legendre
from sympy import *

# widik = input("Что ты выберешь? ")
# if widik == 1:
# # 1
# duck = lambda x: x*np.cos(x)
# a1, b1 = 0, np.pi/2
# arr1 = quad(duck, a1, b1)[0]
# print(f"Площадь под этим {arr1:.4f}")

# x1 = np.linspace(a1, b1, 200)
# y1 = duck(x1)
# plt.plot(x1, y1, "b-")
# plt.fill_between(x1, y1, color="red")
# plt.xlabel("X")
# plt.ylabel("Y")
# plt.grid()
# plt.show()


# # 2
# penis = lambda x: x**2+2*x
# dildo = lambda x: 7-4*x-x**2
# iner = lambda x: dildo(x)-penis(x)
# x1, x2 = fsolve(iner, [-4, 2])
# print(f"Точки пересечения {x1:.4f} и {x2:.4f}")
# arr2 = quad(iner, x1, x2)[0]
# print(f"DEP {arr2:.4f}")

# x2 = np.linspace(-4, 1, 200)
# y2_1 = penis(x2)
# y2_2 = dildo(x2)
# plt.plot(x2, y2_1, "b-")
# plt.plot(x2, y2_2, "r")
# plt.fill_between(x2, y2_1, y2_2, where=(y2_1<=y2_2), color="green")
# plt.xlabel("X")
# plt.ylabel("Y")
# plt.grid()
# plt.show()

# 3
x_a = lambda t: np.cos(t)
y_a = lambda t: np.sin(t)
x_b = lambda t: 2*np.cos(t)
y_b = lambda t: 3*np.sin(t)
def parametr(x_f, y_f, t1, t2):
    def x_dep(t):
        h = 10**(-6)
        return (x_f(t+h)-x_f(t-h))/(2*h)
    def zalupa(t):
        return y_f(t)*x_dep(t)
    arr = quad(zalupa, t1, t2)[0]
    return abs(arr)

S3_a = parametr(x_a, y_a, 0, 2*np.pi)
print(f"DEP1 {S3_a:.4f}")
S3_b = parametr(x_b, y_b, 0, 2*np.pi)
print(f"DEP2 {S3_b:.4f}")

t = np.linspace(0, 2*np.pi, 1000)
x3_a = x_a(t)
y3_a = y_a(t)
plt.subplot(1, 2, 1)
plt.plot(t, x3_a, "b-")
plt.plot(t, y3_a, "r")
plt.fill_between(t, x3_a, y3_a, where=(x3_a<=y3_a), color="green")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid()

x3_b = x_b(t)
y3_b = y_b(t)
plt.subplot(1, 2, 2)
plt.plot(t, x3_b, "b-")
plt.plot(t, y3_b, "r")
plt.fill_between(t, x3_b, y3_b, where=(x3_b<=y3_b), color="green")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid()
plt.show()


# 4
t=np.linspace(0, 2*pi,100)
r=t
x=r*cos(t)+1
y=r*sin(t)
plt.plot(x,y)
plt.grid(True)
plt.show()