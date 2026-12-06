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
    minval = (min(d, key=d.get))    
    final*=int(minval)
    d.pop(minval)
    
print(final)
