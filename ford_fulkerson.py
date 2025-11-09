from collections import deque

class FordFulkerson:
    def __init__(self, graph):
        """
        Инициализация алгоритма с графом в виде матрицы смежности
        graph: матрица n x n, где graph[i][j] - пропускная способность ребра из i в j
        """
        self.graph = graph
        self.n = len(graph)
        self.residual_graph = [row[:] for row in graph]  # Остаточная сеть
        self.flow_graph = [[0] * self.n for _ in range(self.n)]  # Матрица потока
    
    def bfs(self, source, sink, parent):
        """
        Поиск в ширину для нахождения увеличивающего пути
        Возвращает True, если существует путь из source в sink
        """
        visited = [False] * self.n
        queue = deque()
        
        queue.append(source)
        visited[source] = True
        parent[source] = -1
        
        while queue:
            u = queue.popleft()
            
            for v in range(self.n):
                if not visited[v] and self.residual_graph[u][v] > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u
                    
                    if v == sink:
                        return True
        
        return False
    
    def max_flow(self, source, sink):
        """
        Нахождение максимального потока из source в sink
        """
        parent = [-1] * self.n
        max_flow = 0
        
        # Пока существует увеличивающий путь
        while self.bfs(source, sink, parent):
            # Находим минимальную пропускную способность на пути
            path_flow = float('inf')
            v = sink
            
            while v != source:
                u = parent[v]
                path_flow = min(path_flow, self.residual_graph[u][v])
                v = u
            
            # Обновляем остаточные пропускные способности и поток
            v = sink
            while v != source:
                u = parent[v]
                self.residual_graph[u][v] -= path_flow
                self.residual_graph[v][u] += path_flow  # Обратное ребро
                
                # Обновляем поток по прямому ребру
                if self.graph[u][v] > 0:  # Если было прямое ребро в исходном графе
                    self.flow_graph[u][v] += path_flow
                else:  # Если это обратное ребро, уменьшаем поток
                    self.flow_graph[v][u] -= path_flow
                
                v = u
            
            max_flow += path_flow
        
        return max_flow
    
    def get_min_cut(self, source):
        """
        Нахождение минимального разреза
        Возвращает множество вершин, достижимых из source в остаточной сети
        """
        visited = [False] * self.n
        queue = deque()
        
        queue.append(source)
        visited[source] = True
        
        while queue:
            u = queue.popleft()
            
            for v in range(self.n):
                if not visited[v] and self.residual_graph[u][v] > 0:
                    visited[v] = True
                    queue.append(v)
        
        return visited

# Пример использования
if __name__ == "__main__":
    # Пример графа из 6 вершин
    # Вершина 0 - исток, вершина 5 - сток
    graph = [
        [0, 16, 13, 0, 0, 0],   # 0
        [0, 0, 10, 12, 0, 0],   # 1
        [0, 4, 0, 0, 14, 0],    # 2
        [0, 0, 9, 0, 0, 20],    # 3
        [0, 0, 0, 7, 0, 4],     # 4
        [0, 0, 0, 0, 0, 0]      # 5
    ]
    
    ff = FordFulkerson(graph)
    source = 0
    sink = 5
    
    max_flow = ff.max_flow(source, sink)
    print(f"Максимальный поток: {max_flow}")
    
    # Вывод графа максимального потока
    print("\nГраф максимального потока (матрица):")
    for i, row in enumerate(ff.flow_graph):
        print(f"Вершина {i}: {row}")
    
    # Вывод остаточной сети
    print("\nОстаточная сеть:")
    for row in ff.residual_graph:
        print(row)
    
    # Нахождение минимального разреза
    min_cut = ff.get_min_cut(source)
    print(f"\nМинимальный разрез (вершины, достижимые из истока): {min_cut}")