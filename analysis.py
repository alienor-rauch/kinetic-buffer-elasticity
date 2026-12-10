# Kinetic Buffer Elasticity (KBE) - Numerical Simulation

def simulate_network(b0, shock_node=1, steps=40):
    # 0: Steel, 1:Chips, 2:Engine, 3:Electronics, 4:Assembly, 5:Export
    stocks = [float(b0)] * 6
    prod = [20.0] * 6
    edges = [(0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]

    for _ in range(steps):
        next_stocks = stocks[:]
        next_prod = prod[:]
        for i in range(6):
            # Simulate complete failure on the shocked factory
            if i == shock_node:
                next_prod[i] = 0.0
                next_stocks[i] = 0.0
                continue
            # Recurrence update for inventory buffer and production output
            suppliers = [u for (u, v) in edges if v == i]
            inflow = 20.0 if not suppliers else sum(prod[u] for u in suppliers) / len(suppliers)
            next_stocks[i] = max(0.0, min(float(b0), stocks[i] + (inflow - 20.0) * 0.15))
            next_prod[i] = 20.0 if (inflow >= 18.0 or next_stocks[i] > 2.0) else inflow
        stocks, prod = next_stocks, next_prod

    return round(sum(prod) / (6 * 20.0), 3)

if __name__ == "__main__":
    print("Buffer (B0) | KBE Score")
    for b0 in range(10, 101, 15):
        print(f"{b0:>11} | {simulate_network(b0)}")
