
n, m = map(int, input().split())
cnt1=0
cnt2=0
cnt3=0
for i in range(1,n+1):
    if n%i==0:
        cnt1=i
    for j in range(1,m+1):
        if m%j==0:
            cnt2=j
        if cnt1==cnt2:
            cnt3=cnt1
print(cnt3)

                