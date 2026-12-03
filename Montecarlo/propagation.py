from math import dist

import numpy as np
def sigma(dist, N, formula(**kwargs), **kwargs):
    rng = np.random.default_rng(42)
    f(kwargs) = formula(kwargs)
    if dist == 'poisson':
        lams = np.asarray(kwargs['lam'])
        samples = rng.poisson(lam=lams[:, None], size=(N, len(lams)))#most effective i think?
        for lam in kwargs['lam']:
            samples[lam] = rng.poisson(lam=lam, size=N)
        samples = np.array([samples[kwargs[]] for kwargs in samples.keys()])
        sample = np.array([rng.poisson(lam=lam, size=N) for lam in kwargs['lam']])#possibly more efficient way
        Y=[]
        for i in samples[list(samples.keys())[0]]:
            Y.append(f(samples[i]))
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
            
