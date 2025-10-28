import sys
import time 
import random  
from colorama import init , Fore 

init(autoreset=True)

colors=[ Fore.LIGHTGREEN_EX]

print(Fore.LIGHTCYAN_EX + "please enter TB or GB for the advertised unit" )
unit = input('>')

# Calculate the amount that the advertised capacity lies:
if unit == 'TB' or unit == 'tb':
    discrepancy = 1000000000000 / 1024**4
elif unit == 'GB' or unit == 'gb':
    discrepancy = 1000000000 / 1024**3

print(Fore.LIGHTCYAN_EX + 'Enter the advertised capacity:')
advertised_capacity = input('>')
advertised_capacity = float(advertised_capacity)

# Calculate the real capacity, round it to the nearest hundredths,
# and convert it to a string so it can be concatenated:

real_capacity = str(round(advertised_capacity * discrepancy, 2))

real_capacity=("the real capacity is " + real_capacity + "" + unit ) 
for char in real_capacity: 
    sys.stdout.write(random.choice(colors) + char) 
    sys.stdout.flush()
    time.sleep(0.04)
