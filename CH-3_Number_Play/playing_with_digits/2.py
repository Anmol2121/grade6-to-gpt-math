"""
Digit SUM 14
ex: 68 = 6 + 8 = 14 , 176 = 1 + 7 + 6 = 14

Q1. Write other numbers whose digits add up to 14

Q2. What is the smallest number whose digit sum is 14?

"""

import random


store = []
for x in range(1,1000):
    random_data = [random.randint(1,9) for _ in range(1,100)]
    
    sum_data = random_data[0] + random_data[1] + random_data[2]

    if random_data[0] == random_data[1]:
        random_data.pop()
        random_data.pop()

    elif sum_data == 14:
        
        print(f"{random_data[0]} + {random_data[1]} + {random_data[2]} : {sum_data}")
        a = str(random_data[0])
        b = str(random_data[1])
        c = str(random_data[2])
        
        d = a + b + c
        e = int(d)
        store.append(e)
        

print(f"Min=> {min(store)}")  
print(f"Max=> {max(store)}")   