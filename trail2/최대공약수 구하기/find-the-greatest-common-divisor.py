
n, m = map(int, input().split())
def print_max(n,m):
    gcd=0
    
    for i in range(min(n,m), 0,-1):

        if n%i==0 and m%i==0:
            gcd=i
            break
    print(gcd)

print_max(n,m)


                