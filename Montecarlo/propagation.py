import numpy as np
import sympy as sp
def propagate(size, expression = "", rng_seed=None, **kwargs):
    if rng_seed is not None:
        rng = np.random.default_rng(rng_seed)
    else:
        rng = np.random.default_rng(42)  # default seed for reproducibility
    symbols = sorted(expression.free_symbols, key=lambda s: s.name)  # sort symbols by name for consistent ordering
    f = sp.lambdify(symbols, expression, 'numpy')#converts sympy expression to a fucntion like the usual numpy function such that we can input arrays, but now also needs specifically differiated arguments
    sample_rng = {}
    #for s in symbols:
        #sample_rng[kwargs[s.name]] = getattr(rng, kwargs[s.name]['dist'])  # gets the appropriate sampling function from the rng object based on the distribution type
    samples = [getattr(rng, kwargs[s.name][0])(size=size, **kwargs[s.name][1]) for s in symbols]
    Y = f(*samples)  # evaluate the function with the generated samples
    Y_mean = np.mean(Y)
    Y_std = np.std(Y)
    print(f"Mean of Y: {Y_mean}, Standard Deviation of Y: {Y_std}")#defininging the mean and std, and printing.
    #lastly i think it should return the mean and std, and Y array, samples array, so that we can use all of em if needed in other functions
    return Y_mean, Y_std, Y, samples
                
    



