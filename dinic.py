from collections import deque
import math

class Dinic:
    def __init__(self, n):
        """
        Инициализация алгоритма Диница
        n: количество вершин
        """
        self.n = n
        self.graph = [[] for _ in range(n)]
        self.level = [0] * n
        self.ptr = [0] * n  # указатели для DFS
    
    def add_edge(self, u, v, capacity):
        """
        Добавление ориентированного ребра из u в v с пропускной способностью capacity
        """
        # Прямое ребро
        forward_edge = [v, capacity, len(self.graph[v])]
        # Обратное ребро (с пропускной способностью 0)
        backward_edge = [u, 0, len(self.graph[u])]
        
        self.graph[u].append(forward_edge)
        self.graph[v].append(backward_edge)
    
    def bfs(self, source, sink):
        """
        Построение слоистой сети с помощью BFS
        Возвращает True, если сток достижим из истока
        """
        self.level = [-1] * self.n
        queue = deque()
        
        self.level[source] = 0
        queue.append(source)
        
        while queue:
            u = queue.popleft()
            for edge in self.graph[u]:
                v, capacity, rev_index = edge
                if self.level[v] == -1 and capacity > 0:
                    self.level[v] = self.level[u] + 1
                    queue.append(v)
        
        return self.level[sink] != -1
    
    def dfs(self, u, sink, flow):
        """
        Поиск блокирующего потока с помощью DFS
        """
        if u == sink:
            return flow
        
        for i in range(self.ptr[u], len(self.graph[u])):
            self.ptr[u] = i
            v, capacity, rev_index = self.graph[u][i]
            
            if self.level[v] == self.level[u] + 1 and capacity > 0:
                pushed = self.dfs(v, sink, min(flow, capacity))
                
                if pushed > 0:
                    self.graph[u][i][1] -= pushed  # уменьшаем пропускную способность прямого ребра
                    self.graph[v][rev_index][1] += pushed  # увеличиваем пропускную способность обратного ребра
                    return pushed
        
        return 0
    
    def max_flow(self, source, sink):
        """
        Нахождение максимального потока из source в sink
        """
        max_flow = 0
        
        while self.bfs(source, sink):
            self.ptr = [0] * self.n
            while True:
                pushed = self.dfs(source, sink, math.inf)
                if pushed == 0:
                    break
                max_flow += pushed
        
        return max_flow
    
    def get_min_cut(self, source):
        """
        Нахождение минимального разреза
        Возвращает множество вершин, достижимых из source в остаточной сети
        """
        visited = [False] * self.n
        queue = deque()
        
        visited[source] = True
        queue.append(source)
        
        while queue:
            u = queue.popleft()
            for v, capacity, _ in self.graph[u]:
                if capacity > 0 and not visited[v]:
                    visited[v] = True
                    queue.append(v)
        
        return visited

# Пример использования
if __name__ == "__main__":
    # Создаём сеть с 6 вершинами
    dinic = Dinic(6)
    
    # Добавляем рёбра (from, to, capacity)
    dinic.add_edge(0, 1, 16)
    dinic.add_edge(0, 2, 13)
    dinic.add_edge(1, 2, 10)
    dinic.add_edge(1, 3, 12)
    dinic.add_edge(2, 1, 4)
    dinic.add_edge(2, 4, 14)
    dinic.add_edge(3, 2, 9)
    dinic.add_edge(3, 5, 20)
    dinic.add_edge(4, 3, 7)
    dinic.add_edge(4, 5, 4)
    
    source = 0
    sink = 5
    
    max_flow = dinic.max_flow(source, sink)
    print(f"Максимальный поток: {max_flow}")
    
    # Минимальный разрез
    min_cut = dinic.get_min_cut(source)
    print(f"Минимальный разрез: {min_cut}")