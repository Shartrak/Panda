from sympy import *
# from scipy import *
import numpy as np
import scipy.integrate as spi
x = Symbol("x")

# # 1
# I1 = integrate(x*sin(5*x), x)
# I2 = integrate(1/((x**2+1)*(x-2)**2), x)
# pprint(I1)
# pprint(I2)

# # 2
# I1 = integrate((1-x**2)**(1/2), (x, -1, 1))
# I2 = integrate(x*exp(3*x), (x, 0, 1))
# pprint(I1)
# pprint(I2)

# # 3
# def left_penis(f, a, b, n):
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     return h*sum(f(x_v[i]) for i in range(n))

# def right_penis(f, a, b, n):
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     return h*sum(f(x_v[i+1]) for i in range(n))

# f = lambda x: x
# a,b=1,2
# n=4
# L = left_penis(f, a, b, n)
# R = right_penis(f, a, b, n)
# print("Левая: ", L)
# print("Правая: ", R)
# print("Точное: ", (b**2 - a**2)/2)
# print("Ещё точнее: ", integrate(x, (x, 1, 2)))

# # 4
# def full_penis(f, a, b, n):
#     n = n**5
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     lw_s = 0
#     up_s = 0
#     for i in range(n+1):
#         seg = x_v[i:i+2]
#         vals = f(seg)
#         m = min(vals)
#         M = max(vals)
#         lw_s += h*m
#         up_s += h*M
#     return lw_s, up_s

# f = lambda x: x
# a,b,n=1,2,4
# lower, upper = full_penis(f, a, b, n)
# print("Нижняя сумма: ", lower)
# print("Верхняя сумма: ", upper)
# print("Среднее: ", (lower+upper)/2)
# print("Точное: ", (b**2 - a**2)/2)
# print("Ещё точнее: ", integrate(x, (x, 1, 2)))

# # 5
# # Рейген
# def left_penis(f, a, b, n):
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     return h*sum(f(x_v[i]) for i in range(n))

# def right_penis(f, a, b, n):
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     return h*sum(f(x_v[i+1]) for i in range(n))

# # Дорбу
# def full_penis(f, a, b, n):
#     # n = n**5
#     x_v = np.linspace(a, b, n+1)
#     h = (b-a)/n
#     lw_s = 0
#     up_s = 0
#     for i in range(n+1):
#         seg = x_v[i:i+2]
#         vals = f(seg)
#         m = min(vals)
#         M = max(vals)
#         lw_s += h*m
#         up_s += h*M
#     return lw_s, up_s

# g = lambda x: np.exp(-x**2)
# a,b=1,2
# n=1000

# L = left_penis(g, a, b, n)
# R = right_penis(g, a, b, n)
# print("Левая: ", L)
# print("Правая: ", R)

# lower, upper = full_penis(g, a, b, n)
# print("Нижняя сумма: ", lower)
# print("Верхняя сумма: ", upper)
# print("Среднее: ", (lower+upper)/2)
# res, err = spi.quad(g, a, b)
# print(f"Значение: {res}")
# print(f"Погрешность: {err}")


# # 6
# # pprint(integrate.simpson(exp(-x**2), np.linspace(1, 2, 1000)))
# t1 = 100
# t2 = 1000
# # lec = []
# def dep (t1, t2, t3, t4):
#     for n_p in [t1, t2+1]:
#         x_s = np.linspace(t3, t4, n_p)
#         y_s = np.exp(-x_s**2)
#         I_s = spi.simpson(y_s, x_s)
#         # lec.append(I_s)
#     # print(f"По Симпсону: {I_s}")
#     return(I_s)
# print(dep(1, t1, 1, 2) - lower)
# print(dep(1, t1, 1, 2) - upper)
# print(dep(1, t2, 1, 2) - lower)
# print(dep(1, t2, 1, 2) - upper)

# # C1
# p1 = 1/((x**2 + 2*x + 3)**(1/2))
# pprint(integrate(p1, x))

# # C2
# p2 = x*cos(x**2)
# pprint(integrate(p2, (x, np.pi/2, 0)))

# C3
# Дорбу
def full_penis(f, a, b, n):
    # n = n**5
    x_v = np.linspace(a, b, n+1)
    h = (b-a)/n
    lw_s = 0
    up_s = 0
    for i in range(n+1):
        seg = x_v[i:i+2]
        vals = f(seg)
        m = min(vals)
        M = max(vals)
        lw_s += h*m
        up_s += h*M
    return lw_s, up_s

def dexter(f, a, b, n, l):
    # x_val = np.linspace(a, b, n+1)
    h = (b-a)/n
    total = 0
    for i in range(n):
        # xi = x_val + l*h
        # total += f(xi)
        x_s = a+i*h
        x_e = a+(i+1)*h
        xi = x_s+l*h
        total += f(xi)*h
    return total

g = lambda x: x
print("="*60)

pprint(dexter(g, 1, 2, 4, 0.5))

print("="*60)

f = lambda x: 2*x**3 - 1
a, b, l = -2, 4, 0.5
for i in range(1, 11):
    n = (2**i)
    pprint(dexter(f, a, b, n, l))

print("="*60)

pprint(integrate(2*x**3 - 1, (x, a, b)))

print("="*60)

lower, upper = full_penis(f, a, b, n)
print("Нижняя сумма: ", lower)
print("Верхняя сумма: ", upper)
print("Среднее: ", (lower+upper)/2)