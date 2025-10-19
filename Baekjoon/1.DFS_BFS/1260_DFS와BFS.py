print('1260_DFS와BFS.py')

from collections import deque

queue = deque(['A', 'B', 'C'])  # A, B, C 순서로 삽입
# deque(['A', 'B', 'C'])
while queue:
    node = queue.popleft()  # A 반환
    print(node)