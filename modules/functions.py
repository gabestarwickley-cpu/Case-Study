from .boilerplate import *
from .dictionaries import hf, mw, hf_phases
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
            
        ans = hf_phases['etl_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["etl"]/1055.05585262*453.59237
        return ans

    elif Species == 'ethanol' and Phase == 'vapor':
        def cp(T_K):
            return etl.icp(T_K)
            
        ans = hf_phases['etl_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,etl.tc,etl.pc,etl.acen))/mw["etl"]/1055.05585262*453.59237
        return ans
        
    elif Species == 'water' and Phase == 'liquid':
        def cp(T_K):
            return wtr.lcp(T_K)
            
        ans = hf_phases['wtr_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["wtr"]/1055.05585262*453.59237
        return ans

    elif Species == 'water' and Phase == 'vapor':
        def cp(T_K):
            return wtr.icp(T_K)
            
        ans = hf_phases['wtr_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,wtr.tc,wtr.pc,wtr.acen))/mw["wtr"]/1055.05585262*453.59237
        return ans

    elif Species == 'pentane' and Phase == 'liquid':
        def cp(T_K):
            return ptn.lcp(T_K)
            
        ans = hf_phases['ptn_l'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0])/mw["ptn"]/1055.05585262*453.59237
        return ans

    elif Species == 'pentane' and Phase == 'vapor':
        def cp(T_K):
            return ptn.icp(T_K)
            
        ans = hf_phases['ptn_v'] + (quad(cp, Tref_K, (T-32)*(5/9)+273.15)[0] + srk.hrv((T-32)*(5/9)+273.15,P*6894.76,ptn.tc,ptn.pc,ptn.acen))/mw["ptn"]/1055.05585262*453.59237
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

# --------------------------------------------------------
#        Qdot Solver
# --------------------------------------------------------

# Enter the number of streams in your system, as a number (ex: 3)
# For "mdot" array, each row is a stream, and the columns represent components. If a component is absent from a stream, put 0.
    # The order of the components in the columns is the same order as the "Components" array
# Temperature in F of each stream. Keep the same order of streams as the rows in "Components" array. If row 1 corresponds to stream 60, and
    # row two corresponds to stream 61, then your first value for T in the array should be for stream 60. 
# Pressure in psia of each stream. Keep the same order as the temperature array.
# For "v_stream", enter 1 for an "out" stream, and -1 for "in." Same order as before. 
# For "Phase_array", enter the phases of the components as a string (ex: 'vapor'). Same order as before. 


Streams     = 3 
Components  = np.array(['water','ethanol','pentane']) 
mdot        = np.array([[100,0,0],   
                        [70,0,0],    
                        [30,0,0]])
T_array     = np.array([77,77,77])   
P_array     = np.array([14.7,14.7,14.7])    
v_stream    = np.array([-1,1,1]) 
Phase_array = np.array(['liquid','liquid','liquid'])

hij_array = np.zeros([Streams,len(Components)])
for i in range(Streams):
    for j in range(len(Components)):
        hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])

print(hij_array)

Qdot = 0
for i in range(Streams):
    for j in range(len(Components)):
        Qdot += v_stream[i]*mdot[i][j]*hij_array[i][j]

print(f'Qdot = {Qdot:.2f} BTU/hr')

# --------------------------------------------------------
#        T Solver (given Qdot)
# --------------------------------------------------------

# Enter the number of streams in your system, as a number (ex: 3)
# For "mdot" array, each row is a stream, and the columns represent components. If a component is absent from a stream, put 0.
    # The order of the components in the columns is the same order as the "Components" array
# Pressure in psia of each stream. Keep the same order as the temperature array.
# For "v_stream", enter 1 for an "out" stream, and -1 for "in." Same order as before. 
# For "Phase_array", enter the phases of the components as a string (ex: 'vapor'). Same order as before.
# For Qdot, enter the Q for the process unit in BTU/hr. If adiabatic, enter 0. 

Streams       = 3
Components    = np.array(['water','ethanol','pentane'])
mdot          = np.array([[100,0,0],
                        [70,0,0],
                        [30,0,0]])
P_array       = np.array([14.7,14.7,14.7])
v_stream      = np.array([-1,1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','liquid','liquid'])
Qdot          = 599

# Edit the "T_Known_array" with the temperature you know, if F. Keep the same order as before. Move "T_unknown"
    # to the correct position in the array so it corresponds with the stream with the unknown temperature. 

def f(T_unknown):

    T_Known_array = np.array([77,77,T_unknown[0]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_Known_array[i],P_array[i],Components[j],Phase_array[i])

    
    eq = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq = eq + v_stream[i]*mdot[i][j]*hij_array[i][j]
    return(eq)

T_unknown_guess = 79

ans = root(f,T_unknown_guess)
T_unknown = ans.x[0]
print(f'Residual for root is {ans.fun:.3e}')
print(f'T_unknown = {T_unknown:.0f} °F')


# --------------------------------------------------------
#        Energy and Mass Balance Solver
# --------------------------------------------------------

Streams       = 3
Components    = np.array(['water','ethanol','pentane'])
T_array       = np.array([77,77,97])   
P_array       = np.array([14.7,14.7,14.7])
v_stream      = np.array([-1,1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','liquid','liquid'])
Qdot          = 599

def f(unknowns):

    m1,m3 = unknowns
    
    mdot_Known_array = np.array([[m1,0,0],
                                 [70,0,0],
                                 [m3,0,0]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])

    # This loop iterates and updates 0 in "eq1 = 0 - Qdot" until it find the mass that makes the Qdot it found minus Qdot of system equal 0
    eq1 = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq1 = eq1 + v_stream[i]*mdot_Known_array[i][j]*hij_array[i][j]
    
    eq2 = 70 - m1 + m3
    
    return([eq1,eq2])

unknowns_guess = (79,20)

ans = root(f,unknowns_guess)
unknowns = ans.x

for i in (ans.fun):
    print(f'Residual for root is {i:.3e}')
for i in (ans.x):
    print(f'unknowns = {i:.3f} lbm/hr')