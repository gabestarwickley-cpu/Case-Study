from .boilerplate import *
from .dictionaries import hf, mw
from .boilerplate import etl, wtr, ptn
from .boilerplate import quad, root, srk
from .constants import Tref_K

# Functions contained
# hij
# phase
# psat
# psia

def hij(T,P,Species,Phase):
    '''
    - The function hij takes T (in F), P (in psia) species name (as a string, ex: 'ethanol'), and phase (as a string, ex: 'liquid') as arguments 
    (in that order). If the substance is a liquid, the pressure you enter won't matter, put in whatever. 
    - It returns the enthalpy for the specified component in BTU/lbm.
    - 
    '''

    if Species == 'ethanol' and Phase == 'liquid':
        def cp(T_K):
            return etl.lcp(T_K)
            
        ans = hf['etl_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["etl"]/1055.05585262*453.59237
        return ans

    elif Species == 'ethanol' and Phase == 'vapor':
        def cp(T_K):
            return etl.icp(T_K)
            
        ans = hf['etl_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,etl.tc,etl.pc,etl.acen))/mw["etl"]/1055.05585262*453.59237
        return ans
        
    elif Species == 'water' and Phase == 'liquid':
        def cp(T_K):
            return wtr.lcp(T_K)
            
        ans = hf['wtr_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["wtr"]/1055.05585262*453.59237
        return ans

    elif Species == 'water' and Phase == 'vapor':
        def cp(T_K):
            return wtr.icp(T_K)
            
        ans = hf['wtr_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,wtr.tc,wtr.pc,wtr.acen))/mw["wtr"]/1055.05585262*453.59237
        return ans

    elif Species == 'pentane' and Phase == 'liquid':
        def cp(T_K):
            return ptn.lcp(T_K)
            
        ans = hf['ptn_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["ptn"]/1055.05585262*453.59237
        return ans

    elif Species == 'pentane' and Phase == 'vapor':
        def cp(T_K):
            return ptn.icp(T_K)
            
        ans = hf['ptn_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,ptn.tc,ptn.pc,ptn.acen))/mw["ptn"]/1055.05585262*453.59237
        return ans

# --------------------------------------------------
#              What phase am I function
# --------------------------------------------------

def phase(T,P,Species):
    '''
    Pass the temperature (in F), pressure (in psia), and species name (as a string, ex: 'water').
    Function will tell you what phase the species is in.
    '''
    if Species == 'ethanol':
        pvap = etl.vp((T-32)*(5/9)+273.15)
        if pvap > P*6894.76:
            return print('Species is in the vapor phase.')
        elif pvap < P*6894.76:
            return print('Species is in the liquid phase.')
        else:
            return print('Species is saturated')
        
    if Species == 'water':
        pvap = wtr.vp((T-32)*(5/9)+273.15)
        if pvap > P*6894.76:
            return print('Species is in the vapor phase.')
        elif pvap < P*6894.76:
            return print('Species is in the liquid phase.')
        else:
            return print('Species is saturated')

    if Species == 'pentane':
        pvap = ptn.vp((T-32)*(5/9)+273.15)
        if pvap > P*6894.76:
            return print('Species is in the vapor phase.')
        elif pvap < P*6894.76:
            return print('Species is in the liquid phase.')
        else:
            return print('Species is saturated')

# -----------------------------------------------------
#                 Psat function
# -----------------------------------------------------

def psat(T,Species):
    '''
    Pass the T (in F) and species name (as a string, ex: 'pentane').
    Function will return the saturation pressure in psia.
    '''
    if Species == 'ethanol':
        return (etl.vp((T-32)*(5/9)+273.15))/6894.76
        
    if Species == 'water':
        return (wtr.vp((T-32)*(5/9)+273.15))/6894.76

    if Species == 'pentane':
        return (ptn.vp((T-32)*(5/9)+273.15))/6894.76


# --------------------------------------------------------
#        Pressure conversion from atm to psia
# --------------------------------------------------------
def P_psia(P):
    '''
    Takes P in atm and converts it to psia
    '''
    return P*14.6959

P_psia(2)