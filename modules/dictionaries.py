from .boilerplate import *
from .boilerplate import np

#List of dictionaries used
flowrates = {}
cp = {}
hf = {}
mw = {}
hf_phases = {}
wf = {}

#Master streams and components lists
#Water (H2O) referred to as "W"
#call this with streams or comp
#Change these lists to update the solver automatically.
stream_count = 114
Tref_K = 298.15 # K
streams = np.arange(1, stream_count + 1, 1)
phases = ["solid", "liquid", "vapor"]
comp = [
    "w",
    "starch",
    "maltose",
    "oligomers",
    "glucose",
    "ethanol",
    "solids",
    "yeast",
    "FA",
    "nutrients",
    "pentane",
    "CO2",
    "CO",
    "C",
    "N2",
    "O2",
    "SO2",
    "S"
]

#Setting a master dictionary of flowrates
#The component flow rate will NOT have real values before being assigned!
#Call this with flowrates[stream number][component name]
#Assign here with flowrates[stream number][component name] = value
flowrates = {}
for number in streams:
    flowrates[number] = {}
    for component in comp:
        flowrates[number][component] = None
print(flowrates)

wf = {}
for number in streams:
    flowrates[number] = {}
    for component in comp:
        flowrates[number][component] = None

def unknown_flowrates():
    """
    Listing unknown streams
    Call this with unknown_flowrates
    Do not assign to here. It will self update.
    """

    sol = []
    for number in streams:
        for component in comp:
            if flowrates[number][component] is None:
                sol.append((number, component))
    return sol, len(sol)

print(unknown_flowrates())

#Material Values
#The component will NOT have real values before being assigned!
#Call this with cp[component name][phase]
#Assign here with cp[component name] = [coefs]
#[Coefs] = a, b, c, d, e, for [component name]
cp = {}
for component in comp:
    cp[component] = {}
    for phase in phases:
        cp[component][phase] = [None, None, None, None, None,]
print(cp["w"])

#Material heats of formation at STP
#The component will NOT have real values before being assigned!
#Call this with hf[component name][phase]
#Assign here with hf[component name] = value
hf = {}
for component in comp:
    hf[component] = {}
    for phase in phases:
        hf[component][phase] = None

# Units are g/mol
mw = {
     "etl": 46.0684,
     "wtr": 18.0153,
     "ptn": 72.1488,
     }

hf_phases = {
     "etl_l": -277.63/mw["etl"]*0.94781712*453.59237,
     "wtr_l": -285.84/mw["wtr"]*0.94781712*453.59237,
     "ptn_l": -173.00/mw["ptn"]*0.94781712*453.59237,
     "etl_v": -235.31/mw["etl"]*0.94781712*453.59237,
     "wtr_v": -241.83/mw["wtr"]*0.94781712*453.59237,
     "ptn_v": -146.40/mw["ptn"]*0.94781712*453.59237,
     }

def classify(stream):
    A = component in comp
    X = flowrates[stream][A]
    sys1_unknowns = [0]
    sys1_unknowns.append(stream)
    if X == None:
        sys1_unknowns[X] = "unknown"
    return sys1_unknowns

#Master system solver
def solve_flowrates(flowrates, equations):
    """When system is fully specified, call this function to solve for every single mass flow rate"""
    unknowns = len(unknown_flowrates)
    lequations = len(equations)

    # INITIALIZE MATRICES
    matrix_equations = np.zeros((lequations, unknowns))
    vector_solutions = np.zeros(lequations)
    rank = rank(matrix_equations)

    # CONSTRUCT MATRICES
    for i in range(lequations):
        coefs, sol = equations[i]
        vector_solutions[i] = sol
        for s, c in coefs:
            a = coefs[(s, c)]
            if flowrates[s][c] is None:
                j = unknown_flowrates.index((s, c))
                matrix_equations[i, j] = a
            else:
                vector_solutions[i] -= a * flowrates[s][c]

    # SOLVE
    x = np.linalg.solve(matrix_equations, vector_solutions)
    DOF = len(unknowns) - rank

    print("Unknowns:", len(unknowns))
    print("Independent equations:", rank)
    print("DOF:", DOF)

    if DOF > 0:
        print("Error: insufficient specifications")
        return False

    # UPDATE MASTER DICTIONARY
    for i in range(len(unknowns)):

        s, c = unknowns[i]
        flowrates[s][c] = x[i]

    print("Successfully solved!")
    return True

#Manually filling values
