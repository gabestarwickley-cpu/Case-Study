#Boilerplate
import numpy as np

import scipy as sp
from scipy.integrate import quad
from scipy.optimize import root

import matplotlib as plt
import matplotlib.pyplot as plt

from sympy import symbols, solve
from scipy.optimize import fsolve

from pyXSteam.XSteam import XSteam
import byutpl.properties.water as wtr
import byutpl.properties.ethanol as etl
import byutpl.properties.pentane as ptn

from scipy.integrate import quad 
import byutpl.eos.srk as srk
from scipy.optimize import root
import numpy as np