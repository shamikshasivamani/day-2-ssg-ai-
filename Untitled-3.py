n=int(input())
fibb=0
def fib(n):
    if n<=1:
        return n
    else:
        fibb=fib(n-1)+fib(n-2)
        return fibb

for i in range(n):
    print(fib(i),end=" ")

