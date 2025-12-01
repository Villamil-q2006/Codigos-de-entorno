import time
import random

# Pila
class Stack:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if self.data:
            self.data.pop()

# Cola
class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, x):
        self.data.append(x)

    def dequeue(self):
        if self.data:
            self.data.pop(0)

# Simulación
def simulate():
    stack = Stack()
    queue = Queue()

    inicio = time.time()

    for _ in range(5000):
        n = random.randint(1, 1000)
        stack.push(n)
        stack.pop()
        queue.enqueue(n)
        queue.dequeue()

    fin = time.time()
    print("Tiempo total:", fin - inicio, "segundos")

simulate()
