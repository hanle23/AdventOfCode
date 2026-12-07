import math
from collections import deque
input = "[0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]"


inputList = input.split(" ")


def press(currNum, button):
    noBracket = button.replace("[", "").replace("]", "")
    if noBracket == "bksp":
        stringNum = list(str(currNum))
        stringNum.pop()
        if not stringNum:
            currNum = 0
        else:
            currNum = int("".join(stringNum))
    elif "/" in noBracket:
        divisor = int(noBracket[1:])
        currNum = math.floor(currNum / divisor)
    elif "*" in noBracket:
        factor = int(noBracket[1:])
        currNum = currNum * factor
    elif "->" in noBracket:
        start, end = noBracket.split("->")
        currNum = int(str(currNum).replace(start, end))
    elif noBracket == "oct":
        currNum = int(format(currNum, 'o'))
    else:
        stringNum = list(str(currNum))
        stringNum.append(noBracket)
        currNum = int("".join(stringNum))
    return currNum if len(str(currNum)) <= 4 else 0


currNums = set([0])

queue = deque(currNums)

while queue:
    currNum = queue.pop()
    for input in inputList:
        newCurrNum = press(currNum, input)
        if newCurrNum not in currNums:
            queue.append(newCurrNum)
            currNums.add(newCurrNum)

print(sum(currNums))
