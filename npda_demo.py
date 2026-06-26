from collections import deque

def npda(string):
    queue = deque([("", string)])

    while queue:
        stack, remaining = queue.popleft()

        if not remaining and stack == "":
            return True

        if remaining:
            queue.append((stack + "X", remaining[1:]))

        if stack:
            queue.append((stack[:-1], remaining))

    return False

print(npda("abc"))