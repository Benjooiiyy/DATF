import numpy as np
import sympy as sp
def propagate(size, expression = "", rng_seed=None, **kwargs):
    if rng_seed is not None:
        rng = np.random.default_rng(rng_seed)
    else:
        rng = np.random.default_rng(42)  # default seed for reproducibility
    symbols = sorted(expression.free_symbols, key=lambda s: s.name)  # sort symbols by name for consistent ordering
    f = sp.lambdify(symbols, expression, 'numpy')#converts sympy expression to a fucntion like the usual numpy function such that we can input arrays, but now also needs specifically differiated arguments
    samples = [getattr(rng, kwargs[s.name][0])(size=size, **kwargs[s.name][1]) for s in symbols]# sets the rng generator to the specific distribution and generates the sample list for each variable in the expression
    Y = f(*samples)  # use the function on the generated samples
    Y_mean = np.mean(Y)
    Y_std = np.std(Y)
    print(f"Mean of Y: {Y_mean}, Standard Deviation of Y: {Y_std}")#defininging the mean and std, and printing.
    #lastly i think it should return the mean and std, and Y array, samples array, so that we can use all of em if needed in other functions
    samples_dict = {s.name: sample for s, sample in zip(symbols, samples)}  # create a dictionary of samples
    return Y_mean, Y_std, Y, samples_dict


                
    



