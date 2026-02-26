import random
import statistics


class ChemicalSimulator:
    def __init__(self, initial_state):
        self.initial_state = initial_state
        self.reactions = {
            "X1": (-2, -1, 4),
            "X2": (-1, 3, -2),
            "X3": (2, -1, -1),
        }

    def probabilities(self, state):
        a, b, c = state

        r1 = 0.5 * a * (a - 1) * b
        r2 = a * c * (c - 1)
        r3 = 3 * c * b

        total = r1 + r2 + r3
        return [r1 / total, r2 / total, r3 / total]

    def step(self, state):
        probs = self.probabilities(state)
        choice = random.choices(list(self.reactions.keys()), weights=probs)[0]
        change = self.reactions[choice]

        return [x + dx for x, dx in zip(state, change)]

    def run_trial(self):
        state = self.initial_state[:]
        for _ in range(7):
            state = self.step(state)
        return state


def main():
    simulator = ChemicalSimulator([9, 8, 7])
    trials = 1000

    results = [simulator.run_trial() for _ in range(trials)]

    # Transpose results to group X1, X2, X3 separately
    grouped = list(zip(*results))

    averages = [statistics.fmean(group) for group in grouped]
    variances = [
        statistics.fmean((x - avg) ** 2 for x in group)
        for group, avg in zip(grouped, averages)
    ]

    print("Average of X1, X2, X3")
    print("P(X1) = " + str(averages[0])) 
    print("P(X2) = " + str(averages[1])) 
    print("P(X3) = " + str(averages[2])) 
    print()

    print("Variance of X1, X2, X3")
    print("Variance(X1) = " + str(variances[0])) 
    print("Variance(X2) = " + str(variances[1])) 
    print("Variance(X3) = " + str(variances[2])) 
    print()


if __name__ == "__main__":
    main()