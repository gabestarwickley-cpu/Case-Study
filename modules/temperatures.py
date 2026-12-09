import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.boilerplate import *
from modules.boilerplate import np
from modules.dictionaries import streams

stream_temps = []
for i in streams:
    stream_temps.append(None)
stream_temps.append(None)

print(stream_temps, "in F")

stream_temps[2]   = 100
stream_temps[4]   = 145
stream_temps[7]   = 230
stream_temps[9]   = 320
stream_temps[23]  = 145
stream_temps[26]  = 85
stream_temps[27]  = 105
stream_temps[28]  = 100
stream_temps[29]  = 60
stream_temps[30]  = 85
stream_temps[31]  = 85
stream_temps[34]  = 90
stream_temps[37]  = 290
stream_temps[41]  = 100
stream_temps[42]  = 100
stream_temps[43]  = 260
stream_temps[48]  = 305
stream_temps[53]  = 165
stream_temps[54]  = 165
stream_temps[57]  = 208
stream_temps[61]  = 100
stream_temps[62]  = 190
stream_temps[65]  = 190
stream_temps[71]  = 250
stream_temps[72]  = 250
stream_temps[74]  = 217
stream_temps[79]  = 140
stream_temps[80]  = 151
stream_temps[82]  = 210
stream_temps[87]  = 234.43
stream_temps[88]  = 234.43
stream_temps[91]  = 100
stream_temps[92]  = 220
stream_temps[95]  = 249.13
stream_temps[98]  = 249.13
stream_temps[99]  = 249.13
stream_temps[105] = 85
stream_temps[106] = 85
stream_temps[107] = 60
stream_temps[108] = 85
stream_temps[114] = 95