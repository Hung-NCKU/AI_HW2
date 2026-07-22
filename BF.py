def BF(data):
    number = len(data)
    L = list(range(number))
    distance = []
    #get minimum distance from "distance list"
    GP = get_permutations_without_first(L[1:])
    for p in GP:
        p.insert(0,0)
    #calculate distance
    for p in range(len(GP)):
        total = 0
        for j in range(len(GP[p])):
            total += data[GP[p][j]][GP[p][(j+1)%(number-1)]]
        distance.append((total,p))
    #choose minimum
    m = min(distance,key=lambda x: x[0])
    return GP[m[1]] + [0],m[0]

#get all kinds of route permutation
def get_permutations_without_first(arr):
    if len(arr) == 0:
        return [[]]
    permutations = []
    for i in range(len(arr)):
        first_element = arr[i]
        remaining_elements = arr[:i] + arr[i+1:]
        
        for sub_permutation in get_permutations_without_first(remaining_elements):
            permutations.append( [first_element] + sub_permutation)
    
    return permutations

if __name__ == '__main__':
    test_data = [
    [ 0, 1, 9, 8, 40], # A
    [ 1, 0, 2, 35, 50], # B
    [ 9, 2, 0, 30, 10], # C
    [ 8, 35, 30, 0, 5], # D
    [40, 50, 10, 5, 0], # E
    ]
    best_path, best_dist = BF(test_data)
    print("最短路徑：", best_path) 
    print("最短距離：", best_dist)