import time
program = "boborroboovbrvbyyvorbbbboyoobrvrovyrrvyryoyrbooyyyvbyyorvyboyovroyvoroyyoyrvbbyyvooybyrvbobrbobvbyrbbbyyyoovyrbryoyrrovbbvybbyobryovybovryobryoyryyyyyvyyyvrbbyyobvyoyvyyyvyybbrrryybrvvbyyrrrybvbybobyyryybyyyorvryobrbryvrorrovvbrorooyrroybyrbobbyrbrbbyybvobyrybyobbbryyorbyobbbbbbvorrbrrrvryvybrybbrrbbrrryoyryorrrbrvrrybrbyorrooborrryobryvybryyroyoybyyoboboryryobvyroybyvyyorryroyyyyyrobryoyvyoovroryoooyyrooobbvyrvyyborbyyyorrorbobbovbroyyyryvbryboyoyyyoovrbrrvbyyrorvrbyyyvoyybryoybbrovyryyvobybryovyrrryyvrrbryyybbyyrroyvroboybyryboyyoryyrbyvbrvbybryboryvybvyyvooyrryyyvvyrbyoyrbyobryvbyoybvbbyrrrybovbbrybrrvybvbvorrooborbbobyrryvyvbbyyvbrbrboyrovbyyrbbryobroyyyobrvyvvyovyryrbrovvyyoyybyooryvobborbvoybyybyoyovrbyryyrrobybbyooryvoyyooyoryryoyoryyyyyrrobyvyoyyorvrobyyrvyoyooyyyrvobyyvrbbovvoyrboybbyyyyrryyorobyyrbrrbbbrrbbvybovrooyryvyoryoybryvryyboovryorobrrvyboyrovbobyyrvrobryvbyryybooorryvybvybvobyrbryrryyrby"

waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

counter = {}

for step in program:
    if step in counter:
        counter[step] += 1
    else:
        counter[step] = 1


# Rearranging the instruction

newProgram = []
headPointer = 1
tailPointer = 0

while any(count > 0 for count in counter.values()):
    currMax = 0
    currStep = None
    location = headPointer
    for key in counter:
        if counter[key] == 0:
            continue
        tempHead = headPointer
        tempTail = tailPointer
        while waypoints[tempHead] != key:
            tempHead = (tempHead + 1) % len(waypoints)
        distance = min(abs(tempHead - tempTail), len(waypoints) - abs(tempHead - tempTail))
        
        if distance > currMax:
            currMax = distance
            currStep = key
            location = tempHead 

    counter[currStep] -= 1
    newProgram.append(currStep)
    tailPointer = location 
    headPointer = (tailPointer + 1) % len(waypoints)






# Calculating total distance

res = 0
tailPointer = 0
headPointer = 1

for step in newProgram:
    while waypoints[headPointer] != step:
        headPointer = (headPointer + 1) % len(waypoints)
    distance = min(abs(headPointer - tailPointer), len(waypoints) - abs(headPointer - tailPointer))
    res += distance
    tailPointer = headPointer
    headPointer = (headPointer + 1) % len(waypoints)

print(res)
