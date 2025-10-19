from collections import deque

# DFS와 동일한 그래프 사용
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(start_node):
    visited = [] # 방문 기록
    queue = deque([start_node]) # 시작 노드를 큐에 넣음
    visited.append(start_node)

    while queue: # 큐가 빌 때까지 반복
        node = queue.popleft() # 큐에서 노드를 하나 꺼냄
        print(node, end=' ') # 방문 처리

        # 꺼낸 노드의 인접 노드들을 확인
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

# 시작 노드를 'A'로 설정
bfs('A')
# 출력 예: A B C D E F


# q
# v

# A
# A

## B C
## A B C


## C D E
## A B C D E

## D E F
## A B C D E F 

## E F
## 