def product(tup):
    product=1
    for num in tup:
        product*=num
    return product
tup1=(1,4,5,9,8,2)
tup2=(9,7,6,3,5,1)
print("product of tup1",product(tup1))
print("product of tup2",product(tup2))