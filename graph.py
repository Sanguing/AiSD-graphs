import numpy as np
import sys
import time

def dfs_with_cycle_detection(graph, func_name, glob, V):
    visited = [False] * len(graph)
    stack = [False] * len(graph)
    path = []
    
    for node in range(len(graph)):
        if not visited[node]:
            cycle_path = func_name(node, visited, stack, graph, path, glob, V)
            if cycle_path:
                for i in range(len(cycle_path)):
                    cycle_path[i] += 1
                return cycle_path  # Cykl wykryty, zwracamy ścieżkę
    return None  # Brak cyklu


def dfs_detect_cycle_neigh(node, visited, stack, graph, path, PATH_DFS_NEIGH, V):
    visited[node] = True
    PATH_DFS_NEIGH.append(node + 1)
    stack[node] = True  
    path.append(node) 
    for neighbor in range(len(graph[node])):
        if graph[node][neighbor] == 1:
            if stack[neighbor]: 
                print("Cycle detected!")
                cycle_path = path[path.index(neighbor):] 
                return cycle_path
            if not visited[neighbor]:
                result = dfs_detect_cycle_neigh(neighbor, visited, stack, graph, path, PATH_DFS_NEIGH, V)
                if result:
                    return result
    stack[node] = False 
    path.pop()
    return None


def dfs_detect_cycle_graph(node, visited, stack, graph, path, PATH_DFS_GRAPH, V):
    visited[node] = True
    PATH_DFS_GRAPH.append(node + 1)
    stack[node] = True  
    path.append(node) 
    for neighbor in range(len(graph[node]) - 3):
        if graph[node][neighbor] >= 0 and graph[node][neighbor] <= V:
            if stack[neighbor]: 
                print("Cycle detected!")
                cycle_path = path[path.index(neighbor):] 
                return cycle_path
            if not visited[neighbor]:
                result = dfs_detect_cycle_graph(neighbor, visited, stack, graph, path, PATH_DFS_GRAPH, V)
                if result:
                    return result
    stack[node] = False 
    path.pop()
    return None


def kahn_alg_neigh(graph, V, indegree):
    
    result = []
    # get nodes with 0th in_degree
    queue = [i for i in range(V) if indegree[i] == 0]
    vis = set()
    
    while queue:
        node = queue.pop(0)
        if node in vis:
            continue
        result.append(node + 1)
        vis.add(node)

        # update neigh matrix
        for i in range(V):
            if graph[node][i] == 1:
                indegree[i] -= 1
            if indegree[i] == 0:
                queue.append(i)
    
    # check cycle
    if len(result) != V:
        print("Cycle detected!")
        return None
    
    return result


def kahn_alg_graph(graph, V, indegree):
    result = []
    queue = [i for i in range(V) if indegree[i]==0]
    vis = set()
    
    while queue:
        node = queue.pop(0)
        if node in vis:
            continue
        result.append(node + 1)
        vis.add(node)
       
        # updating matrix graph
        for i in range(V):
            if graph[node][i] >= 0 and graph[node][i] <= V:
                indegree[i] -= 1
            if indegree[i] == 0:
                queue.append(i)
    
    # check cycle
    if len(result) != V:
        print("Cycle detected")
        return None
    
    return result


def main():
    
    sys.setrecursionlimit(100000)
    times = {}
    
    PATH_DFS_NEIGH = []
    PATH_DFS_GRAPH = []

    with open('input.txt', 'r') as file:
        first_line = file.readline().strip().split()
        V = int(first_line[0])
        E = [list(map(int, line.strip().split())) for line in file.readlines()]
        
    print(E)
    # print(V)

    # NEIGHBOURHOOD MATRIX IMPLEMENTATION
    neigh_matrix = np.zeros((V, V))

    for a in E:
        neigh_matrix[a[0] - 1][a[1] - 1] = 1
        neigh_matrix[a[1] - 1][a[0] - 1] = -1

    print("\n-------------------------------\n")
    print("NEIGHBORHOOD MATRIX:")
    print(neigh_matrix)


    #  LISTS IMPLEMENTATION FOR GRAPH MATRIX

    #initialization
    next_list, former_list, incident_list = [], [], []
    for i in range(V):
        next_list.append([])
        former_list.append([])
        inner_list = []
        for j in range(V):
            inner_list.append(j + 1)
        incident_list.append(inner_list)

    #adding/substracting elemnt by iteration over every edge
    for a in E:
        next_list[a[0] - 1].append(a[1])
        former_list[a[1] - 1].append(a[0])
        incident_list[a[0] - 1].remove(a[1])
        incident_list[a[1] - 1].remove(a[0])
        
    #sorting in lexicographic order for unity
    for i in range(len(next_list)):
        next_list[i], former_list[i], incident_list[i] = sorted(next_list[i]), sorted(former_list[i]), sorted(incident_list[i])

    # GRAPH MATRIX IMPLEMENTATION
    graph_matrix = np.zeros((V, V+3))
    print("\n------------------------------\n")

    print("GRAPH MATRIX:")
    print(f"{next_list = }")    
    print(f"{former_list = }")
    print(f"{incident_list = }\n")

    print("AFTER NEXT_LIST (1st step):")
    for i in range(len(next_list)):
        for j in range(len(next_list[i])):
            graph_matrix[i][next_list[i][j] - 1] = next_list[i][-1]
        #last before last before last column
        if len(next_list[i]) > 0:
            graph_matrix[i][V - 1] = next_list[i][0]        
    print(graph_matrix)

    print("AFTER FORMER_LIST (2nd step):")
    for i in range(len(former_list)):
        for j in range(len(former_list[i])):
            graph_matrix[i][former_list[i][j] - 1] += (former_list[i][-1] + V)
        #last before last column
        if len(former_list[i]) > 0:
            graph_matrix[i][V+1] = former_list[i][0]
    print(graph_matrix)

    print("AFTER INCIDENT LIST (3rd step) - FINAL FORM:")
    for i in range(len(incident_list)):
        for j in range(len(incident_list[i])):
            graph_matrix[i][incident_list[i][j] - 1] = -incident_list[i][-1]
        #last column
        graph_matrix[i][-1] = incident_list[i][0]
    print(graph_matrix)

    #DFSmsasiedztwa

    print("\n-------------------------------\n")
    print("DFS_msasiedztwa:")
    t1 = time.perf_counter()
    cycle_path = dfs_with_cycle_detection(neigh_matrix, dfs_detect_cycle_neigh, PATH_DFS_NEIGH, V)
    t2 = time.perf_counter()
    times['DFS_m_sasiedztwa'] = (t2 - t1)
    if cycle_path:
        print("Cycle path: ", cycle_path)
    else:
        print("No cycle detedcted")

    print("DFS PATH(neigh):", PATH_DFS_NEIGH)
        
    #DELmsasiedztwa
    print("\n-------------------------------\n")
    print("DEL_msasiedztwa:")
    #określanie stopni wierzchołków
    degree_in = [0] * V
    degree_out = [0] * V

    for i in range(len(neigh_matrix)):
        for j in range(len(neigh_matrix[i])):
            if neigh_matrix[i][j] == 1:
                degree_out[i] += 1  
            elif neigh_matrix[i][j] == -1:
                degree_in[i] += 1
                
    degree_in_pom = degree_in[:]

    t1 = time.perf_counter()
    PATH_KAHN_NEIGH = kahn_alg_neigh(neigh_matrix, V, degree_in_pom)
    t2 = time.perf_counter()
    times['DEL_m_sasiedztwa'] = (t2 - t1)
    print(f"{PATH_KAHN_NEIGH = }")

    #DFSmgrafu
    print("\n-------------------------------\n")
    print("DFS_mgrafu:")
    t1 = time.perf_counter()
    cycle_path = dfs_with_cycle_detection(graph_matrix, dfs_detect_cycle_graph, PATH_DFS_GRAPH, V)
    t2 = time.perf_counter()
    times['DFS_m_grafu'] = (t2 - t1)

    if cycle_path:
        print("Cycle path: ", cycle_path)
    else:
        print("No cycle detedcted")
        
    print("DFS PATH(graph): ", PATH_DFS_NEIGH)

    #DELmgrafu
    print("\n-------------------------------\n")
    print("DEL_mgrafu:")
    t1 = time.perf_counter()
    PATH_KAHN_GRAPH = kahn_alg_graph(graph_matrix, V, degree_in)
    t2 = time.perf_counter()
    times['DEL_m_grafu'] = (t2 - t1)
    print(f"{PATH_KAHN_GRAPH = }")
    print(V)
    return times
    
    
if __name__ == "__main__":
    t = main()
    print(t)
    
    