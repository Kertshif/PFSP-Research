import os

# The seeds provided in the text file
seeds = {
    # 20x5 (ta001 - ta010)
    1: 873654221, 2: 379008056, 3: 1866992158, 4: 216771124, 5: 1692410118,
    6: 1586413858, 7: 1709848457, 8: 1910566864, 9: 2082998447, 10: 1460214632,
    # 20x10 (ta011 - ta020)
    11: 587595453, 12: 1401007982, 13: 873136276, 14: 268827376, 15: 1634173168,
    16: 691823909, 17: 73807235, 18: 1273398721, 19: 2065119309, 20: 1672900551,
    # 20x20 (ta021 - ta030)
    21: 479340445, 22: 268827376, 23: 1958948863, 24: 918272953, 25: 555010963,
    26: 2010851491, 27: 1519833303, 28: 1748670931, 29: 1923497586, 30: 1829909967,
    # 50x5 (ta031 - ta040)
    31: 1328042058, 32: 200382020, 33: 496319842, 34: 1203030903, 35: 1730708564,
    36: 450926852, 37: 1303135678, 38: 1273398721, 39: 587288402, 40: 248421594,
    # 50x10 (ta041 - ta050)
    41: 1958948863, 42: 575633267, 43: 655816003, 44: 1977864101, 45: 93805469,
    46: 1803345551, 47: 49612559, 48: 1899802599, 49: 2013025619, 50: 578962478,
    # 50x20 (ta051 - ta060)
    51: 1539989115, 52: 691823909, 53: 655816003, 54: 1315102446, 55: 1949668355,
    56: 1923497586, 57: 1805594913, 58: 1861070898, 59: 715643788, 60: 464843328,
    # 100x5 (ta061 - ta070) 
    61: 896678084, 62: 1179439976, 63: 1122278347, 64: 416756875, 65: 267829958,
    66: 1835213917, 67: 1328833962, 68: 1418570761, 69: 161033112, 70: 304212574,
    # 100x10 (ta071 - ta080)
    71: 1539989115, 72: 655816003, 73: 960914243, 74: 1915696806, 75: 2013025619,
    76: 1168140026, 77: 1923497586, 78: 167698528, 79: 1528387973, 80: 993794175,
    # 100x20 (ta081 - ta090)
    81: 450926852, 82: 1462772409, 83: 1021685265, 84: 83696007, 85: 508154254,
    86: 1861070898, 87: 26482542, 88: 444956424, 89: 2115448041, 90: 118254244,
    # 200x10 (ta091 - ta100)  
    91: 471503978, 92: 1215892992, 93: 135346136, 94: 1602504050, 95: 160037322,
    96: 551454346, 97: 519485142, 98: 383947510, 99: 1968171878, 100: 540872513,
    # 200x20 (ta101 - ta110)  
    101: 2013025619, 102: 475051709, 103: 914834335, 104: 810642687, 105: 1019331795,
    106: 2056065863, 107: 1342855162, 108: 1325809384, 109: 1988803007, 110: 765656702,
}

# The specific sizes for your 100 instances (10 groups of 10)
sizes = {
    **{i: (20, 5)  for i in range(1, 10)},
    **{i: (20, 10)  for i in range(11, 21)},
    **{i: (20, 20)  for i in range(21, 31)},
    **{i: (50, 5)   for i in range(31, 41)},   
    **{i: (50, 10)  for i in range(41, 51)},
    **{i: (50, 20)  for i in range(51, 61)},
    **{i: (100, 5)  for i in range(61, 71)},   
    **{i: (100, 10) for i in range(71, 81)},
    **{i: (100, 20) for i in range(81, 91)},
    **{i: (200, 10) for i in range(91, 101)},  
    **{i: (200, 20) for i in range(101, 111)}, 
}

def unif(seed):
    """Generates a random number between 1 and 99 using the Park-Miller method."""
    m = 2147483647
    a = 16807
    b = 127773
    c = 2836
    
    k = seed // b
    seed = a * (seed % b) - k * c
    if seed < 0:
        seed += m
    
    value_0_1 = seed / m
    return seed, 1 + int(value_0_1 * 99)

# Create a folder to store the files
os.makedirs("taillard_instances", exist_ok=True)

for ta_num, (n, m) in sizes.items():
    seed = seeds[ta_num]
    matrix = []
    
    # Generate the times (machines loop outer, jobs loop inner as per C code)
    for i in range(m):
        row = []
        for j in range(n):
            seed, val = unif(seed)
            row.append(val)
        matrix.append(row)
        
    # Transpose the matrix so it is Jobs x Machines (standard format)
    jobs_machines = [[matrix[i][j] for i in range(m)] for j in range(n)]
    
    # Write to file
    filename = f"taillard_instances/ta{ta_num:03d}.txt"
    with open(filename, "w") as f:
        f.write(f"{n} {m}\n")
        for job in jobs_machines:
            f.write(" ".join(map(str, job)) + "\n")
            
    print(f"Generated {filename}")

print(f"\n✅ Generated {len(sizes)} instances across {len(set(sizes.values()))} size groups.")
