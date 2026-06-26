class DFA:
    def __init__(self, states, alphabet, transition, start, accept):
        self.states = states
        self.alphabet = alphabet
        self.transition = transition
        self.start = start
        self.accept = accept

    def run(self, string):
        state = self.start
        for ch in string:
            state = self.transition[(state, ch)]
        return state in self.accept


transition = {
    ("q0", "0"): "q1",
    ("q0", "1"): "q0",
    ("q1", "0"): "q0",
    ("q1", "1"): "q1",
}

dfa = DFA(
    {"q0", "q1"},
    {"0", "1"},
    transition,
    "q0",
    {"q0"}
)

print(dfa.run("1010"))