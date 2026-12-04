Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:/Users/keryn/OneDrive/Documents/UP/Industrial Engineering/BOZ780-Operations Research/Project/taillard_instances/lastchance.py
Instance ta001.txt: 20 jobs × 5 machines
  Processing-time range : [1, 99]
  Total work            : 5153
  LB on makespan        : 1121

============================================================
PAYOFF TABLE
============================================================
Traceback (most recent call last):
  File "C:/Users/keryn/OneDrive/Documents/UP/Industrial Engineering/BOZ780-Operations Research/Project/taillard_instances/lastchance.py", line 150, in <module>
    prob, x, C, z1, z2 = solve_pfsp(n, m, p, "min_z1", z1, timeLimit=TIME_LIMIT)
NameError: name 'z1' is not defined

= RESTART: C:/Users/keryn/OneDrive/Documents/UP/Industrial Engineering/BOZ780-Operations Research/Project/taillard_instances/lastchance.py
Instance ta001.txt: 20 jobs × 5 machines
  Processing-time range : [1, 99]
  Total work            : 5153
  LB on makespan        : 1121

============================================================
PAYOFF TABLE
============================================================
Step 1 – min z1 (makespan)               = 1278
Step 2 – min z2 | z1 = z1_min            = 15172
Step 3 – min z2 (total flow time)        = 14197
Step 4 – min z1 | z2 = z2_min            = 1250

Payoff table:
         z1 (makespan)  z2 (flow time)
min z1           1278           15172
min z2           1250           14197

Ideal : z1* = 1278,  z2* = 14197
Nadir : z1  = 1250,  z2  = 15172

============================================================
WEIGHTED SUM
============================================================
w1=0.00  w2=1.00  →  z1=  1377   z2= 14215
w1=0.10  w2=0.90  →  z1=  1290   z2= 15237

= RESTART: C:/Users/keryn/OneDrive/Documents/UP/Industrial Engineering/BOZ780-Operations Research/Project/taillard_instances/lastchance.py
Instance ta001.txt: 20 jobs × 5 machines
  Processing-time range : [1, 99]
  Total work            : 5153
  LB on makespan        : 1121

============================================================
PAYOFF TABLE
============================================================
Step 1 – min z1 (makespan)               = 1283
Step 2 – min z2 | z1 = z1_min            = 14083
Step 3 – min z2 (total flow time)        = 14197
Step 4 – min z1 | z2 = z2_min            = 1250

Payoff table:
         z1 (makespan)  z2 (flow time)
min z1           1283           14083
min z2           1250           14197

Ideal : z1* = 1283,  z2* = 14197
Nadir : z1  = 1250,  z2  = 14083

============================================================
EPSILON-CONSTRAINT
============================================================
delta_eps = -5.70
ε = 14197.00  →  z1 =   1250   z2 =  14197
ε = 14191.30  →  z1 =   1250   z2 =  14191
ε = 14185.60  →  z1 =   1250   z2 =  14186
ε = 14179.90  →  z1 =   1250   z2 =  14180
ε = 14174.20  →  z1 =   1250   z2 =  14174
ε = 14168.50  →  z1 =   1250   z2 =  14168
ε = 14162.80  →  z1 =   1250   z2 =  14163
ε = 14157.10  →  z1 =   1278   z2 =  14108
ε = 14151.40  →  z1 =   1250   z2 =  14151
ε = 14145.70  →  z1 =   1250   z2 =  14146
ε = 14140.00  →  z1 =   1250   z2 =  14140
ε = 14134.30  →  z1 =   1250   z2 =  14134
ε = 14128.60  →  z1 =   1250   z2 =  14129
ε = 14122.90  →  z1 =   1250   z2 =  14123
ε = 14117.20  →  z1 =   1250   z2 =  14117
ε = 14111.50  →  z1 =   1250   z2 =  14112
ε = 14105.80  →  z1 =   1250   z2 =  14106
ε = 14100.10  →  z1 =   1251   z2 =  14100
ε = 14094.40  →  z1 =   1251   z2 =  14094
ε = 14088.70  →  z1 =   1251   z2 =  14089
ε = 14083.00  →  z1 =   1251   z2 =  14083

============================================================
AUGMECON
============================================================
delta2 = -5.70   |grid| = 21
ε=14197.00  z1=  1377  z2= 14154  s2=43.0000  jump=0
ε=14191.30  z1=  1307  z2= 14184  s2= 7.3000  jump=0
ε=14185.60  z1=  1297  z2= 13411  s2=774.4000  jump=0
ε=14179.90  z1=  1297  z2= 13411  s2=768.7000  jump=0
ε=14174.20  z1=  1297  z2= 13411  s2=763.0000  jump=0
ε=14168.50  z1=  1297  z2= 13411  s2=757.3000  jump=0
ε=14162.80  z1=  1297  z2= 13411  s2=751.6000  jump=0
ε=14157.10  z1=  1297  z2= 13411  s2=745.9000  jump=0
ε=14151.40  z1=  1297  z2= 13411  s2=740.2000  jump=0
ε=14145.70  z1=  1297  z2= 13411  s2=734.5000  jump=0
ε=14140.00  z1=  1297  z2= 13411  s2=728.8000  jump=0
ε=14134.30  z1=  1297  z2= 13411  s2=723.1000  jump=0
ε=14128.60  z1=  1297  z2= 13411  s2=717.4000  jump=0
ε=14122.90  z1=  1297  z2= 13411  s2=711.7000  jump=0
ε=14117.20  z1=  1297  z2= 13411  s2=706.0000  jump=0
ε=14111.50  z1=  1297  z2= 13411  s2=700.3000  jump=0
ε=14105.80  z1=  1297  z2= 13411  s2=694.6000  jump=0
ε=14100.10  z1=  1297  z2= 13411  s2=688.9000  jump=0
ε=14094.40  z1=  1297  z2= 13411  s2=683.2000  jump=0
ε=14088.70  z1=  1297  z2= 13411  s2=677.5000  jump=0
ε=14083.00  z1=  1297  z2= 13411  s2=671.8000  jump=0

Non-dominated solutions:
   z1    z2
1250 14106
1251 14083
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
1297 13411
