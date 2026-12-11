import random
import math
import queue
import heapq
import tkinter as tk

class Player:

    def __init__(self, pfr, sfr, cfr, x, y, number):
        # pfr: Passing Fail Rate; sfr: Shooting fail rate; cfr: Ball Control Fail Rate
        self.pfr = pfr
        self.sfr = sfr
        self.cfr = cfr
        self.x = x
        self.y = y
        self.number = number


def setUpMatrix(playerArray):

    for player in playerArray:
        player.pfr = random.uniform(0.1, 0.3)
        if player.y > 50:
            player.sfr = random.uniform(0.4, 0.6)
        else:
            player.sfr = random.uniform(0.9, 1)
        player.cfr = 0

    opposite_GK = Player(math.inf, math.inf, math.inf, 34, 100, 'Goal')
    playerArray.append(opposite_GK)

    Op_GK_successRate = random.uniform(0.3, 0.7)

    # Discount fail rate by distance between players
    matrix = [[math.inf for _ in range(12)] for _ in range(12)]
    # for i in range(12):
    #     for j in range(12):
    #         if i != j:
    #             dist = math.dist((playerArray[i].x, playerArray[i].y), (playerArray[j].x, playerArray[j].y))
    #             dist_factor = math.exp(-0.01 * dist)
    #             if j == 11:
    #                 success_prob = round((1 - playerArray[i].sfr) * dist_factor * (1 - Op_GK_successRate), 2)
    #             else: 
    #                 success_prob = round((1 - playerArray[i].pfr) * dist_factor * (1 - playerArray[j].cfr), 2)

    #             success_prob = max(success_prob, 1e-6)
    #             matrix[i][j] = -math.log(success_prob)
 
    # return matrix

    matrix = [[math.inf for _ in range(12)] for _ in range(12)]
    for i in range(12):
        for j in range(12):
            if i != j:
                dist = math.dist((playerArray[i].x, playerArray[i].y), (playerArray[j].x, playerArray[j].y))
                if j == 11:
                    fail_prob = round(playerArray[i].sfr * (dist)**2, 2)
                else: 
                    fail_prob = round(playerArray[i].pfr * (dist)**2, 2)

                matrix[i][j] = fail_prob
 
    return matrix

def formation_4231():
    player_GK = Player(0, 0, 0, 34, 15, 1)
    player_LB = Player(0, 0, 0, 4, 30, 2)
    player_CBL = Player(0, 0, 0, 24, 25, 3)
    player_CBR = Player(0, 0, 0, 44, 25, 4)
    player_RB = Player(0, 0, 0, 64, 30, 5)
    player_DCML = Player(0, 0, 0, 24, 50, 6)
    player_DCMR = Player(0, 0, 0, 44, 50, 8)
    player_LWB = Player(0, 0, 0, 14, 65, 7)
    player_RWB = Player(0, 0, 0, 54, 65 ,11)
    player_ACM = Player(0, 0, 0, 34, 70, 10)
    player_CF = Player(0, 0, 0, 34, 85, 9)

    return [player_GK, player_LB, player_CBL, player_CBR, player_RB, player_DCML, player_DCMR, player_LWB, player_RWB, player_ACM, player_CF]

def Dijkstra_ShortestPath(matrix, start, target = 11):
    n = 12

    failrates = [math.inf] * n

    previous_Nodes = [None] * n

    failrates[start] = 0
    currentNode = start

    min_heap = []

    heapq.heappush(min_heap, (0, currentNode))

    while (len(min_heap) != 0):
        currentFailRate, currentNode = heapq.heappop(min_heap)

        if currentNode == target:
            break

        if currentFailRate > failrates[currentNode]:
            continue

        for j in range(len(matrix[currentNode])):
            neighbor, failrate = j, matrix[currentNode][j]

            failrate = currentFailRate + failrate

            if failrate < failrates[j]:
                failrates[j] = failrate
                previous_Nodes[j] = currentNode
                heapq.heappush(min_heap, (failrate, neighbor))

    path = []
    pathLength = 0
    curr = target
    while curr != None:
        path.append(curr)
        curr = previous_Nodes[curr]

    path.reverse()

    return path

def draw_formation(players):
    # We need to scale up because the canvas would be way too small
    scale = 6  
    # So the goalie and outside players aren't cut off   
    ExtraSpace = 15  

    width = 68 * scale + 2 * ExtraSpace
    height = 100 * scale + 2 * ExtraSpace

    root = tk.Tk()
    root.title("Formation_4231")
    canvas = tk.Canvas(root, width=width, height=height, bg="green")
    canvas.pack()

    #All the lines:

    for p in players:
        x = p.x * scale + ExtraSpace
        # We need to flip all the points because tinker's top is 0
        y = (100 - p.y) * scale + ExtraSpace  
        canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill="blue")
        canvas.create_text(x, y, text=p.number, fill="white")

    x = 34 * scale + ExtraSpace
    y = (100 - 100) * scale + ExtraSpace  
    canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill="blue")
    canvas.create_text(x, y, text="GK", fill="white")

    # Needs to manually update or else just shows up as white?
    root.update()
    root.geometry(f"{width}x{height}")  

    return root, canvas


def run():
    playerArray = formation_4231()
    root, canvas = draw_formation(playerArray)
    matrix = setUpMatrix(playerArray)
    path = Dijkstra_ShortestPath(matrix, random.randint(0, 4))

    pathLength = 0
    for j in range(len(path)-1):
        p1 = playerArray[path[j]]
        p2 = playerArray[path[j+1]]
        pathLength += math.dist((p1.x, p1.y), (p2.x, p2.y))


    for m in range(len(path)-1):
        p1 = playerArray[path[m]]
        p2 = playerArray[path[m+1]]
        canvas.create_line(p1.x*6 + 15, (100 - p1.y)*6 + 15,
                           p2.x*6 + 15, (100 - p2.y)*6 + 15,
                           fill="red", width=3)

    for i in range(len(path)):
        path[i] = playerArray[path[i]].number

    print(round(pathLength,1), path)

    canvas.pack()
    root.mainloop()

run()