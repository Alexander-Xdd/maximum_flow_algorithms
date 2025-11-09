from ford_fulkerson import FordFulkerson


def task2():
    # Пример графа из 6 вершин
    # Вершина 0 - исток, вершина 5 - сток
    graph = [
    [0, 20, 15,  0,  0],  # 0 ->
    [0,  0, 10, 15,  0],  # 1 ->
    [0,  0,  0, 10, 15],  # 2 ->
    [0,  0,  0,  0, 20],  # 3 -> 5
    [0,  0,  0,  0, 0],  # 4
]
    
    ff = FordFulkerson(graph)
    source = 0
    sink = len(graph) - 1
    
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


def task3():
    # Пример графа из 6 вершин
    # Вершина 0 - исток, вершина 5 - сток
    graph = [
    [0, 15, 10,  0,  0,  0],  # 0 ->
    [0,  0,  0, 1,  5,  0],  # 1 ->
    [0,  0,  0,  4,  8,  0],  # 2 ->
    [0,  0,  0,  0,  0, 12],  # 3 -> T
    [0,  0,  0,  0,  0,  8],  # 4 -> T
    [0,  0,  0,  0,  0,  0]   # 5
]
    
    ff = FordFulkerson(graph)
    source = 0
    sink = len(graph) - 1
    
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


def task4():
    # Пример графа из 6 вершин
    # Вершина 0 - исток, вершина 5 - сток
    graph = [
    # S S1 S2 S3 S4 S5 T1 T2 T3 T4 T
    [0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],  # 0 ->
    [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0],  # 1 ->
    [0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0],  # 2 ->
    [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0],  # 3 ->
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],  # 4 ->
    [0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0],  # 5 ->
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],  # 6 -> T
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],  # 7 -> T
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],  # 8 -> T
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],  # 9 -> T
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]   # 10
]
    
    ff = FordFulkerson(graph)
    source = 0
    sink = len(graph) - 1
    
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

def task5():
    # Пример графа из 6 вершин
    # Вершина 0 - исток, вершина 5 - сток
    graph = [
    [0, 3, 3, 0, 0, 0],  # 1 ->
    [0, 0, 0, 3, 1, 0],  # 2 ->
    [0, 0, 0, 1, 2, 0],  # 3 ->
    [0, 0, 0, 0, 0, 4],  # 4 ->
    [0, 0, 0, 0, 0, 3],  # 5 ->
    [0, 0, 0, 0, 0, 0],  # 6
]
    
    ff = FordFulkerson(graph)
    source = 0
    sink = len(graph) - 1
    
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


if __name__ == "__main__":
    task5()