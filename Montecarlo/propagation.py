import sympy as sp
import numpy as np

def sigma(dist, N, expression, **kwargs):
    rng = np.random.default_rng(42)
    f = sp.lambdify(list(expression.free_symbols), expression, 'numpy')
    if dist == 'poisson':
        lams = np.asarray(kwargs['lam'])
        samples = rng.poisson(lam=lams, size=(N, len(lams)))#most effective i think?
        Y=[]
        for row in samples:
            Y.append(f(*samples[row]))
    elif dist == 'normal':
        for loc, scale in zip(kwargs['loc'], kwargs['scale']):
            samples[(loc, scale)] = rng.normal(loc=loc, scale=scale, size=N)
        samples = np.array([samples[kwargs[]] for kwargs in samples.keys()])
        Y = []
        for i in samples[list(samples.keys())[0]]:
            Y.append(f(samples[i]))
                
    elif dist == 'uniform':
        for low, high in zip(kwargs['low'], kwargs['high']):
            samples[(low, high)] = rng.uniform(low=low, high=high, size=N)
        samples = np.array([samples[kwargs[]] for kwargs in samples.keys()])
        Y = []
        for i in samples[list(samples.keys())[0]]:
            Y.append(f(samples[i]))
     else:
            raise ValueError("Unsupported distribution type.")
            
