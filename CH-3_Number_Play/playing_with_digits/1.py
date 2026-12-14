"""
_______________________________________________________________________
Playing with Digit
________________________________________________________________________
Find out how many numbers have two digits three digits four digits and five digits numbers 
"""
# test_demo = [1,2,3,4,5,6,7,8,9,10,11,12,13,100,200,300,9999,1999,11234,123456,123456,123456,123456,123456,123456,12345678]


digit_store = []
for i in list(range(1,100001)):
    b = str(i)
    len_digits = len(b)

    if len_digits == 6:
        break

    digit_store.append(len_digits)



store = []
for x in digit_store:
    d = digit_store.count(x)
    store.append(d)

y = 0
data = ["1 Digit Numbers","2 Digit Numbers","3 Digit Numbers","4 Digit Numbers","5 Digit Numbers"]
for i in list(dict.fromkeys(store)):
    print(f"{i}: {data[y]}")
    y+=1


    