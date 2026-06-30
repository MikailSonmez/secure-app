# ---------- SORTING ----------
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)


# ---------- SEARCHING ----------
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    steps = 0
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return {"found": True, "index": mid, "steps": steps}
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return {"found": False, "index": -1, "steps": steps}

def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return {"found": True, "index": i, "steps": i + 1}
    return {"found": False, "index": -1, "steps": len(arr)}


# ---------- DATA STRUCTURES ----------
def stack_demo(ops):
    stack = []
    log = []
    for op in ops:
        if op["action"] == "push":
            stack.append(op["value"])
            log.append(f"Pushed {op['value']} -> {list(stack)}")
        elif op["action"] == "pop":
            if stack:
                val = stack.pop()
                log.append(f"Popped {val} -> {list(stack)}")
            else:
                log.append("Pop failed: stack empty")
    return {"final": list(stack), "log": log}

def queue_demo(ops):
    from collections import deque
    q = deque()
    log = []
    for op in ops:
        if op["action"] == "enqueue":
            q.append(op["value"])
            log.append(f"Enqueued {op['value']} -> {list(q)}")
        elif op["action"] == "dequeue":
            if q:
                val = q.popleft()
                log.append(f"Dequeued {val} -> {list(q)}")
            else:
                log.append("Dequeue failed: queue empty")
    return {"final": list(q), "log": log}


# ---------- RECURSION ----------
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

def factorial(n):
    if n < 0:
        return None
    result = 1
    steps = []
    for i in range(1, n + 1):
        result *= i
        steps.append(f"{i}! = {result}")
    return {"result": result, "steps": steps}