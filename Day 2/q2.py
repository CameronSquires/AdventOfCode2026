with open("Day 2/day2.txt") as f:
    my_input = f.read()

roygbv = ['r','o','y','g','b','v']

furthest=['r','v','b','g','y','o']

instructions=[x for x in my_input]

instructions=sorted(instructions, key=furthest.index)

i=0

skip=0
while instructions:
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
        skip=0
print(i)