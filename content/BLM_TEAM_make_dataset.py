
import numpy as np
import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import colors as mpcolors
import netCDF4 as nc

import os



directory = r'C:\Users\swar\OneDrive - Wetsus\__bm_ABL-meteo-paper\bm_007'


# constants as in MicroHH paper
kappa = 0.4 # Von Karman constant [-]
g = 9.81 # gravitational acceleration [m s-2]
cp = 1005. # specific heat of dry air at constant pressure [J k-1 K-1]
p0 = 1.e5 # reference pressure [Pa]
Rd = 287.04 # gas contant for dry air [J K-1 kg-1]
Rv = 461.5 # gas constant for water vapor [J K-1 kg-1]
Lv = 2.5e6 # latent heat of vaporization [J kg-1]
epsilon = Rd/Rv

# other
sigma=5.67e-8 # Stefan Boltzmann constant

#%%

# def replace_outliers(data, dim=0, perc=0.99):

#   # calculate percentile 
#   threshold = data[dim].quantile(perc)

#   # find outliers and replace them with max among remaining values 
#   mask = data[dim].where(abs(data[dim]) <= threshold)
#   # max_value = mask.max().values
#   # .where replace outliers with nan
#   # mask = mask.fillna(max_value)
#   # print(mask)
#   data[dim] = mask

#   return data

#%%

RUNS = [
    "MEAN_REF",
    "MEAN_SPR1",
    "MEAN_SOL1",
    
    "DRYHOT_REF",
    "DRYHOT_SPR1",
    "DRYHOT_SOL1",
]

  
ds = xr.open_mfdataset([os.path.join(directory, f'{run}.nc') for run in RUNS
                   ],)[[
                       'theta', 'q', 'wtheta', 'wq', 'qr', 'thl_bot', 'uw', 'u', 
                       'thetav', 'wthetav', 'TKE', 'uu', 'ww',
                       # 'theta', 'q', 'ql', 'qr', 'thetav', 'T', 'u', 'w', 'blh', 'ibl', 
                       #  'u_prime', 'w_prime',
                       #  'uu', 'vv', 'ww',
                       #  'uw', 'vw', 'wthetav', 'wq', 'wtheta', 'TKE', 'Rif',
                       #  'thl_bot', 'thl_fluxbot', 'qt_fluxbot',
                       #  'phydro', 'rho',
                        ]]

ds['x'] = np.where(ds['x']>25600/2, ds['x']-25600, ds['x'])
ds = ds.sortby('x').sel(x=slice(-3000,10010), drop=True).sel(z=slice(0,1000), drop=True)

#%%

# ds['ustar'] = (ds['uw'].sel(z=5)**2 + ds['vw'].sel(z=5)**2)**.25
# ds['L'] = -ds['ustar']**3/(kappa * g/ds['thetav'].sel(z=5) * ds['wthetav'].sel(z=5))

# ds['wstar'] =  (g/ds['thetav'].sel(z=5) * ds['wthetav'].sel(z=5) * ds['blh'])**(1/3)
# ds['thetavstar'] = -ds['wthetav'].sel(z=5)/ds['ustar']


ds.to_netcdf('data_small.nc')









