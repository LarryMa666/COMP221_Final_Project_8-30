import random
import math
import queue
import heapq

class Player:

    def __init__(self, pfr, sfr, x, y, number):
        # pfr: Passing Fail Rate. sfr: Shooting fail rate
        self.pfr = pfr
        self.sfr = sfr
        self.x = x
        self.y = y
        self.number = number


def setUp():
    # Set up player's attributes
    playerArray = formation_4231()
    for player in playerArray:
        player.pfr = random.uniform(0.1, 0.3)
        if player.y > 50:
            player.sfr = random.uniform(0.4, 0.6)
        else:
            player.sfr = random.uniform(0.9, 1)

    opposite_GK = Player(1000, 1000, 34, 100, 00)
    playerArray.append(opposite_GK)

    # Discount fail rate by distance between players
    matrix = [[1000 for _ in range(12)] for _ in range(12)]
    for i in range(12):
        for j in range(12):
            if i != j:
                if j == 11:
                    matrix[i][j] = round(playerArray[i].sfr * math.dist((playerArray[i].x, playerArray[i].y), (playerArray[j].x, playerArray[j].y)), 2)
                else: 
                    matrix[i][j] = round(playerArray[i].pfr * math.dist((playerArray[i].x, playerArray[i].y), (playerArray[j].x, playerArray[j].y)), 2)

    return matrix

def formation_4231():
    player_GK = Player(0, 0, 34, 15, 1)
    player_LB = Player(0, 0, 4, 30, 2)
    player_CBL = Player(0, 0, 24, 25, 3)
    player_CBR = Player(0, 0, 44, 25, 4)
    player_RB = Player(0, 0, 64, 30, 5)
    player_DCML = Player(0, 0, 24, 50, 6)
    player_DCMR = Player(0, 0, 44, 50, 8)
    player_LWB = Player(0, 0, 14, 65, 7)
    player_RWB = Player(0, 0, 54, 65 ,11)
    player_ACM = Player(0, 0, 34, 70, 10)
    player_CF = Player(0, 0, 34, 85, 9)

    return [player_GK, player_LB, player_RB, player_CBL, player_ACM, player_CBR, player_DCML, player_DCMR, player_LWB, player_CF, player_RWB]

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
    curr = target
    while curr != None:
        path.append(curr)
        curr = previous_Nodes[curr]

    path.reverse()

    return round(failrates[target], 1), path

print(Dijkstra_ShortestPath(setUp(), 0))

