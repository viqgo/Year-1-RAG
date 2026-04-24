# Seminar 6 solutions

```markdown
# Seminar 6

## Question 1

### Demand Equation
- **\( Q_d = 100 - 2p \)**
  - Solving monopoly problems is often easier when expressing \( p \) as a function of \( Q \).
  - Rearranging: \( 2p = 100 - Q \)
  - Solving for \( p \): 
    \[
    p = 50 - 0.5Q
    \]

### (a) Calculate Profits
- **Profit Function:** \( \text{Profits} = p(Q) \cdot Q - TC(Q) \)
  - Given:
    - \( p(Q) = 50 - 0.5Q \)
    - \( TC(Q) = 20Q + 2Q^2 \)

- **Profit Calculation:**
  \[
  \text{Profits} = (50 - 0.5Q) \cdot Q - (20Q + 2Q^2)
  \]
  \[
  \text{Profits} = 50Q - 0.5Q^2 - 20Q - 2Q^2
  \]
  - Rearrange as: **Revenue (Rev) and Total Cost (TC)**
    - Rev: \( 50Q - 0.5Q^2 \)
    - TC: \( 20Q + 2Q^2 \)

- **Optimization:**
  \[
  \frac{\partial \text{Profits}}{\partial Q} = 0 \rightarrow 50 - Q - 20 - 4Q = 0
  \]
  - Solving gives \( Q_{\text{mon}} = 6 \)

- **Price Calculation:**
  \[
  p = 50 - 0.5Q = 50 - 0.5 \times 6 = 47
  \]

### (b) Competitive Market
- **Condition:** \( p = \text{MC} \)
  - Given:
    - \( MC \) is the derivative of \( TC \)
    - Solve for \( Q \) where \( p = MC \)

- **Calculation:**
  \[
  50 - 0.5Q = 20 + 4Q 
  \]
  \[
  4.5Q = 30 \rightarrow Q = 6.67
  \]

- **Price Calculation:**
  \[
  p = 50 - 0.5 \times 6.67 = 46.7
  \]

### (c) Graph Analysis
- **Graph Description:**
  - Includes price and quantity axes.
  - **Demand Curve**: \( p(Q) = 50 - 0.5Q \)
  - **Marginal Revenue (MR)** intersects at quantity for monopoly \( Q_{\text{mon}} = 6 \).
  - **Marginal Cost (MC)** calculated for \( Q = 6 \) and \( Q = 6.67 \).
  
- **Welfare Loss Calculation (WL):**
  - Shaded area representing Deadweight Loss.
  \[
  WL = \frac{3 \times 0.67}{2}
  \]
```

---

```markdown
### Unique Price - No Discrimination: Question 2

#### a) Just One Market

- **Objective**: Determine the equilibrium price and quantity without price discrimination.

- **Price Equations**:
  - **US Market**: 
    - Equation: \( P_{\text{US}} = 100 - 2Q_{\text{US}} \)
    - Rearranged: \( Q_{\text{US}} = \frac{100 - P_{\text{US}}}{2} = 50 - 0.5P \)
  
  - **Canada Market**:
    - Equation: \( P_{\text{CAN}} = 80 - 4Q_{\text{CAN}} \)
    - Rearranged: \( Q_{\text{CAN}} = \frac{80 - P_{\text{CAN}}}{4} = 20 - 0.25P \)

- **Total Quantity**:
  - \( Q_T = Q_{\text{US}} + Q_{\text{CAN}} = 50 - 0.5P + 20 - 0.25P \)
  - Simplified: \( Q_T = 70 - 0.75P \)
  
- **Price in terms of total quantity**:
  - \( P = \frac{70 - Q}{0.75} \)

- **Profit Function**:
  - \( \text{Profits} = \left( \frac{70 - Q}{0.75} \right) \cdot Q - (50 + 10Q) \)

- **Maximization**: Differentiate profit in respect to \( Q \):
  - \( \frac{\partial \text{Profits}}{\partial Q} = 0 \)
  - Equation: \( \frac{70}{0.75} - \frac{2Q}{0.75} - 10 = 0 \)
  - Solving: \( 70 - 2Q - 7.5 = 0 \)
  - Solution: \( Q = 31.25 \)
  - Price: \( P = \frac{70 - 31.25}{0.25} = 51.7 \)

#### b) If You Can Discriminate, \( P_{\text{US}} \) and \( P_{\text{CAN}} \) are Different

- **Profit Function with Discrimination**:
  - \( \text{Profits} = P_{\text{US}} \cdot Q_{\text{US}} + P_{\text{CAN}} \cdot Q_{\text{CAN}} - TC \)
  - Substituting:
    - \( \text{Profits} = (100 - 2Q_{\text{US}})Q_{\text{US}} + (80 - 4Q_{\text{CAN}})Q_{\text{CAN}} - (50 - 10Q_{\text{US}} - 10Q_{\text{CAN}}) \)
```

---

```markdown
## Profit Maximization with Two Variables

**Profit Function:**
\[ \text{Profits} = 100Q_{\text{us}} - 2Q_{\text{us}}^2 + 80Q_{\text{can}} - 4Q_{\text{can}}^2 - 50 - 10Q_{\text{us}} - 10Q_{\text{can}} \]

**Finding Profit Maximization:**

- **Partial Derivatives:**

  \[
  \frac{\partial \text{Profit}}{\partial Q_{\text{us}}} = 100 - 4Q_{\text{us}} - 10 = 0 
  \]

  \[
  \Rightarrow Q_{\text{us}} = \frac{90}{4} = 22.5
  \]

  \[
  P_{\text{us}} = 100 - 2 \times 22.5 = 55
  \]

  \[
  \frac{\partial \text{Profit}}{\partial Q_{\text{can}}} = 80 - 8Q_{\text{can}} - 10 = 0 
  \]

  \[
  \Rightarrow Q_{\text{can}} = \frac{70}{8} = 8.75
  \]

  \[
  P_{\text{can}} = 80 - 4 \times 8.75 = 45
  \]

## Elasticity Calculations

- **US Elasticity (\(\epsilon_{\text{p}}\)):**
  \[
  \epsilon_{\text{p}} = \frac{\partial Q_{\text{us}}}{\partial P_{\text{us}}} \cdot \frac{P_{\text{us}}}{Q_{\text{us}}} = -\frac{1}{2} \cdot \frac{55}{22.5}
  \]

- **Canada Elasticity (\(\epsilon_{\text{p}}\)):**
  \[
  \epsilon_{\text{p}} = \frac{\partial Q_{\text{can}}}{\partial P_{\text{can}}} \cdot \frac{P_{\text{can}}}{Q_{\text{can}}} = -\frac{1}{4} \cdot \frac{45}{8.75}
  \]

## Question 3 - Externalities

### a) Free Market
- **Equilibrium Condition:** 
  \[
  \text{MPB} = \text{MPC}
  \]

  \[
  100 - Q = 20 + Q
  \]

  \[
  2Q = 80 \Rightarrow Q_{\text{market}} = 40
  \]

### b) Social Optimum
- **With External Costs:** 
  - External cost is marginal, per unit.

  \[
  \text{MPB} = \text{MPC} + \text{external cost}
  \]

  \[
  100 - Q = 20 + Q + 20
  \]

  - **Marginal External Cost:** Given as 20.

  \[
  60 = 2Q \Rightarrow Q_{\text{soc}} = 30
  \]

### c) Tax for Externality
- **Tax equals 50% of External Cost:** 

  \[
  = 0.5 \times 20 = 10
  \]

- **Include Tax in Equation:** 

  \[
  \text{MPB} = \text{MPC} + \text{tax}
  \]

  \[
  100 - Q = 20 + 10 + Q
  \]

  \[
  2Q = 70 \Rightarrow Q = 35
  \]

**Conclusion:** Solve the externality partially.
```

---

```markdown
# Positive Externality

## Question 9

### a) Free-market

- **Equation**: 
  - MPB = MPC
  - \(500 - 0.5Q = 50 + 0.5Q\)

- **Solution**: 
  - \(Q_{\text{market}} = 450\)

### b) Social Optimum

- **Equation**: 
  - MPB = MPC + Positive Marginal Externality
  - \(800 - 0.5Q = 50 + 0.5Q + 0.2Q\)

- **Solution**: 
  - \(0.8Q = 450\)
  - \(Q_{\text{social opt}} = \frac{450}{0.8} = 562.5\)

**Note**: External benefit shown affecting the social optimum quantity.

---

## Question 5

### Graph Explanation

- **Axes**:
  - Vertical axis: Price 
  - Horizontal axis: Quantity

- **Curves**:
  - MC: Marginal Cost
  - ATC: Average Total Cost
  - AVC: Average Variable Cost

- **Key Point**: Price between AVC and ATC means losses.

### Price Conditions:

- \(P < AVC\) → No production
- \(P > ATC\) → Profits

### Long-Run Equilibrium:

- Losses lead to firms exiting → \( \downarrow S \) → \( \uparrow P \)
- Losses continue until \( P = ATC \)

### Market Type:

- **Not competitive**: There is product differentiation.
```

---

```markdown
## Subsidy Calculation

- Equation: 
  \[
  40,000 - 8P_d = 6,000 + 2P_s 
  \]
  
- Rearranging:
  \[
  40,000 - 6,000 - 2,000 = 10P_d 
  \]

- Solving for \( P_d \):
  \[
  P_d = 3,200 
  \]
  
- Therefore, \( P_s = 4,200 \)

### New Quantity
- Equation:
  \[
  Q_s = 6,000 + 2P_s = 6,000 + 2 \times 4,200 = 14,400
  \]

### Welfare Loss (WL)
- Formula:
  \[
  WL = \frac{{\text{Subsidy} \times (Q_1 - Q_2)}}{2}
  \]

- Calculation:
  \[
  WL = \frac{{1,000 \times (14,400 - 12,800)}}{2}
  \]

---

## Question 7

- **Tax Impact on Elasticity**
  - The tax affects mostly the **inelastic** side. Supply is inelastic.

### Graph Analysis

- **Axes**:
  - X-axis: Quantity (Q)
  - Y-axis: Price (P)

- **Key Points**:
  - \( P_1 \) (Initial price), \( P_2 \) (New price after tax)
  - \( Q_1 \) (Initial quantity), \( Q_2 \) (New quantity after tax)
  
- **Highlights**:
  - Huge drop in price received by producers due to the tax.
  - Supply shifts vertically reflecting the subsidy effect.

```

---

```markdown
# Study Notes

## Question 6

### a) Equilibrium Price and Quantity

- **Demand and Supply Equality:**
  - `Qd = Qs`

  \[
  40,000 - 8p = 6,000 + 2p
  \]

  - Solve for `p`:
  
  \[
  10p = 34,000 \rightarrow p = 3,400
  \]

  - Calculate `Q` using `p`:
  
  \[
  Q = 6,000 + 2 \times 3,400 = 12,800
  \]

  *Equilibrium price (`p`) is 3,400 and quantity (`Q`) is 12,800.*

- **Consumer Surplus (CS):**
  - Formula:

  \[
  CS = \frac{(5,000 - 3,400) \times 12,800}{2}
  \]

- **Producer Surplus (PS):**
  - Formula:

  \[
  PS = \frac{(6,000 + 12,800) \times 3,400}{2}
  \]

### Diagram

- **Supply and Demand Graph:**
  - Shows equilibrium points with price (`p`) on the vertical axis and quantity (`Q`) on the horizontal axis.
  - **CS (Consumer Surplus)**: area above price level and below the demand curve.
  - **PS (Producer Surplus)**: area above the supply curve and below the price level.

### b) Elasticity of Demand Calculation

- Prices and Quantities:
  - `p = 3,400, Qd = 12,800`
  - `p = 4,250, Qd = 6,000`

- **Elasticity of Demand (`E_d`):**

  \[
  E_d = \frac{\frac{6,000 - 12,800}{12,800} \times 100}{\frac{4,250 - 3,400}{3,400} \times 100}
  \]

  - Percent Change in Quantity:
  
  \[
  = \frac{-53.13\%}{+25\%}
  \]

  - Result:
  
  \[
  E_d = -2.12
  \]

**Note:** The elasticity indicates how sensitive the quantity demanded is to price changes.
```
