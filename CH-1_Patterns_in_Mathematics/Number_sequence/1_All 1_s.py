
# Number Sequences:
#==========================================
# 1. All 1's

data = 1

for ind,i in enumerate(range(1,10+1)):
    a = i - i
    data = a + 1
    print(f"Index:   {ind+1}      =>      Value:  {data}")