menor15 = 0
mayor50 = 0
entre = 0
for i in range(100):
    n=int(input())
    if n<15: menor15+=1
    if n>50: mayor50+=1
    if 25 <= n <= 45: entre += 1
print(menor15,mayor50,entre)
