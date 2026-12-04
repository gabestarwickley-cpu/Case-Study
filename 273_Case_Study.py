# %%
import byutpl.properties.ethanol as etl
import byutpl.properties.water as wtr
import byutpl.properties.pentane as ptn
from scipy.integrate import quad 
import byutpl.eos.srk as srk
from scipy.optimize import root
import numpy as np
from pyXSteam.XSteam import XSteam
steam = XSteam(XSteam.UNIT_SYSTEM_FLS)

# %%
Tref_K = 298.15 # K

# %%
mw = { 
     "etl": 46.0684,
     "wtr": 18.0153,
     "ptn": 72.1488,
     }

# %%
# BTU/lbm at 77 F (25 C), (We are at all kinds of pressures, but we've always just used these values...)

hf = { 
     "etl_l": -277.63/mw["etl"]*0.94781712*453.59237,
     "wtr_l": -285.84/mw["wtr"]*0.94781712*453.59237,
     "ptn_l": -173.00/mw["ptn"]*0.94781712*453.59237,
     "etl_v": -235.31/mw["etl"]*0.94781712*453.59237,
     "wtr_v": -241.83/mw["wtr"]*0.94781712*453.59237,
     "ptn_v": -146.40/mw["ptn"]*0.94781712*453.59237,
     }

# %%
m1s  = mdot1_corn
m2s  = mdot1_corn
m2w  = mdot_water_MT
#m3w
m4s  = mdot1_corn
T4 = 145
#m4w
#T5
#m5w
m7w = m4w
m7s  = mdot1_corn
T7 = 230
#T8
#m9w
T9 = 320
m9s  = mdot1_corn
m10w = m9w
m10s = mdot1_corn
T10 = 320
#m11w
#T11
#T12
m12s = mdot1_corn
#m12w
P13 = P_FT2
T13 = 145
P23 = P_FT2
m23s = mdot1_corn
T23 = 145
#T87
#T88
#T95
#T98
#T99
#y87e
x88e = 0.9795

# %%
def hij(T,P,Species,Phase):
    '''
    - The function hij takes T (in F), P (in psia) species name (as a string, ex: 'ethanol'), and phase (as a string, ex: 'liquid') as arguments 
    (in that order). If the substance is a liquid, the pressure you enter won't matter, put in whatever. 
    - It returns the enthalpy for the specified component in BTU/lbm.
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

    elif Species == 'solids':
       
        return 0.25 * (T - ((Tref_K - 273.15)*(9/5) + 32))

# %%
# Enter the number of streams in your system, as a number (ex: 3)
# Do not change the "Components" array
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

# %%
Qdot = 0
for i in range(Streams):
    for j in range(len(Components)):
        Qdot += v_stream[i]*mdot[i][j]*hij_array[i][j]

print(f'Qdot = {Qdot:.2f} BTU/hr')

# %%
# Enter the number of streams in your system, as a number (ex: 3)
# Do not change the "Components" array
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

# %%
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

# %%
# Enter the number of streams in your system, as a number (ex: 3)
# Do not change the "Components" array
# Temperature in F of each stream. Keep the same order of streams as the rows in "Components" array. If row 1 corresponds to stream 60, and
    # row two corresponds to stream 61, then your first value for T in the array should be for stream 60. 
# Pressure in psia of each stream. Keep the same order as the temperature array.
# For "v_stream", enter 1 for an "out" stream, and -1 for "in." Same order as before. 
# For "Phase_array", enter the phases of the components as a string (ex: 'vapor'). Same order as before.
# For Qdot, enter the Q for the process unit in BTU/hr. If adiabatic, enter 0. 

Streams       = 3
Components    = np.array(['water','ethanol','pentane'])
T_array       = np.array([77,77,97])   
P_array       = np.array([14.7,14.7,14.7])
v_stream      = np.array([-1,1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','liquid','liquid'])
Qdot          = 599

# %%
# Edit the "mdot_Known_array" with the flow rates you know, if lbm/hr. Keep the same order as before. Move
    # your unknown flowrates to the correct positions in the array so it corresponds with the stream and   
    # component with the unknown flowrate. 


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

# %%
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
            

# %%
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

# %%
def P_psia(P):
    '''
    Takes P in atm and converts it to psia
    '''
    return P*14.6959

P_psia(2)

# %%
def psig_to_psia(P):
    '''
    Takes pressure in psig and converts it to psia
    '''
    return P + 14.298

# %%
mdot1_corn = 95E6/2.85*56/341/24
acres = 95E6/2.85/214

print("Mass flowrate of corn added to system", mdot1_corn, "lbm/hr")
print("Acres of corn needed:", acres, "acres")

# %%
etl_product = 95E6/341/24/7.48052*1.0493

mdot_e_pure = 95E6*0.995/341/24/7.48052*1.0493*mw['etl'] # This is the same calculation as above, except I used the volume percent of 
                                                         # ethanol to get the amount of pure ethanol, and multiplied by its molecular weight
                                                         # 1.0493 is the liquid density of ethanol at 100˚F.

print("Molar flowrate of 199 proof ethanol:", etl_product, "lbmol/hr")
print("Mass flowrate of pure ethanol:", mdot_e_pure, "lbm/hr")

# %%
# In one bushel of corn:

gcpb = 9.30918 # gallons of corn per bushel

gwpb = 22.988 - gcpb # gallons of water needed per bushel of corn to get to 22.988 gallons of mash per bushel

Vdot_water_MT = mdot1_corn/56*gwpb # Volumetric flowrate (gal/hr) of water added to MT 

mdot_water_MT = Vdot_water_MT/7.48052*61.787 # Mass flowarte in lbm/hr (liquid density of water at 100˚F value came from DIPPR)

print('Mass flowrate of water entering MT:', mdot_water_MT, 'lbm/hr')

# %%
Liquid_density_etl_100F = 1.0493 # lbmol/ft3
mw_CO2 = 44.009 # lbm/lbmol
P_std = 1 # atm
T_std = 273.15*1.8 # R
R = 0.730241 # atm ft3/lbmol R

Vdot_etl_total = 9.5e6 * 0.995 # gal/yr

ndot_etl_total = Vdot_etl_total/341/24/7.48052*Liquid_density_etl_100F # lbmol/hr

ndot_CO2_total = ndot_etl_total # lbmol/hr

Vdot_CO2_standard = ndot_CO2_total*R*T_std/P_std # SCFM

print('Production rate of CO2:', ndot_CO2_total, 'lbmol/hr')
print('Production rate of CO2:', Vdot_CO2_standard, 'SCFM')
print('Production rate of CO2:', ndot_CO2_total*mw_CO2, 'lbm/hr')

# %%
# Assuming that the pressure of the reboiler is equal to the pressure of the Distillation Columns. 
# Assuming the liquid entering the Stripper reboiler is pure water
# Assuming the exiting vapor and liquid streams are in equilibrium - both saturated and both at the same temperature

# Here, we are using the P_bubble equation to approximate the temperature in the bottoms of the Stripper/Azeotrope Column. Because the  
#     liquid is approximately saturated, solving for T_bubble (the temperature at which the first bubbles will start to form in a saturated  
#     liquid) gives a good approximation of the actual temperature. Essentially, these are the boiling points of the specified mixtures at
#     their given compositions and pressures (for the stripper, we are assuming there is no mixture, just water). 

# To be in VLE, we assume that the outlet liquid and vapor streams are at the same temperature and pressure. If the liquid exiting the
#     reboiler is approximately saturated, then the vapor leaving the reboiler is too (under our assumptions; think of the tie line on 
#     a Pxy graph; if you are on the P_bubble line, the tie line takes you onto the P_dew line (associated with y value)). Raoult's law 
#     has the assumption baked into it that the liquid and vapor streams ARE saturated. 

# Solving this equation and finding y for the liquid inlet to reboiler does NOT give y for the exiting vapor stream. It DOES if I'm solving 
#     with the exiting liquid parameters (exit pressure, liquid mole fraction). Instead, it gives the vapor composition there would be when
#     bubbles begin to form. However, that calculation is not possible here because we don't klnow the composition of the reboiler inlet
#     stream. So solving for its T and theoretical y vapor mole fraction is not possible yet. That's why we solved for the T of the stream
#     exiting the reboiler in the azeotrope system; we were given the liquid mole fraction of ethanol, meaning it is solvable, and because
#     we're gealing with the satured OUTLET liquid stream, the vapor mole fraction found IS the vapor mole fraction in the vapor exit stream


# Knowns:
x_e  = 0.9795
x_w  = 1 - 0.9795
P_az = 3.3 # atm
P_s  = 2.0 # atm

# Solving for T87 and T88 (T87 = T88, VLE assumption), the outlet streams from the reboiler in azeotrope system, as well as y87e

def f(a):
    T88,y87e = a

    # Raoult's Law for ethanol
    eq1 = x_e*psat(T88,'ethanol') - y87e*P_psia(P_az)
    # Raoult's Law for water
    eq2 = x_w*psat(T88,'water') - (1-y87e)*P_psia(P_az) # 1-y_e replaces water vapor mole fraction

    return ([eq1,eq2])

a_guess = (200,0.5)

ans = root(f,a_guess)
T88,y87e = ans.x
T87 = T88

# Solving for T in stripper system

T95 = steam.tsat_p(P_psia(2))
T98 = steam.tsat_p(P_psia(2))
T99 = steam.tsat_p(P_psia(2))


print('For the Azeotrope bottoms:')
print('  Vapor mole fraction of ethanol:',y87e)
print('  Vapor mole fraction of water:',1-y87e)
print('  Temperature of bottoms:',T88,'˚F')
print('For the Stripper bottoms:')
print('  Temperature of bottoms:',T95,'˚F')

# %%
# Assuming the temperature of the mash remains the same before and after the cooking tank
# Assuming the mash does not affect the saturation pressure of the water (essentially, the assumption is that we are dealing with pure water


# To find the minimum pressure that the cooking tank operates at, I need to find the lowest pressure that still keeps all water in the
#     liquid phase. 

P_CT_min = steam.psat_t(T9)

print('Minimum pressure of cooking tank:',P_CT_min,'psia')

# %%
# Assuming the two exit streams of both flash tanks are in VLE (same temperature and both saturated)
# Assuming the two exit streams of the flash tank share the same pressure that the flash tank operates at
# Assuming the mash does not affect the saturation pressure of the water (essentially, the assumption is that we are dealing with pure water

# Finding the pressure that flash tank 2 operates at. 

P_FT2 = steam.psat_t(T23)

print('Pressure of Flash Tank 2:',P_FT2,'psia')

# %%
# Assuming the heat capacity of the solids is the same as the heat capacity of the grains (this is baked into the hij function)
# Assuming no solids turn into vapor when flashed
# Assuming the mash does not affect the saturation pressure of the water (essentially, the assumption is that we are dealing with pure water

# This process involved using assumptions about saturation and VLE to determine certain temperatures and pressures. With those temperatures
#     and pressures, a mass balance combined with an energy balance could be used to solve for flowrates after points of live steam
#     injection and and flash tanks. No Raoult's Law was used because only one component, water, was dealt with.

# %%
# Finding the temperature (T3) of saturated stream being added to pre-cook vessel

P3 = psig_to_psia(15)

T3 = steam.tsat_p(P3)

print('T3:',T3,'˚F')

# %%
# Finding flowrate of water from live stream (stream 3)
# Assuming the pre-cook vessel operates adiabatically
# Assuming the heat capacity of the solids is the same as the heat capacity of the grains

Streams       = 3
Components    = np.array(['water','solids'])
T_array       = np.array([100,T3,145])   
P_array       = np.array([14.7,P3,14.7])
v_stream      = np.array([-1,-1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','vapor','liquid'])
Qdot          = 0

def f(unknowns):

    m3w,m4w = unknowns
    
    mdot_Known_array = np.array([[m2w,m2s],
                                 [m3w,0],
                                 [m4w,m4s]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])
    
    eq1 = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq1 = eq1 + v_stream[i]*mdot_Known_array[i][j]*hij_array[i][j]
    
    eq2 = m2s + m2w + m3w - m4s - m4w
    
    return([eq1,eq2])

unknowns_guess = (200000,200000)

ans = root(f,unknowns_guess)
m3w,m4w = ans.x


for i in (ans.fun):
    print(f'Residual for root is {i:.3e}')
print(f'm3w = {m3w:.3f} lbm/hr')
print(f'm4w = {m4w:.3f} lbm/hr')

# %%
# Finding the temperature (T8) of saturated stream being added to heating vessel

P8 = psig_to_psia(170)

T8 = steam.tsat_p(P8)

print('T8:',T8,'˚F')

# %%
# Finding flowrate of water from live stream (m8w)
# Assuming the heating vessel operates adiabatically

Streams       = 3
Components    = np.array(['water','solids'])
T_array       = np.array([230,T8,320])   
P_array       = np.array([14.7,P8,14.7])
v_stream      = np.array([-1,-1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','vapor','liquid'])
Qdot          = 0

def f(unknowns):

    m8w,m9w = unknowns
    
    mdot_Known_array = np.array([[m7w,m7s],
                                 [m8w,0],
                                 [m9w,m9s]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])
    
    eq1 = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq1 = eq1 + v_stream[i]*mdot_Known_array[i][j]*hij_array[i][j]
    
    eq2 = m7s + m7w + m8w - m9s - m9w
    
    return([eq1,eq2])

unknowns_guess = (200000,200000)

ans = root(f,unknowns_guess)
m8w,m9w = ans.x


for i in (ans.fun):
    print(f'Residual for root is {i:.3e}')
print(f'm8w = {m8w:.3f} lbm/hr')
print(f'm9w = {m9w:.3f} lbm/hr')

# %%
# Finding T11 and T12 (the exits streams to flash tank 1)
# Assuming the two exit streams of both flash tanks are in VLE (same temperature and both saturated)
# Assuming the two exit streams of the flash tank share the same pressure that the flash tank operates at

T11 = steam.tsat_p(psig_to_psia(15))
T12 = T11

print('T11 and T12:',T11,'˚F')

# %%
# Finding the mass flowrate of water out flash tank 1 (m11w,m12w)
# Assuming flash tank 1 operates adiabatically

# Knowns:
   # m10s
   # m10w
   # m12s
   # P10,P11,P12
   # T10,T11,T12

Streams       = 3
Components    = np.array(['water','solids'])
T_array       = np.array([T10,T11,T12])   
P_array       = np.array([14.7,psig_to_psia(15),14.7])
v_stream      = np.array([-1,1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','vapor','liquid'])
Qdot          = 0

def f(unknowns):

    m11w,m12w = unknowns
    
    mdot_Known_array = np.array([[m10w,m10s],
                                 [m11w,0],
                                 [m12w,m12s]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])
    
    eq1 = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq1 = eq1 + v_stream[i]*mdot_Known_array[i][j]*hij_array[i][j]
    
    eq2 = m10s + m10w - m11w - m12s - m12w
    
    return([eq1,eq2])

unknowns_guess = (200000,200000)

ans = root(f,unknowns_guess)
m11w,m12w = ans.x


for i in (ans.fun):
    print(f'Residual for root is {i:.3e}')
print(f'm11w = {m11w:.3f} lbm/hr')
print(f'm12w = {m12w:.3f} lbm/hr')

# %%
# Finding the mass flowrate of water out flash tank 2 (m13w,m23w)
# Assuming flash tank 2 operates adiabatically
# Assuming the two exiting streams of flash tank 2 are in VLE

Streams       = 3
Components    = np.array(['water','solids'])
T_array       = np.array([T12,T13,T23])   
P_array       = np.array([14.7,P13,14.7])
v_stream      = np.array([-1,1,1]) # 1 for out, -1 for in
Phase_array   = np.array(['liquid','vapor','liquid'])
Qdot          = 0

def f(unknowns):

    m13w,m23w = unknowns
    
    mdot_Known_array = np.array([[m12w,m12s],
                                 [m13w,0],
                                 [m23w,m23s]])

    hij_array = np.zeros([Streams,len(Components)])
    for i in range(Streams):
        for j in range(len(Components)):
            hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])
    
    eq1 = 0 - Qdot
    for i in range(Streams):
        for j in range(len(Components)):
            eq1 = eq1 + v_stream[i]*mdot_Known_array[i][j]*hij_array[i][j]
    
    eq2 = m12s + m12w - m13w - m23s - m23w
    
    return([eq1,eq2])

unknowns_guess = (200000,200000)

ans = root(f,unknowns_guess)
m13w,m23w = ans.x


for i in (ans.fun):
    print(f'Residual for root is {i:.3e}')
print(f'm13w = {m13w:.3f} lbm/hr')
print(f'm23w = {m23w:.3f} lbm/hr')

# %%
print(f'Final answers for Question 10:')
print(f'   Mass flowrate of vapor exiting the first flash tank: {m11w:.3f} lbm/hr')
print(f'   Mass flowrate of vapor exiting the second flash tank: {m13w:.3f} lbm/hr')

# %%
# Same assumptions above about the heat capacity of the solids, etc. apply here.

# Prior to the cooker, 15 psig steam enters the system at two places. The vapor stream exiting the top of
# the first flash after the cooker is 15 psig steam. What fraction of 15 psig steam is required by the
# process before the cooker can be supplied by the line exiting the flash?

# Of all the 15 psig steam needed at the two points before the cooker, what fraction could be supplied by reusing the steam that comes out 
# of the top of the first flash tank?

# %%
# The following is true because T11/T12 also had water at 15 psig and were saturated, so their temperatures will be equal.

T5 = T11

# %%
# Finding the mass flowrate of water entering heating vessel 1 (m5w)
# Assuming heating vessel 1 operates adiabatically

# This was done by first solving for the amount of heat (Qdot_HV1) necessary to raise the temperature of the mash from 145˚F to 230˚F.
     # This Qdot value was then used to find how much water needed to condense to give that Q value, using the equation Qdot = mdot * hvap,w

hvap_T4 = 947.46 # BTU/lbm , this is the heat of vaporization of water at T4; value comes from DIPPR

Streams     = 2 
Components  = np.array(['water','solids',]) 
mdot        = np.array([[m4w,m4s],   
                        [m7w,m7s]])
T_array     = np.array([T4,T7])   
P_array     = np.array([14.7,14.7])    
v_stream    = np.array([-1,1]) 
Phase_array = np.array(['liquid','liquid'])

hij_array = np.zeros([Streams,len(Components)])
for i in range(Streams):
    for j in range(len(Components)):
        hij_array[i][j] = hij(T_array[i],P_array[i],Components[j],Phase_array[i])

Qdot_HV1 = 0
for i in range(Streams):
    for j in range(len(Components)):
        Qdot_HV1 += v_stream[i]*mdot[i][j]*hij_array[i][j]


m5w = Qdot_HV1/hvap_T4

print(f'Mass flowrate of water entering heating vessel 1: {m5w:.3f} lbm/hr')

# %%
# Finding the percent of steam that could be supplied from flash tank one 

mdot_water_15psig_streams = m3w + m5w

fraction_water_supplied = (m11w / mdot_water_15psig_streams) * 100

print(f'Percent of 15 psig steam that could be supplied from top of flash tank 1: {fraction_water_supplied:.3f}%')

