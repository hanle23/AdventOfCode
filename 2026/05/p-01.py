from itertools import product 
import math
input = "[0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]"

inputList = input.split(" ")

permutation = []

for i in range(1,4):
    for p in list(product(inputList, repeat=i)):
        permutation.append(p)

res = set()


for permu in permutation:
    currNum = 0 
    for button in permu:
        noBracket = button.replace("[", "").replace("]", "")
        if noBracket == "bksp":
            stringNum = list(str(currNum))
            stringNum.pop()
            if not stringNum:
                currNum = 0
                continue
            currNum = int("".join(stringNum))
        elif "/" in noBracket:
            divisor = int(noBracket[1:])
            currNum = math.floor(currNum / divisor)
        elif "*" in noBracket:
            factor = int(noBracket[1:])
            currNum *= factor
        elif "->" in noBracket:
            start, end = noBracket.split("->")
            currNum = int(str(currNum).replace(start, end))
        elif noBracket == "oct":
            currNum = int(format(currNum, 'o'))
        else:
            stringNum = list(str(currNum))
            stringNum.append(noBracket)
            currNum = int("".join(stringNum))
    res.add(currNum)


resList = list(res)
print(sum(resList))




        


#print(format(9, 'o'))

#print(inputList)
