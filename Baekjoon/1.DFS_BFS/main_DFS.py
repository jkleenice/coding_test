# DFS와 BFS 모두 동일한 그래프 사용
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs(start_node):
    visited = [] # 방문 기록
    stack = [start_node] # 시작 노드를 스택에 넣음

    while stack: # 스택이 빌 때까지 반복
        node = stack.pop() # 스택에서 노드를 하나 꺼냄 (가장 나중 것)
        
        if node not in visited:
            print(node, end=' ') # 방문 처리
            visited.append(node)

            # 꺼낸 노드의 인접 노드들을 확인
            # (역순으로 넣어야 A->B->C 순서로 방문)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor) # 스택에 추가

dfs('A')
# 출력 예: A B D E F C  # (또는 A C F E B D - 스택에 넣는 순서에 따라 달라짐)

# s
# s
# v
# s


# A
# 
# A
# C B
 
# C
# A B
# A D E
# 

