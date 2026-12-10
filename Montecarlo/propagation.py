import numpy as np
import sympy as sp
def propagate(dist, N, expression = "", rng_seed=None, **kwargs):
    if rng_seed is not None:
        rng = np.random.default_rng(rng_seed)
    else:
        rng = np.random.default_rng(42)  # default seed for reproducibility
    symbols = sorted(expression.free_symbols, key=lambda s: s.name)  # sort symbols by name for consistent ordering
    f = sp.lambdify(symbols, expression, 'numpy')#converts sympy expression to a fucntion like the usual numpy function such that we can input arrays, but now also needs specifically differiated arguments
    if dist == 'poisson':
        sample_rng = getattr(rng , 'poisson')#gets the poisson function from the rng object, so that we can use it to generate samples
        samples = [sample_rng(size = N, **kwargs[s.name]) for s in symbols]# array of lam values
        #samples = np.asarray(rng.poisson(lam=lams, size=N)#most effective i think, creating one big array of N rows and len(lam) columns
        Y = f(*samples)#no loop needed, since .T splits the array into len(lams) arrays of N length, as 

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
    Y_mean = np.mean(Y)
    Y_std = np.std(Y)
    print(f"Mean of Y: {Y_mean}, Standard Deviation of Y: {Y_std}")#defininging the mean and std, and printing.
    #lastly i think it should return the mean and std, and Y array, samples array, so that we can use all of em if needed in other functions
    return Y_mean, Y_std, Y, samples
            

