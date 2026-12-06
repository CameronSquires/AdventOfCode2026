with open("Day1/text.txt") as f:
    nums = f.read().splitlines()
        
d = {}
final=1
for y in nums:
    if y in d:
        d[y]+=1
    else:
        d[y]=0

for x in range(3):
    maxval = (max(d, key=d.get))    
    final*=int(maxval)
    d.pop(maxval)

    
print(final)
