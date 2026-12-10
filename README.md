# Kinetic Buffer Elasticity (KBE) Simulator

An interactive, browser-based supply-chain simulation tool modeling domino shortages and inventory resilience using recurrence sequences and graph theory.

**[Launch Live Interactive Simulator](https://alienor-rauch.github.io/kinetic-buffer-elasticity/)**

---

## Overview & Motivation
Traditional *Just-in-Time* supply chains minimize inventory costs but remain vulnerable to cascading ("domino") disruptions when a single upstream supplier fails. **Kinetic Buffer Elasticity (KBE)** models how dynamic safety stocks ($B_0$) absorb production shocks across a directed manufacturing network.

## Mathematical Model
The network is modeled as a directed acyclic graph $G = (V, E)$, where each node $i \in V$ represents a production facility with stock $S_i(t)$ and output $P_i(t)$ at discrete time step $t$:

$$S_i(t+1) = \max\Big(0,\; \min\big(B_0,\; S_i(t) + \alpha \cdot (I_i(t) - D_i)\big)\Big)$$

* **$I_i(t)$**: Average inflow received from active upstream suppliers.
* **$D_i$**: Nominal production demand of facility $i$.
* **KBE Resilience Score**: Ratio of total sustained network output relative to nominal capacity during a localized shock.

## How to Use
1. Open the **[Live Simulator](https://alienor-rauch.github.io/kinetic-buffer-elasticity/)**.
2. Adjust the **Buffer Reserve Level ($B_0$)** slider to set initial safety stocks.
3. **Click on any factory node** to trigger or repair a production shock and observe real-time propagation across downstream facilities.


