from math import dist

import numpy as np
def sigma(dist, N, formula(**kwargs), **kwargs):
    rng = np.random.default_rng(42)
    f(kwargs) = formula(kwargs)
    if dist == 'poisson':
        for lam in kwargs['lam']:
            samples[lam] = rng.poisson(lam=lam, size=N)
        samples = np.array([samples[kwargs[]] for kwargs in samples.keys()])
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
            for var in variables:
                var_samples = rng_model()
#ive built the rangom_model function to generate samples based on the specified distribution type and parameters
#next will be to get the formula function to work 
    Y = []
    np.array([samples[kwargs[]] for kwargs in samples.keys()])
    for i in samples[list(samples.keys())[0]]:
        Y.append(f(samples[i]))
        
        
            
            var['samples'] = var_samples