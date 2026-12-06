with open("Day 2/day2.txt") as f:
    my_input = f.read()

roygbv = ['r','o','y','g','b','v']

instructions=[x for x in my_input]

i=0

while instructions:
    skip=0
    if len(instructions) > 1:
        if instructions[0] == instructions[1]:
            skip=1    
    i+=1
    k=roygbv.pop(0)
    roygbv.append(k)
    if instructions[0]==roygbv[0]:
        instructions.pop(0)
    if skip==1:
        i+=6
        instructions.pop(0)
print(i)