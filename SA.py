import random
import math

global test_data
def total_distance(path):
    distance = test_data
    total = 0
    for i in range(len(path)):
        total += distance[path[i]][path[(i + 1)%(len(path)-1)]] 
    return total

def SA(initial_solution, temperature, cooling_rate):
    current_solution = initial_solution
    current_cost = total_distance(current_solution)
    while temperature > 1:
        neighbor_solution = current_solution[:]
        #Randomly swap two targets
        i, j = random.sample(range(1,len(neighbor_solution)), 2)
        neighbor_solution[i], neighbor_solution[j] = neighbor_solution[j], neighbor_solution[i]
        neighbor_cost = total_distance(neighbor_solution)
        #swap if neighbor_cost < current_cost or hit the rate of exp((current_cost - neighbor_cost) / temperature)
        if neighbor_cost < current_cost or random.random() < math.exp((current_cost - neighbor_cost) / temperature):
            current_solution = neighbor_solution
            current_cost = neighbor_cost
        #cool down
        temperature *= cooling_rate
    return current_solution + [0], current_cost

if __name__ == '__main__':
    test_data = [
    [ 0, 1, 9, 8, 40], # A
    [ 1, 0, 2, 35, 50], # B
    [ 9, 2, 0, 30, 10], # C
    [ 8, 35, 30, 0, 5], # D
    [40, 50, 10, 5, 0], # E
    ]
    #choose random solution first
    initial_solution = [0] + random.sample(range(1,len(test_data)), len(test_data)-1)
    #Because I don't know how to choose "initial_temperature" and "cooling_rate", I take there parameters as random based on experiments on website.
    initial_temperature = random.uniform(1000, 5000)
    cooling_rate = random.uniform(0.99, 0.999)
    best_path, best_dist = SA(initial_solution, initial_temperature, cooling_rate)
    print("最短路徑：", best_path) 
    print("最短距離：", best_dist)