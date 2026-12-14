n=int(input(""))
def fact_of_n(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact_of_n(n-1)
output=fact_of_n(n)
print(output)
    
