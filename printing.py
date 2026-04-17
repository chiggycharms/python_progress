def pat1(x):
    for i in range (x):
        for j in range (x):
            print('*',end=' ')
        print('\n')
def pat2(x):
    for i in range(1,x+1):
        for j in range(0,i):
            print('*',end=' ')
        print('\n')
def pat3(x):
    for i in range(1,x+1):
        for j in range(0,i):
            print(j+1,end=' ')
        print('\n')
x=int(input("Enter  a number: "))
pat3(x)