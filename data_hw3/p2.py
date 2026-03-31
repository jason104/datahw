import numpy as np
import scipy.stats as stats

def p_pdf(x):
    return np.exp(-(np.abs(x) ** 3) / 3)
def f_x(x):
    return x ** 2
    #return 1/(1 + np.exp(-x))

def distribution_norm(mu=0, sigma=1):
    # return probability given a value
    distribution = stats.norm(mu, sigma)
    return distribution

def distribution_uni(loc=0, scale=1):
    # return probability given a value
    distribution = stats.uniform(loc, scale)
    return distribution

if __name__ == "__main__":
    # pre-setting
    n = 1000
    #mu_target = 3.5
    #sigma_target = 1
    mu_appro = 0
    sigma_appro = 1
    #p_x = distribution(mu_target, sigma_target)
    q_x = distribution_norm(mu_appro, sigma_appro)

    value_sum = 0
    norm_term = 0
    for i in range(n):
        # sample from different distribution
        x_i = np.random.normal(mu_appro, sigma_appro)
        value = f_x(x_i) * (p_pdf(x_i) / q_x.pdf(x_i))
        value_sum += value
        norm_term += p_pdf(x_i) / q_x.pdf(x_i)
    print("Importance sampling result: {}".format(value_sum / norm_term))


    q_x = distribution_uni(-3, 6)
    value_sum = 0
    count = 0
    for i in range(n):
        ui = np.random.uniform(0, 1)
        xi = np.random.uniform(-3, 3)
        if (ui <= p_pdf(xi) / (q_x.pdf(x_i) * 6)):
            count += 1
            value_sum += f_x(xi)
    print("Rejection sampling result: {}".format(value_sum / count))


