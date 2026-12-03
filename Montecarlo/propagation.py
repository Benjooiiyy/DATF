import sympy as sp
import numpy as np

def sigma(dist, N, expression, rng_seed=None, **kwargs):
    if rng_seed is not None:
        rng = np.random.default_rng(rng_seed)
    else:
        rng = np.random.default_rng(42)  # default seed for reproducibility

    f = sp.lambdify(list(expression.free_symbols), expression, 'numpy')#converts sympy expression to a fucntion like the usual numpy function such that we can input arrays, but now also needs specifically differiated arguments
    if dist == 'poisson':
        lams = np.asarray(kwargs['lam'])# array of lam values
        samples = rng.poisson(lam=lams, size=(N, len(lams)))#most effective i think, creating one big array of N rows and len(lam) columns
        Y = f(*samples.T)#no loop needed, since .T splits the array into len(lams) arrays of N length, as 

    elif dist == 'normal':
        locs = np.asarray(kwargs['loc'])
        scales = np.asarray(kwargs['scale'])
        samples = rng.normal(loc=locs, scale=scales, size=(N, len(locs)))
        Y = f(*samples.T)
              
    elif dist == 'uniform':
        low = np.asarray(kwargs['low'])
        high = np.asarray(kwargs['high'])
        samples = rng.uniform(low=low, high=high, size=(N, len(low)))
        Y = f(*samples.T)
    
    else:
        raise ValueError("Unsupported distribution type.")
            
