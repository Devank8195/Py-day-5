actualCost=float(input('please enter the actual product price: '))
saleAmount=float(input('please enter ths sale amount: '))
if(saleAmount>actualCost):
    amount=saleAmount-actualCost
    print('total profit is ',amount)
else:
    print('no profit')