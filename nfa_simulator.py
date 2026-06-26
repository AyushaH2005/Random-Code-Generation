class NFA:
    def __init__(self, transition, start, accept):
        self.transition = transition
        self.start = start
        self.accept = accept

    def run(self, string):
        current = {self.start}

        for ch in string:
            nxt = set()
            for state in current:
                nxt |= self.transition.get((state, ch), set())
            current = nxt

        return bool(current & self.accept)


transition = {
    ("q0", "a"): {"q0", "q1"},
    ("q1", "b"): {"q2"},
}

nfa = NFA(transition, "q0", {"q2"})
print(nfa.run("ab"))