#1.
# def length(a):
#     return len(a)

# a=[10,20,30,40]

# print(length(a))

#2.
# def func(a):
#     for i in range(len(a)):
#         print(a[i],end=" ")

# a=list()
# n=int(input("enter the no of elements to be entered:"))
# print("\n")
# for i in range(n):
#     ele=int(input(f"enter the {i+1} no"))
#     a.append(ele)
# func(a)

#3.
def currency_conversion(amount):
    return amount*93.76

amount=float(input("enter the amount in us dollar"))
inr_amt=currency_conversion(amount)
print(f"the amount in rupees are {inr_amt}")