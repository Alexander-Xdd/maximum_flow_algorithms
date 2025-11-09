from collections import deque

class EdmondsKarp:
    def __init__(self, graph):
        """
        Инициализация алгоритма с графом в виде матрицы смежности
        graph: матрица n x n, где graph[i][j] - пропускная способность ребра из i в j
        """
        self.graph = graph
        self.n = len(graph)
        self.residual_graph = [row[:] for row in graph]  # Остаточная сеть
    
    def bfs(self, source, sink, parent):
        """
        Поиск в ширину для нахождения кратчайшего увеличивающего пути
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
        iteration = 0
        
        # Пока существует увеличивающий путь (всегда ищем BFS)
        while self.bfs(source, sink, parent):
            # Находим минимальную пропускную способность на пути
            path_flow = float('inf')
            v = sink
            
            # Восстанавливаем путь от стока к истоку
            path = []
            while v != source:
                u = parent[v]
                path_flow = min(path_flow, self.residual_graph[u][v])
                path.append((u, v))
                v = u
            
            path.reverse()
            
            # Выводим информацию о найденном пути
            iteration += 1
            print(f"Итерация {iteration}:")
            print(f"  Путь: {[source] + [v for _, v in path]}")
            print(f"  Минимальная пропускная способность: {path_flow}")
            
            # Обновляем остаточные пропускные способности
            v = sink
            while v != source:
                u = parent[v]
                self.residual_graph[u][v] -= path_flow
                self.residual_graph[v][u] += path_flow  # Обратное ребро
                v = u
            
            max_flow += path_flow
            print(f"  Текущий максимальный поток: {max_flow}")
            print(f"  Остаточная сеть обновлена")
            print()
        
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
    # Тот же граф, что и в примере Форда-Фалкерсона
    graph = [
        [0, 16, 13, 0, 0, 0],   # 0
        [0, 0, 10, 12, 0, 0],   # 1
        [0, 4, 0, 0, 14, 0],    # 2
        [0, 0, 9, 0, 0, 20],    # 3
        [0, 0, 0, 7, 0, 4],     # 4
        [0, 0, 0, 0, 0, 0]      # 5
    ]
    
    print("Алгоритм Эдмондса-Карпа")
    print("=" * 50)
    
    ek = EdmondsKarp(graph)
    source = 0
    sink = 5
    
    max_flow = ek.max_flow(source, sink)
    print(f"Финальный максимальный поток: {max_flow}")
    
    # Минимальный разрез
    min_cut = ek.get_min_cut(source)
    print(f"Минимальный разрез: {min_cut}")