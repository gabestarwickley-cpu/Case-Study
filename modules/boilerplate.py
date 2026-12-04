#Boilerplate
import numpy as np

import scipy as sp
from scipy.integrate import quad
from scipy.optimize import root
from scipy.optimize import fsolve

import matplotlib as plt
import matplotlib.pyplot as plt

from sympy import symbols, solve

from pyXSteam.XSteam import XSteam
steam = XSteam(XSteam.UNIT_SYSTEM_FLS)

import byutpl.properties.water as wtr
import byutpl.properties.ethanol as etl
import byutpl.properties.pentane as ptn
import byutpl.eos.srk as srk
