# applications of recursion:
#1.

def printele(a,i):
    if i==(len(a)):
         print()
         return
    else:
         print(a[i],end=" ")
         return printele(a,i+1)
    

a=list(map(str,input("enter the cities:").split()))

printele(a,0)

print(len(a))