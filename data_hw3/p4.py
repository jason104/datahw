import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import pandas as pd

def gibbs():
    #Gibbs setup
    theta = np.random.randint(1, 112)
    x_array, lambda1_array, lambda2_array = [], [], []
    x_array.append(0)
    a1 = np.random.gamma(shape=10, scale=1/10)
    lambda1_array.append(np.random.gamma(shape=3, scale=1/a1))

    for i in range(theta):
        xi = np.random.poisson(lam=lambda1_array[i])
        x_array.append(xi)
        lambda1_array.append(np.random.gamma(shape=3+xi, scale=1/(a1+1)))

    x_array.append(0)
    a2 = np.random.gamma(shape=10, scale=1/10)
    lambda2_array.append(np.random.gamma(shape=3, scale=1/a2))
    for i in range(112 - theta):
        xi = np.random.poisson(lam=lambda2_array[i])
        x_array.append(xi)
        lambda2_array.append(np.random.gamma(shape=3+xi, scale=1/(a1+1)))

    return theta, lambda1_array, lambda2_array

if __name__ == '__main__':
    iters = 3000

    #(a)
    lambda1, lambda2, theta = [], [], []
    for i in range(iters):
        theta.append(np.random.randint(1, 112))
        a1 = np.random.gamma(shape=10, scale=1/10)
        lambda1.append(np.random.gamma(shape=3, scale=1/a1))

        a2 = np.random.gamma(shape=10, scale=1/10)
        lambda2.append(np.random.gamma(shape=3, scale=1/a2))
    print("Mean of theta = {}, lambda1 = {}, lambda2 = {}".format(np.mean(theta), np.mean(lambda1), np.mean(lambda2)))
    plt.hist(theta)
    plt.ylabel('theta', fontsize="10")
    plt.show()
    plt.hist(lambda1)
    plt.ylabel('lambda1', fontsize="10")
    plt.show()
    plt.hist(lambda2)
    plt.ylabel('lambda2', fontsize="10")
    plt.show()

    #(b)
    lambda1, lambda2, theta = [], [], []
    for i in range(iters):
        theta.append(np.random.randint(1, 112))
        a1 = np.random.gamma(shape=10, scale=1/10)
        lambda1.append(np.random.gamma(shape=3, scale=1/a1))
        lambda2.append(lambda1[i] * np.random.uniform(np.log(1/8), np.log(2)))
    print("Mean of theta = {}, lambda1 = {}, lambda2 = {}".format(np.mean(theta), np.mean(lambda1), np.mean(lambda2)))
    plt.hist(theta)
    plt.ylabel('theta', fontsize="10")
    plt.show()
    plt.hist(lambda1)
    plt.ylabel('lambda1', fontsize="10")
    plt.show()
    plt.hist(lambda2)
    plt.ylabel('lambda2', fontsize="10")
    plt.show()


    #(c)
    lambda1, lambda2, theta = [], [], []
    for i in range(iters):
        theta.append(np.random.randint(1, 112))
        a1 = np.random.uniform(0, 100)
        lambda1.append(np.random.gamma(shape=3, scale=1/a1))

        a2 = np.random.uniform(0, 100)
        lambda2.append(np.random.gamma(shape=3, scale=1/a2))
    print("Mean of theta = {}, lambda1 = {}, lambda2 = {}".format(np.mean(theta), np.mean(lambda1), np.mean(lambda2)))
    plt.hist(theta)
    plt.ylabel('theta', fontsize="10")
    plt.show()
    plt.hist(lambda1)
    plt.ylabel('lambda1', fontsize="10")
    plt.show()
    plt.hist(lambda2)
    plt.ylabel('lambda2', fontsize="10")
    plt.show()


    #(e)
    theta, lambda1, lambda2 = gibbs()
    print("Mean of lambda1 = {}, lambda2 = {}".format(np.mean(lambda1), np.mean(lambda2)))
    print("Standard deviation of lambda1 = {}, lambda2 = {}".format(np.std(lambda1), np.std(lambda2)))
    print("Standard error of lambda1 = {}, lambda2 = {}".format(np.std(lambda1)/(theta**0.5), np.std(lambda2)/((112-theta)**0.5)))

    x1, x2 = [], []
    for i in range(len(lambda1)):
        x1.append(i+1)
    for i in range(len(lambda2)):
        x2.append(theta+i+1)
    plt.plot(x1, lambda1)
    plt.xlabel('year', fontsize="10")
    plt.ylabel('lambda value', fontsize="10")
    #plt.legend()
    plt.show()
    plt.plot(x2, lambda2)
    plt.xlabel('year', fontsize="10")
    plt.ylabel('lambda value', fontsize="10")
    #plt.legend()
    plt.show()


    #(f)
    plt.hist(lambda1, density=True)
    plt.ylabel('lambda1', fontsize="10")
    plt.show()
    plt.hist(lambda2, density=True)
    plt.ylabel('lambda2', fontsize="10")
    plt.show()

    s1 = pd.Series(lambda1)
    print("lambda1 statistics:")
    print(s1.describe())
    s2 = pd.Series(lambda2)
    print("lambda2 statistics:")
    print(s2.describe())
