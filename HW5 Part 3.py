# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 22:17:35 2026

@author: bryba
"""

import numpy as np
import matplotlib.pyplot as pp

data = np.loadtxt("fismflux20020824.dat", comments="#")
bin56 = data[:, 61]
measurement = np.arange(len(bin56))
pp.plot(measurement, bin56)
pp.xlabel("Measurement index")
pp.ylabel("Spectral irradiance (W/m^2/nm)")
pp.title("Solar EUV spectrum bin 56")
pp.savefig("solar_bin56.png")
pp.close()
