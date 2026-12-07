inputs = '''
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''

inputList = list(filter(lambda n: n != "", inputs.split("\n")))

graph = {}

origin = None

for input in inputList:
    start, end = input.split("-")
    if start not in graph:
        graph[start] = []
    endList = end.split(",")
    for item in endList:
        graph[start].append(item)
        if item not in graph:
            graph[item] = [start]
        else:
            graph[item].append(start)

for key in graph:
    if len(graph[key]) == 2 and origin == None:
        origin = key
        break


print(graph)
print(origin)


