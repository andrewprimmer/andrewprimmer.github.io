/* End-of-lecture exercises for ACCA PM Performance Management.
   Each lecture page has <div id="acct-ex" data-lecture="N">. Question types:
   mcq (choose one), match (pair each item), order (put steps in sequence),
   sort (put each item in a category) and num (enter a number).
   Progress is kept in this browser's localStorage. */
(function () {
  "use strict";

  var POOL = {};

  var DATA = {
 "1": [
  {
   "type": "sort",
   "q": "Strategic, tactical or operational information at Arden?",
   "cats": [
    "Strategic",
    "Tactical",
    "Operational"
   ],
   "items": [
    [
     "Whether to build a second factory",
     0
    ],
    [
     "Monthly overtime by department",
     1
    ],
    [
     "This shift's rejected tubs",
     2
    ],
    [
     "Quarterly sales by region",
     1
    ],
    [
     "Entering the French market",
     0
    ]
   ],
   "why": "Strategic is long term and for the board; tactical is medium term; operational is detailed and immediate.",
   "video": "1.1"
  },
  {
   "type": "match",
   "q": "Match each system to what it does.",
   "pairs": [
    [
     "Transaction processing system",
     "Records routine events such as sales"
    ],
    [
     "Management information system",
     "Regular summary reports for managers"
    ],
    [
     "Executive information system",
     "Board dashboard with drill-down"
    ],
    [
     "ERP system",
     "One shared database across functions"
    ]
   ],
   "why": "Transactions feed summaries, which feed the board's view; ERP joins them on one database.",
   "video": "1.2"
  },
  {
   "type": "mcq",
   "q": "Which is an external source of information?",
   "opts": [
    "The payroll system",
    "Government inflation statistics",
    "The fixed asset register",
    "Production schedules"
   ],
   "a": 1,
   "why": "Government statistics come from outside the organisation.",
   "video": "1.3"
  },
  {
   "type": "num",
   "q": "A report costs $6,000 a year to produce. It is expected to improve decisions by $9,500 a year. What is the net value of the report?",
   "a": 3500,
   "unit": "$",
   "why": "Value 9,500 − cost 6,000 = 3,500, so the report is worth keeping.",
   "video": "1.3"
  },
  {
   "type": "sort",
   "q": "Physical, logical or procedural control?",
   "cats": [
    "Physical",
    "Logical",
    "Procedural"
   ],
   "items": [
    [
     "Locked server room",
     0
    ],
    [
     "Passwords and access rights",
     1
    ],
    [
     "Nightly backups",
     2
    ],
    [
     "Firewall",
     1
    ],
    [
     "Staff training on phishing",
     2
    ]
   ],
   "why": "Physical protects hardware; logical controls access; procedural is rules people follow.",
   "video": "1.4"
  },
  {
   "type": "mcq",
   "q": "Which V of big data asks whether the data can be trusted?",
   "opts": [
    "Volume",
    "Velocity",
    "Variety",
    "Veracity"
   ],
   "a": 3,
   "why": "Veracity is about accuracy and trustworthiness.",
   "video": "1.5"
  },
  {
   "type": "order",
   "q": "Put the four kinds of analytics in order, from least to most advanced.",
   "items": [
    "Descriptive",
    "Diagnostic",
    "Predictive",
    "Prescriptive"
   ],
   "why": "What happened, why, what will happen, what to do.",
   "video": "1.6"
  },
  {
   "type": "mcq",
   "q": "A tool recommends the best production plan for next week. Which kind of analytics is this?",
   "opts": [
    "Descriptive",
    "Diagnostic",
    "Predictive",
    "Prescriptive"
   ],
   "a": 3,
   "why": "Recommending an action is prescriptive.",
   "video": "1.6"
  }
 ],
 "2": [
  {
   "type": "mcq",
   "q": "Why can absorption costing distort product costs today?",
   "opts": [
    "Overheads are small",
    "Many overheads are driven by activities, not labour hours",
    "Labour is the main cost",
    "Products are all identical"
   ],
   "a": 1,
   "why": "Set-ups, orders and inspections drive much of today's overhead.",
   "video": "2.1"
  },
  {
   "type": "match",
   "q": "Match each cost pool to a likely cost driver.",
   "pairs": [
    [
     "Machine set-ups",
     "Number of set-ups"
    ],
    [
     "Purchasing",
     "Number of purchase orders"
    ],
    [
     "Quality inspection",
     "Number of inspections"
    ],
    [
     "Despatch",
     "Number of despatches"
    ]
   ],
   "why": "Each driver is what causes the pool's cost.",
   "video": "2.2"
  },
  {
   "type": "order",
   "q": "Put the ABC steps in order.",
   "items": [
    "Identify the main activities",
    "Collect costs in cost pools",
    "Identify each pool's cost driver",
    "Calculate a rate per driver",
    "Charge products for the drivers they use"
   ],
   "why": "Activities, pools, drivers, rates, then charge.",
   "video": "2.2"
  },
  {
   "type": "num",
   "q": "Purchasing costs $360,000 and there are 1,800 purchase orders. What is the cost per order?",
   "a": 200,
   "unit": "$",
   "why": "360,000 ÷ 1,800 = 200.",
   "video": "2.3"
  },
  {
   "type": "num",
   "q": "Set-ups cost $2,500 each. Product Y uses 12 set-ups for 4,000 units. What is the set-up cost per unit of Y?",
   "a": 7.5,
   "tol": 0.01,
   "unit": "$",
   "why": "12 × 2,500 = 30,000; ÷ 4,000 = 7.50.",
   "video": "2.3"
  },
  {
   "type": "num",
   "q": "Overhead per unit is $45 under absorption costing and $72 under ABC. By how much was the product under-costed per unit?",
   "a": 27,
   "unit": "$",
   "why": "72 − 45 = 27.",
   "video": "2.4"
  },
  {
   "type": "sort",
   "q": "Benefit or limitation of ABC?",
   "cats": [
    "Benefit",
    "Limitation"
   ],
   "items": [
    [
     "More accurate product costs",
     0
    ],
    [
     "Costly to set up and run",
     1
    ],
    [
     "Shows what drives overheads",
     0
    ],
    [
     "Some costs have no clear driver",
     1
    ],
    [
     "Better pricing decisions",
     0
    ]
   ],
   "why": "ABC is more accurate but costly and still uses judgement.",
   "video": "2.5"
  },
  {
   "type": "num",
   "q": "Calls cost $15 each and engineer visits $110 each. A customer needs 4 calls and 2 visits. What is the ABC service cost?",
   "a": 280,
   "unit": "$",
   "why": "60 + 220 = 280.",
   "video": "2.6"
  }
 ],
 "3": [
  {
   "type": "num",
   "q": "Target price is $250 and the required profit is 24% of price. What is the target cost?",
   "a": 190,
   "unit": "$",
   "why": "250 × 0.76 = 190.",
   "video": "3.1"
  },
  {
   "type": "mcq",
   "q": "How does target costing differ from cost-plus pricing?",
   "opts": [
    "It adds a mark-up to cost",
    "It starts from the market price and works back to a cost",
    "It ignores profit",
    "It is used only after launch"
   ],
   "a": 1,
   "why": "Target costing is price minus margin.",
   "video": "3.1"
  },
  {
   "type": "num",
   "q": "Estimated cost is $132 and target cost is $118. What is the cost gap?",
   "a": 14,
   "unit": "$",
   "why": "132 − 118 = 14.",
   "video": "3.2"
  },
  {
   "type": "sort",
   "q": "Would each help close a cost gap without cutting what customers value?",
   "cats": [
    "Likely helps",
    "Likely harms value"
   ],
   "items": [
    [
     "Standard parts shared with other models",
     0
    ],
    [
     "Removing a feature customers rate highly",
     1
    ],
    [
     "Simpler assembly",
     0
    ],
    [
     "Cheaper internal brackets customers never see",
     0
    ],
    [
     "Thinner, noisier door insulation",
     1
    ]
   ],
   "why": "Value engineering cuts cost where customers won't notice.",
   "video": "3.2"
  },
  {
   "type": "match",
   "q": "Match each feature of services to its meaning.",
   "pairs": [
    [
     "Intangibility",
     "Nothing physical to see or own"
    ],
    [
     "Variability",
     "Each job is different"
    ],
    [
     "Simultaneity",
     "Produced as it is consumed"
    ],
    [
     "Perishability",
     "Cannot be stored"
    ]
   ],
   "why": "These make target costing harder in services.",
   "video": "3.3"
  },
  {
   "type": "order",
   "q": "Put the life-cycle stages in order.",
   "items": [
    "Development",
    "Introduction",
    "Growth",
    "Maturity",
    "Decline"
   ],
   "why": "From design to withdrawal.",
   "video": "3.4"
  },
  {
   "type": "num",
   "q": "A product's life-cycle costs are $4.8 million over 32,000 units. What is the life-cycle cost per unit?",
   "a": 150,
   "unit": "$",
   "why": "4,800,000 ÷ 32,000 = 150.",
   "video": "3.5"
  },
  {
   "type": "mcq",
   "q": "Roughly what share of life-cycle costs is committed at the design stage?",
   "opts": [
    "About 10%",
    "About 30%",
    "About 70–90%",
    "100%"
   ],
   "a": 2,
   "why": "Design locks in most of the cost.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "order",
   "q": "Put the five focusing steps in order.",
   "items": [
    "Identify the bottleneck",
    "Exploit the bottleneck",
    "Subordinate everything else",
    "Elevate the bottleneck",
    "Repeat the process"
   ],
   "why": "Goldratt's five steps.",
   "video": "4.1"
  },
  {
   "type": "num",
   "q": "A product sells for $150 and uses $60 of materials. What is its throughput per unit?",
   "a": 90,
   "unit": "$",
   "why": "150 − 60 = 90.",
   "video": "4.2"
  },
  {
   "type": "num",
   "q": "Throughput is $90 a unit and the product takes 0.15 hours on the bottleneck. What is the return per factory hour?",
   "a": 600,
   "unit": "$",
   "why": "90 ÷ 0.15 = 600.",
   "video": "4.2"
  },
  {
   "type": "num",
   "q": "Return per factory hour is $600 and cost per factory hour is $480. What is the TPAR?",
   "a": 1.25,
   "tol": 0.01,
   "unit": "",
   "why": "600 ÷ 480 = 1.25.",
   "video": "4.2"
  },
  {
   "type": "mcq",
   "q": "When there is one bottleneck, products should be ranked by…",
   "opts": [
    "Contribution per unit",
    "Throughput per unit",
    "Throughput per bottleneck hour",
    "Selling price"
   ],
   "a": 2,
   "why": "The bottleneck hour is the scarce resource.",
   "video": "4.3"
  },
  {
   "type": "sort",
   "q": "Which kind of environmental cost?",
   "cats": [
    "Conventional",
    "Contingent",
    "Image"
   ],
   "items": [
    [
     "Electricity bill",
     0
    ],
    [
     "Possible clean-up of contaminated land",
     1
    ],
    [
     "Local protest about lorries",
     2
    ],
    [
     "Water charges",
     0
    ],
    [
     "Future fine for a spill",
     1
    ]
   ],
   "why": "Conventional is visible now; contingent may arise; image is reputation.",
   "video": "4.4"
  },
  {
   "type": "num",
   "q": "600 tonnes of material go in. 510 tonnes become product and 55 are recycled. How many tonnes are waste?",
   "a": 35,
   "unit": "",
   "why": "600 − 510 − 55 = 35.",
   "video": "4.5"
  },
  {
   "type": "match",
   "q": "Match each EMA technique to what it does.",
   "pairs": [
    [
     "Input-output analysis",
     "Balances physical inputs with outputs"
    ],
    [
     "Flow cost accounting",
     "Costs each material flow, including waste"
    ],
    [
     "Environmental ABC",
     "Charges environmental costs by driver"
    ],
    [
     "Life-cycle costing",
     "Counts costs from design to disposal"
    ]
   ],
   "why": "The four techniques named in B5b.",
   "video": "4.6"
  }
 ],
 "5": [
  {
   "type": "sort",
   "q": "Relevant or irrelevant to a new decision?",
   "cats": [
    "Relevant",
    "Irrelevant"
   ],
   "items": [
    [
     "Extra materials to be bought",
     0
    ],
    [
     "Depreciation",
     1
    ],
    [
     "A survey already paid for",
     1
    ],
    [
     "Contribution lost on other work",
     0
    ],
    [
     "Head office costs that won't change",
     1
    ]
   ],
   "why": "Only future, incremental cash flows are relevant.",
   "video": "5.1"
  },
  {
   "type": "num",
   "q": "Material is used regularly. It cost $15 a kg and now costs $18 a kg to replace. What is the relevant cost of 400 kg?",
   "a": 7200,
   "unit": "$",
   "why": "Replacement cost: 400 × 18 = 7,200.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Material in stock is not used regularly. It cost $2,000, can be sold for $650, or can replace other material worth $500. What is its relevant cost?",
   "a": 650,
   "unit": "$",
   "why": "The higher of resale ($650) and other use ($500).",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Labour is scarce: wage $20 an hour, and each hour taken from other work loses $25 of contribution (after wages). What is the relevant cost of 100 hours?",
   "a": 4500,
   "unit": "$",
   "why": "(20 + 25) × 100 = 4,500.",
   "video": "5.3"
  },
  {
   "type": "num",
   "q": "Variable cost to make is $31, buy price $36. Buying saves $40,000 of fixed costs. Annual volume is 6,000 units. How much better off is the company if it buys? (Enter a negative number if worse off.)",
   "a": 10000,
   "unit": "$",
   "why": "Extra buying cost 6,000 × 5 = 30,000; saving 40,000; better off by 10,000.",
   "video": "5.4"
  },
  {
   "type": "mcq",
   "q": "When deciding whether to process a joint product further, the joint costs are…",
   "opts": [
    "Relevant",
    "Irrelevant",
    "Relevant if they are variable",
    "Shared by sales value"
   ],
   "a": 1,
   "why": "They are incurred before split-off whatever happens.",
   "video": "5.5"
  },
  {
   "type": "num",
   "q": "A product sells for $40,000 at split-off or $62,000 after further processing costing $18,000. What is the gain from processing further?",
   "a": 4000,
   "unit": "$",
   "why": "22,000 extra revenue − 18,000 cost = 4,000.",
   "video": "5.5"
  },
  {
   "type": "num",
   "q": "A division has contribution of $180,000, its own avoidable fixed costs of $130,000, and $70,000 of head office costs. By how much would profit fall if it closed?",
   "a": 50000,
   "unit": "$",
   "why": "Lose 180,000, save 130,000: profit falls by 50,000.",
   "video": "5.6"
  }
 ],
 "6": [
  {
   "type": "num",
   "q": "A product sells for $60 with variable cost $36. Fixed costs are $144,000. What is the break-even point in units?",
   "a": 6000,
   "unit": "",
   "why": "Contribution 24; 144,000 ÷ 24 = 6,000.",
   "video": "6.1"
  },
  {
   "type": "num",
   "q": "Budgeted sales are 8,000 units and break-even is 6,000 units. What is the margin of safety as a percentage of budget?",
   "a": 25,
   "tol": 0.1,
   "unit": "%",
   "why": "2,000 ÷ 8,000 = 25%.",
   "video": "6.1"
  },
  {
   "type": "num",
   "q": "Contribution is $24 on a price of $60. What is the C/S ratio as a percentage?",
   "a": 40,
   "tol": 0.1,
   "unit": "%",
   "why": "24 ÷ 60 = 40%.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "Fixed costs are $144,000, contribution is $24 a unit, and the target profit is $48,000. How many units must be sold?",
   "a": 8000,
   "unit": "",
   "why": "(144,000 + 48,000) ÷ 24 = 8,000.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "Products sell 1 : 2. Contribution is $40 for A and $25 for B. Fixed costs are $180,000. How many units of B are sold at break-even?",
   "a": 4000,
   "unit": "",
   "why": "Mix contribution 90; 2,000 mixes; B = 4,000.",
   "video": "6.3"
  },
  {
   "type": "mcq",
   "q": "If the sales mix moves towards products with higher C/S ratios, break-even revenue…",
   "opts": [
    "Rises",
    "Falls",
    "Is unchanged",
    "Doubles"
   ],
   "a": 1,
   "why": "Each dollar of sales earns more contribution.",
   "video": "6.4"
  },
  {
   "type": "match",
   "q": "Match each chart to what it shows.",
   "pairs": [
    [
     "Break-even chart",
     "Revenue and total cost lines"
    ],
    [
     "Contribution chart",
     "Variable cost drawn first, contribution visible"
    ],
    [
     "P/V chart",
     "Profit or loss against sales"
    ],
    [
     "Multi-product P/V chart",
     "Products added in order of C/S ratio"
    ]
   ],
   "why": "Three standard charts, plus the multi-product version.",
   "video": "6.5"
  },
  {
   "type": "sort",
   "q": "Is each an assumption of CVP analysis?",
   "cats": [
    "Assumption",
    "Not an assumption"
   ],
   "items": [
    [
     "Fixed costs are constant",
     0
    ],
    [
     "Price falls as volume rises",
     1
    ],
    [
     "The sales mix is constant",
     0
    ],
    [
     "Inventory levels change",
     1
    ],
    [
     "Variable cost per unit is constant",
     0
    ]
   ],
   "why": "CVP assumes straight lines, a constant mix and production = sales.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "num",
   "q": "A product earns $60 of contribution and uses 1.5 kg of a scarce material. What is its contribution per kg?",
   "a": 40,
   "unit": "$",
   "why": "60 ÷ 1.5 = 40.",
   "video": "7.1"
  },
  {
   "type": "mcq",
   "q": "When one resource is scarce, products should be ranked by…",
   "opts": [
    "Contribution per unit",
    "Selling price",
    "Contribution per unit of the scarce resource",
    "Profit per unit"
   ],
   "a": 2,
   "why": "That maximises total contribution from the scarce resource.",
   "video": "7.1"
  },
  {
   "type": "num",
   "q": "Buying a part costs $14 more than making it and saves 0.35 machine hours. What is the extra cost per machine hour saved?",
   "a": 40,
   "unit": "$",
   "why": "14 ÷ 0.35 = 40.",
   "video": "7.2"
  },
  {
   "type": "order",
   "q": "Put the steps of graphical linear programming in order.",
   "items": [
    "Define the variables",
    "Write the objective function",
    "Write the constraints",
    "Draw the graph and feasible region",
    "Find the optimal corner"
   ],
   "why": "Formulate, then draw, then solve.",
   "video": "7.3"
  },
  {
   "type": "num",
   "q": "The constraint 5X + 2Y ≤ 1,000 is plotted. Where does it meet the X axis?",
   "a": 200,
   "unit": "",
   "why": "Set Y = 0: X = 200.",
   "video": "7.4"
  },
  {
   "type": "num",
   "q": "Solve 2X + 3Y = 1,200 and 2X + Y = 800. What is Y?",
   "a": 200,
   "unit": "",
   "why": "Subtract: 2Y = 400, Y = 200.",
   "video": "7.5"
  },
  {
   "type": "num",
   "q": "Contribution at the optimum is $50,000. With one extra labour hour it becomes $50,012. What is the shadow price of labour?",
   "a": 12,
   "unit": "$",
   "why": "50,012 − 50,000 = 12.",
   "video": "7.6"
  },
  {
   "type": "mcq",
   "q": "A non-binding constraint at the optimum has…",
   "opts": [
    "A positive shadow price and no slack",
    "A zero shadow price and some slack",
    "A negative shadow price",
    "No effect on the feasible region"
   ],
   "a": 1,
   "why": "Spare capacity is worth nothing extra.",
   "video": "7.6"
  }
 ],
 "8": [
  {
   "type": "num",
   "q": "Price falls by 4% and demand rises by 10%. What is the price elasticity of demand?",
   "a": 2.5,
   "tol": 0.01,
   "unit": "",
   "why": "10 ÷ 4 = 2.5 (elastic).",
   "video": "8.1"
  },
  {
   "type": "mcq",
   "q": "If demand is inelastic, a price rise will…",
   "opts": [
    "Lower revenue",
    "Raise revenue",
    "Leave revenue unchanged",
    "Make demand zero"
   ],
   "a": 1,
   "why": "Demand falls by a smaller percentage than price rises.",
   "video": "8.1"
  },
  {
   "type": "num",
   "q": "Each $5 rise in price cuts demand by 250 units. What is b in P = a − bQ?",
   "a": 0.02,
   "tol": 0.0001,
   "unit": "",
   "why": "5 ÷ 250 = 0.02.",
   "video": "8.2"
  },
  {
   "type": "num",
   "q": "At $120 demand is 3,000 and b = 0.02. What is a?",
   "a": 180,
   "unit": "$",
   "why": "120 + 0.02 × 3,000 = 180.",
   "video": "8.2"
  },
  {
   "type": "num",
   "q": "P = 180 − 0.02Q and marginal cost is $60. What is the profit-maximising price?",
   "a": 120,
   "unit": "$",
   "why": "MR = 180 − 0.04Q = 60 → Q = 3,000; P = 180 − 60 = 120.",
   "video": "8.3"
  },
  {
   "type": "num",
   "q": "Variable cost is $50, fixed cost per unit $20, and the price is full cost plus 40%. What is the price?",
   "a": 98,
   "unit": "$",
   "why": "70 × 1.4 = 98.",
   "video": "8.4"
  },
  {
   "type": "match",
   "q": "Match each pricing strategy to its description.",
   "pairs": [
    [
     "Skimming",
     "High launch price, lowered over time"
    ],
    [
     "Penetration",
     "Low launch price to win share"
    ],
    [
     "Complementary pricing",
     "Cheap product, dear refills"
    ],
    [
     "Price discrimination",
     "Different prices in separate markets"
    ]
   ],
   "why": "The main strategies in C4g.",
   "video": "8.5"
  },
  {
   "type": "mcq",
   "q": "What is the minimum price for a one-off order?",
   "opts": [
    "Full cost plus mark-up",
    "Total relevant cost",
    "Variable cost only",
    "Market price"
   ],
   "a": 1,
   "why": "Below relevant cost, the order reduces profit.",
   "video": "8.6"
  }
 ],
 "9": [
  {
   "type": "num",
   "q": "Outcomes are $40,000 (p 0.25), $20,000 (p 0.5) and −$10,000 (p 0.25). What is the expected value?",
   "a": 17500,
   "unit": "$",
   "why": "10,000 + 10,000 − 2,500 = 17,500.",
   "video": "9.2"
  },
  {
   "type": "match",
   "q": "Match each decision-maker to the rule that suits them.",
   "pairs": [
    [
     "Risk seeker",
     "Maximax"
    ],
    [
     "Risk averse",
     "Maximin"
    ],
    [
     "Risk neutral",
     "Expected value"
    ],
    [
     "Fears missing out",
     "Minimax regret"
    ]
   ],
   "why": "Each rule reflects an attitude to risk.",
   "video": "9.1"
  },
  {
   "type": "mcq",
   "q": "Payoffs: A 500/100, B 300/250, C 400/150. Which option does maximin choose?",
   "opts": [
    "A",
    "B",
    "C",
    "None"
   ],
   "a": 1,
   "why": "Worst outcomes 100, 250, 150: B has the best worst.",
   "video": "9.3"
  },
  {
   "type": "num",
   "q": "In a state, the best payoff is $900 and you chose an option paying $650. What is the regret?",
   "a": 250,
   "unit": "$",
   "why": "900 − 650 = 250.",
   "video": "9.3"
  },
  {
   "type": "mcq",
   "q": "When rolling back a decision tree, at a decision node you…",
   "opts": [
    "Take the expected value",
    "Take the best branch",
    "Add all branches",
    "Multiply by probability"
   ],
   "a": 1,
   "why": "Decision nodes take the best branch; chance nodes take the EV.",
   "video": "9.4"
  },
  {
   "type": "num",
   "q": "EV with perfect information is $1,016,000 and the best EV without it is $788,000. What is the value of perfect information?",
   "a": 228000,
   "unit": "$",
   "why": "1,016,000 − 788,000 = 228,000.",
   "video": "9.5"
  },
  {
   "type": "num",
   "q": "Profit is $90,000 and total fixed costs are $360,000. By what percentage can fixed costs rise before profit is zero?",
   "a": 25,
   "unit": "%",
   "why": "90 ÷ 360 = 25%.",
   "video": "9.6"
  },
  {
   "type": "order",
   "q": "Put the steps of a Monte Carlo simulation in order.",
   "items": [
    "Set a probability distribution for each variable",
    "Assign random number ranges",
    "Draw random numbers for many runs",
    "Analyse the distribution of outcomes"
   ],
   "why": "Distribution, ranges, runs, analysis.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "num",
   "q": "High: 2,400 units, $58,000. Low: 1,600 units, $46,000. What is the fixed cost?",
   "a": 22000,
   "unit": "$",
   "why": "VC = 12,000 ÷ 800 = 15; 58,000 − 36,000 = 22,000.",
   "video": "10.4"
  },
  {
   "type": "match",
   "q": "Match each budget to its description.",
   "pairs": [
    [
     "Incremental",
     "Last year plus adjustments"
    ],
    [
     "Zero-based",
     "Every cost justified from zero"
    ],
    [
     "Rolling",
     "A new period added as each ends"
    ],
    [
     "Flexible",
     "Adjusted to actual activity"
    ]
   ],
   "why": "The main budget types in D1c.",
   "video": "10.3"
  },
  {
   "type": "sort",
   "q": "Advantage of imposed or participative budgeting?",
   "cats": [
    "Imposed",
    "Participative"
   ],
   "items": [
    [
     "Quick to prepare",
     0
    ],
    [
     "Uses local knowledge",
     1
    ],
    [
     "Fits the overall strategy",
     0
    ],
    [
     "Builds ownership",
     1
    ],
    [
     "Less room for slack",
     0
    ]
   ],
   "why": "Imposed is quick and strategic; participative motivates and uses local knowledge.",
   "video": "10.1"
  },
  {
   "type": "num",
   "q": "Budget: 1,800 units, variable cost $300 a unit. Actual: 1,500 units with variable cost $462,000. What is the variable cost variance in $ (adverse as a positive number)?",
   "a": 12000,
   "unit": "$",
   "why": "Flexed 1,500 × 300 = 450,000; actual 462,000: 12,000 adverse.",
   "video": "10.2"
  },
  {
   "type": "mcq",
   "q": "Which budget is most suitable for discretionary costs such as marketing?",
   "opts": [
    "Incremental",
    "Zero-based",
    "Fixed",
    "Rolling"
   ],
   "a": 1,
   "why": "ZBB makes each discretionary activity justify itself.",
   "video": "10.2"
  },
  {
   "type": "num",
   "q": "Trend = 4,200 + 50t. Quarter 16 is a Q4 with a seasonal variation of +400. What is the forecast?",
   "a": 5400,
   "unit": "",
   "why": "4,200 + 800 + 400 = 5,400.",
   "video": "10.5"
  },
  {
   "type": "num",
   "q": "First batch 500 hours, 80% learning curve. What is the total time for 4 batches?",
   "a": 1280,
   "unit": "hours",
   "why": "Average 500 × 0.8 × 0.8 = 320; × 4 = 1,280.",
   "video": "10.6"
  },
  {
   "type": "num",
   "q": "Using y = ax^b with a = 500 and b = −0.3219, the total for 10 batches is 2,382.55 hours and for 9 batches 2,218.27 hours. How long does the 10th batch take?",
   "a": 164.28,
   "tol": 0.05,
   "unit": "hours",
   "why": "2,382.55 − 2,218.27 = 164.28.",
   "video": "10.6"
  }
 ],
 "11": [
  {
   "type": "match",
   "q": "Match each standard to its description.",
   "pairs": [
    [
     "Ideal",
     "Perfect conditions, no waste"
    ],
    [
     "Attainable",
     "Efficient, with normal allowances"
    ],
    [
     "Current",
     "Based on today's conditions"
    ],
    [
     "Basic",
     "Unchanged over a long period"
    ]
   ],
   "why": "The four types of standard in D3a.",
   "video": "11.1"
  },
  {
   "type": "num",
   "q": "Standard rate $18 an hour. 3,200 hours were paid and 3,100 worked. What is the idle time variance (adverse as a positive number)?",
   "a": 1800,
   "unit": "$",
   "why": "100 idle hours × $18 = 1,800 A.",
   "video": "11.2"
  },
  {
   "type": "num",
   "q": "Std hours for actual output 3,000; hours worked 3,100; standard rate $18. What is the efficiency variance (adverse as a positive number)?",
   "a": 1800,
   "unit": "$",
   "why": "100 × 18 = 1,800 A.",
   "video": "11.2"
  },
  {
   "type": "num",
   "q": "Standard mix 50% A ($4/kg) and 50% B ($2/kg). Actual input 1,000 kg: A 450 kg, B 550 kg. What is the mix variance (favourable as a positive number)?",
   "a": 100,
   "unit": "$",
   "why": "Std mix 500/500. A 50 less × 4 = 200 F; B 50 more × 2 = 100 A; net 100 F.",
   "video": "11.3"
  },
  {
   "type": "num",
   "q": "Standard input for actual output is 21,250 kg; actual input 22,000 kg; average standard price $3.50 a kg. What is the yield variance (adverse as a positive number)?",
   "a": 2625,
   "unit": "$",
   "why": "750 × 3.50 = 2,625 A.",
   "video": "11.4"
  },
  {
   "type": "mcq",
   "q": "A favourable mix variance together with an adverse yield variance most likely means…",
   "opts": [
    "Higher prices were paid",
    "A cheaper mix that produced less output",
    "Fewer units were sold",
    "Labour was more efficient"
   ],
   "a": 1,
   "why": "Substituting cheaper materials often reduces yield or quality.",
   "video": "11.4"
  },
  {
   "type": "num",
   "q": "Budget mix 25% X (contribution $40) and 75% Y ($20). Actual sales: X 300, Y 700. What is the sales mix variance (favourable as a positive number)?",
   "a": 1000,
   "unit": "$",
   "why": "Budget mix of 1,000: X 250, Y 750. X +50 × 40 = 2,000 F; Y −50 × 20 = 1,000 A; net 1,000 F.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "Budget 2,400 units with total contribution $384,000. Actual sales 2,200 units. What is the sales quantity variance (adverse as a positive number)?",
   "a": 32000,
   "unit": "$",
   "why": "Average $160; 200 × 160 = 32,000 A.",
   "video": "11.6"
  }
 ],
 "12": [
  {
   "type": "sort",
   "q": "Planning or operational variance?",
   "cats": [
    "Planning",
    "Operational"
   ],
   "items": [
    [
     "A world steel price rise",
     0
    ],
    [
     "The buyer negotiating a discount",
     1
    ],
    [
     "A fall in total market demand",
     0
    ],
    [
     "Losing market share to a rival",
     1
    ],
    [
     "Workers wasting material",
     1
    ]
   ],
   "why": "Planning variances come from things outside management's control; operational from their actions.",
   "video": "12.1"
  },
  {
   "type": "num",
   "q": "Standard price $5, revised price $5.60, actual quantity 18,600 kg. What is the planning price variance (adverse as a positive number)?",
   "a": 11160,
   "unit": "$",
   "why": "0.60 × 18,600 = 11,160 A.",
   "video": "12.2"
  },
  {
   "type": "num",
   "q": "Revised price $5.60, actual price $5.50, 18,600 kg. What is the operational price variance (favourable as a positive number)?",
   "a": 1860,
   "unit": "$",
   "why": "0.10 × 18,600 = 1,860 F.",
   "video": "12.2"
  },
  {
   "type": "num",
   "q": "Original standard 2,000 hours, revised for learning 768 hours, rate $20. What is the planning efficiency variance (favourable as a positive number)?",
   "a": 24640,
   "unit": "$",
   "why": "1,232 × 20 = 24,640 F.",
   "video": "12.3"
  },
  {
   "type": "num",
   "q": "Budget 5% of a 36,000 market; actual market 32,000; contribution $150. What is the market size variance (adverse as a positive number)?",
   "a": 30000,
   "unit": "$",
   "why": "(1,600 − 1,800) × 150 = 30,000 A.",
   "video": "12.4"
  },
  {
   "type": "num",
   "q": "Revised expected sales 1,600; actual sales 1,500; contribution $150. What is the market share variance (adverse as a positive number)?",
   "a": 15000,
   "unit": "$",
   "why": "100 × 150 = 15,000 A.",
   "video": "12.4"
  },
  {
   "type": "mcq",
   "q": "Which is the best safeguard against managers manipulating revised standards?",
   "opts": [
    "Revise only adverse variances",
    "Let each manager set their own revision",
    "Independent revision based on external evidence",
    "Never revise standards"
   ],
   "a": 2,
   "why": "Revisions should be independent, evidence-based and applied to all items.",
   "video": "12.5"
  },
  {
   "type": "mcq",
   "q": "Why do labour variances matter less in a highly automated factory?",
   "opts": [
    "Labour is a small part of cost",
    "Labour rates are fixed by law",
    "Automation removes all variances",
    "Machines never break down"
   ],
   "a": 0,
   "why": "When direct labour is a small share of cost, its variances have little impact.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "num",
   "q": "Operating profit $1,400,000 and capital employed $10,000,000. What is ROCE?",
   "a": 14,
   "unit": "%",
   "why": "1.4 ÷ 10 = 14%.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "Current assets $3,800,000 including inventory $1,800,000; current liabilities $2,500,000. What is the quick ratio?",
   "a": 0.8,
   "tol": 0.005,
   "unit": "",
   "why": "(3,800 − 1,800) ÷ 2,500 = 0.8.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "Receivables $1,700,000 and revenue $14,000,000. What are receivable days (to the nearest day)?",
   "a": 44,
   "tol": 0.6,
   "unit": "days",
   "why": "1,700 ÷ 14,000 × 365 = 44.3 days.",
   "video": "13.1"
  },
  {
   "type": "mcq",
   "q": "Which is an example of short-termism?",
   "opts": [
    "Investing in staff training",
    "Cutting maintenance to hit this year's profit target",
    "Launching a new product",
    "Raising quality standards"
   ],
   "a": 1,
   "why": "It boosts this year's profit but harms future performance.",
   "video": "13.2"
  },
  {
   "type": "match",
   "q": "Match each measure to its balanced scorecard perspective.",
   "pairs": [
    [
     "ROCE",
     "Financial"
    ],
    [
     "On-time delivery to retailers",
     "Customer"
    ],
    [
     "Defect rate on the tub press",
     "Internal business process"
    ],
    [
     "Training hours per employee",
     "Learning and growth"
    ]
   ],
   "why": "Kaplan and Norton's four perspectives.",
   "video": "13.3"
  },
  {
   "type": "sort",
   "q": "In the building block model, is each a result or a determinant?",
   "cats": [
    "Result",
    "Determinant"
   ],
   "items": [
    [
     "Financial performance",
     0
    ],
    [
     "Competitiveness",
     0
    ],
    [
     "Quality of service",
     1
    ],
    [
     "Flexibility",
     1
    ],
    [
     "Innovation",
     1
    ]
   ],
   "why": "Results are financial performance and competitiveness; the rest drive them.",
   "video": "13.4"
  },
  {
   "type": "sort",
   "q": "Economy, efficiency or effectiveness at Rowan Vale?",
   "cats": [
    "Economy",
    "Efficiency",
    "Effectiveness"
   ],
   "items": [
    [
     "Price paid per kWh of energy",
     0
    ],
    [
     "Cost per visit",
     1
    ],
    [
     "% of residents active weekly",
     2
    ],
    [
     "Visits per staff hour",
     1
    ],
    [
     "% of children who can swim 25m",
     2
    ]
   ],
   "why": "Economy is input cost, efficiency output per input, effectiveness objectives achieved.",
   "video": "13.5"
  },
  {
   "type": "num",
   "q": "A leisure trust spent $8,680,000 and had 1,400,000 visits. What is the cost per visit?",
   "a": 6.2,
   "tol": 0.005,
   "unit": "$",
   "why": "8.68 ÷ 1.40 = $6.20.",
   "video": "13.5"
  }
 ],
 "14": [
  {
   "type": "match",
   "q": "Match each responsibility centre to what its manager controls.",
   "pairs": [
    [
     "Cost centre",
     "Costs only"
    ],
    [
     "Revenue centre",
     "Revenue only"
    ],
    [
     "Profit centre",
     "Costs and revenue"
    ],
    [
     "Investment centre",
     "Profit and capital investment"
    ]
   ],
   "why": "Each type adds another element of control.",
   "video": "14.1"
  },
  {
   "type": "num",
   "q": "Controllable profit $1,460,000 and capital employed $10,000,000. What is ROI?",
   "a": 14.6,
   "tol": 0.05,
   "unit": "%",
   "why": "1.46 ÷ 10 = 14.6%.",
   "video": "14.2"
  },
  {
   "type": "num",
   "q": "Profit $1,200,000, capital employed $8,000,000, cost of capital 12%. What is residual income?",
   "a": 240000,
   "unit": "$",
   "why": "1,200,000 − 960,000 = 240,000.",
   "video": "14.3"
  },
  {
   "type": "mcq",
   "q": "A division with ROI of 15% is offered a project returning 13%. The cost of capital is 12%. Judged on ROI, the manager will…",
   "opts": [
    "Accept, as 13% > 12%",
    "Reject, as 13% < 15%",
    "Be indifferent",
    "Accept, as RI falls"
   ],
   "a": 1,
   "why": "ROI would fall, so the manager rejects a project that benefits the group.",
   "video": "14.2"
  },
  {
   "type": "mcq",
   "q": "Why does ROI based on net book value tend to rise over time?",
   "opts": [
    "Profits always grow",
    "Depreciation shrinks the asset base",
    "Cost of capital falls",
    "Revenue rises with inflation"
   ],
   "a": 1,
   "why": "Lower NBV with constant profit means a higher ROI.",
   "video": "14.4"
  },
  {
   "type": "num",
   "q": "The selling division has spare capacity and a variable cost of $40 a unit. What is the minimum transfer price?",
   "a": 40,
   "unit": "$",
   "why": "No opportunity cost, so marginal cost.",
   "video": "14.5"
  },
  {
   "type": "num",
   "q": "At full capacity: variable cost $40, outside price $70, selling costs saved internally $3. What is the minimum transfer price?",
   "a": 67,
   "unit": "$",
   "why": "40 + (70 − 3 − 40) = 67.",
   "video": "14.5"
  },
  {
   "type": "sort",
   "q": "Advantage of ROI or of RI?",
   "cats": [
    "ROI",
    "RI"
   ],
   "items": [
    [
     "Easy to compare divisions of different sizes",
     0
    ],
    [
     "Encourages goal-congruent investment",
     1
    ],
    [
     "Widely understood percentage",
     0
    ],
    [
     "Can use a risk-adjusted cost of capital",
     1
    ]
   ],
   "why": "ROI is relative and familiar; RI gives better investment signals.",
   "video": "14.3"
  }
 ]
};

  /* ---------- helpers ---------- */
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function shuffle(a, seed) {
    var r = a.slice(), s = seed || 7;
    for (var i = r.length - 1; i > 0; i--) { s = (s * 9301 + 49297) % 233280; var j = Math.floor(s / 233280 * (i + 1)); var t = r[i]; r[i] = r[j]; r[j] = t; }
    return r;
  }
  function store(key, val) {
    try { if (val === undefined) return JSON.parse(localStorage.getItem(key) || "null"); localStorage.setItem(key, JSON.stringify(val)); } catch (e) { return null; }
  }
  var LABEL = { mcq: "Choose one", match: "Match", order: "Put in order", sort: "Sort", num: "Calculate", journal: "Journal entry" };

  /* ---------- the hub page: show completion per lecture ---------- */
  window.ACCTProgress = function () {
    var links = document.querySelectorAll("[data-acct-lecture]");
    for (var i = 0; i < links.length; i++) {
      var n = links[i].getAttribute("data-acct-lecture"), done = (store("acct341-" + n) || {}).done || [];
      var total = (DATA[n] || []).length, out = links[i].querySelector(".li-done");
      if (out && done.length) out.textContent = done.length + " of " + total + " exercises";
    }
  };

  /* ---------- a lecture's exercise set ---------- */
  function mount(root) {
    var n = root.getAttribute("data-lecture"), items = DATA[n];
    if (!items) return;
    var key = "acct341-" + n, state = store(key) || { done: [] }, cur = 0;
    root.innerHTML = "";
    var nav = el("div", "ex-nav"); nav.setAttribute("role", "tablist"); nav.setAttribute("aria-label", "Exercises");
    var progress = el("p", "ex-progress");
    var body = el("div", "ex-body");
    root.appendChild(nav); root.appendChild(progress); root.appendChild(body);

    function save() { store(key, state); }
    function isDone(i) { return state.done.indexOf(i) >= 0; }
    function markDone(i) { if (!isDone(i)) { state.done.push(i); save(); } drawNav(); }

    function drawNav() {
      nav.innerHTML = "";
      items.forEach(function (_, i) {
        var b = el("button", "ex-chip" + (isDone(i) ? " done" : ""), String(i + 1));
        b.type = "button"; b.setAttribute("role", "tab"); b.setAttribute("aria-selected", i === cur ? "true" : "false");
        b.setAttribute("aria-label", "Exercise " + (i + 1) + (isDone(i) ? ", completed" : ""));
        b.onclick = function () { cur = i; draw(); };
        nav.appendChild(b);
      });
      progress.textContent = state.done.length === items.length
        ? "All " + items.length + " exercises complete. Well done."
        : state.done.length + " of " + items.length + " complete.";
    }

    function draw() {
      drawNav();
      var it = items[cur]; body.innerHTML = "";
      body.appendChild(el("p", "ex-kind", LABEL[it.type] + " · Exercise " + (cur + 1) + " of " + items.length));
      body.appendChild(el("p", "ex-q", it.q));
      var area = el("div", "ex-area"), fb = el("div", "ex-feedback");
      fb.setAttribute("aria-live", "polite");
      var getAnswer = build(it, area);
      body.appendChild(area);
      var actions = el("div", "ex-actions");
      var check = el("button", "ex-btn", "Check answer"); check.type = "button";
      var reveal = el("button", "ex-btn ghost", "Show answer"); reveal.type = "button"; reveal.hidden = true;
      var next = el("button", "ex-btn ghost", cur < items.length - 1 ? "Next exercise" : "Back to the first"); next.type = "button";
      actions.appendChild(check); actions.appendChild(reveal); actions.appendChild(next);
      body.appendChild(actions); body.appendChild(fb);

      check.onclick = function () {
        var res = getAnswer.check();
        fb.innerHTML = "";
        if (res.ok) {
          fb.className = "ex-feedback ok";
          fb.appendChild(el("p", "ex-msg", "Correct."));
          fb.appendChild(el("p", "ex-why", it.why));
          markDone(cur);
        } else {
          fb.className = "ex-feedback";
          fb.appendChild(el("p", "ex-msg", res.msg || "Not quite. Have another look."));
          if (it.video) {
            var v = el("p", "ex-video"); v.appendChild(document.createTextNode("Hint: rewatch "));
            var a = el("a", null, "video " + it.video); a.href = "#video-" + it.video.replace(".", "-"); v.appendChild(a); v.appendChild(document.createTextNode("."));
            fb.appendChild(v);
          }
          reveal.hidden = false;
        }
      };
      reveal.onclick = function () {
        getAnswer.show();
        fb.className = "ex-feedback";
        fb.innerHTML = "";
        fb.appendChild(el("p", "ex-msg", "Here is the answer. Try the next one, then come back to this one later."));
        fb.appendChild(el("p", "ex-why", it.why));
        reveal.hidden = true;
      };
      next.onclick = function () { cur = (cur + 1) % items.length; draw(); body.scrollIntoView({ block: "nearest" }); };
    }

    function build(it, area) {
      var seed = Number(n) * 31 + cur;
      if (it.type === "mcq") {
        var name = "ex-" + n + "-" + cur, list = el("div", "ex-options");
        it.opts.forEach(function (o, i) {
          var lab = el("label", "ex-opt"), r = document.createElement("input");
          r.type = "radio"; r.name = name; r.value = i;
          lab.appendChild(r); lab.appendChild(el("span", null, o)); list.appendChild(lab);
        });
        area.appendChild(list);
        return {
          check: function () {
            var sel = list.querySelector("input:checked");
            if (!sel) return { ok: false, msg: "Choose an answer first." };
            return { ok: Number(sel.value) === it.a };
          },
          show: function () { list.querySelectorAll("input")[it.a].checked = true; }
        };
      }
      if (it.type === "match" || it.type === "sort") {
        var rows = it.type === "match" ? it.pairs.map(function (p) { return [p[0], p[1]]; })
                                       : it.items.map(function (p) { return [p[0], it.cats[p[1]]]; });
        var choices = it.type === "match" ? shuffle(it.pairs.map(function (p) { return p[1]; }), seed) : it.cats;
        var order = shuffle(rows.map(function (_, i) { return i; }), seed + 3);
        var table = el("div", "ex-pairs"), selects = [];
        order.forEach(function (ri) {
          var row = el("div", "ex-pair"), lab = el("span", "ex-left", rows[ri][0]);
          var s = document.createElement("select"); s.setAttribute("aria-label", rows[ri][0]);
          var blank = el("option", null, it.type === "match" ? "Choose…" : "Choose a category…"); blank.value = ""; s.appendChild(blank);
          choices.forEach(function (c) { var o = el("option", null, c); o.value = c; s.appendChild(o); });
          row.appendChild(lab); row.appendChild(s); table.appendChild(row); selects.push([s, rows[ri][1], row]);
        });
        area.appendChild(table);
        return {
          check: function () {
            var right = 0, blank = 0;
            selects.forEach(function (x) { x[2].classList.remove("wrong"); if (!x[0].value) blank++; else if (x[0].value === x[1]) right++; else x[2].classList.add("wrong"); });
            if (blank) return { ok: false, msg: "Answer every row first (" + blank + " left)." };
            return right === selects.length ? { ok: true } : { ok: false, msg: right + " of " + selects.length + " right. The rows marked need another look." };
          },
          show: function () { selects.forEach(function (x) { x[0].value = x[1]; x[2].classList.remove("wrong"); }); }
        };
      }
      if (it.type === "order") {
        var cur2 = shuffle(it.items.map(function (_, i) { return i; }), seed);
        if (cur2.every(function (v, i) { return v === i; })) cur2.reverse();
        var ol = el("ol", "ex-order");
        function drawOrder() {
          ol.innerHTML = "";
          cur2.forEach(function (ix, pos) {
            var li = el("li", "ex-step"); li.appendChild(el("span", "ex-step-text", it.items[ix]));
            var up = el("button", "ex-move", "↑"); up.type = "button"; up.setAttribute("aria-label", "Move up: " + it.items[ix]); up.disabled = pos === 0;
            var dn = el("button", "ex-move", "↓"); dn.type = "button"; dn.setAttribute("aria-label", "Move down: " + it.items[ix]); dn.disabled = pos === cur2.length - 1;
            up.onclick = function () { var t = cur2[pos - 1]; cur2[pos - 1] = cur2[pos]; cur2[pos] = t; drawOrder(); ol.querySelectorAll(".ex-move")[(pos - 1) * 2].focus(); };
            dn.onclick = function () { var t = cur2[pos + 1]; cur2[pos + 1] = cur2[pos]; cur2[pos] = t; drawOrder(); ol.querySelectorAll(".ex-move")[(pos + 1) * 2 + 1].focus(); };
            var btns = el("span", "ex-moves"); btns.appendChild(up); btns.appendChild(dn); li.appendChild(btns); ol.appendChild(li);
          });
        }
        drawOrder(); area.appendChild(ol);
        area.appendChild(el("p", "ex-tip", "Use the arrows to move each step up or down."));
        return {
          check: function () {
            var right = cur2.filter(function (v, i) { return v === i; }).length;
            return right === cur2.length ? { ok: true } : { ok: false, msg: right + " of " + cur2.length + " steps are in the right place." };
          },
          show: function () { cur2 = it.items.map(function (_, i) { return i; }); drawOrder(); }
        };
      }
      if (it.type === "journal") {
        var pool = (POOL[n] || []).slice();
        it.lines.forEach(function (l) { if (pool.indexOf(l[0]) < 0) pool.push(l[0]); });
        pool.sort();
        var je = el("div", "ex-je"), rowsJ = [];
        var head = el("div", "ex-je-row ex-je-head");
        head.appendChild(el("span", null, "Account")); head.appendChild(el("span", null, "Debit")); head.appendChild(el("span", null, "Credit"));
        je.appendChild(head);
        it.lines.forEach(function (_, i) {
          var row = el("div", "ex-je-row");
          var s = document.createElement("select"); s.setAttribute("aria-label", "Account, line " + (i + 1));
          var b0 = el("option", null, "Choose an account…"); b0.value = ""; s.appendChild(b0);
          pool.forEach(function (a) { var o = el("option", null, a); o.value = a; s.appendChild(o); });
          var dr = document.createElement("input"), cr = document.createElement("input");
          [dr, cr].forEach(function (x, k) { x.type = "text"; x.inputMode = "decimal"; x.setAttribute("aria-label", (k ? "Credit" : "Debit") + ", line " + (i + 1)); });
          row.appendChild(s); row.appendChild(dr); row.appendChild(cr); je.appendChild(row); rowsJ.push([s, dr, cr, row]);
        });
        area.appendChild(je);
        area.appendChild(el("p", "ex-tip", "Choose an account for each line and enter its amount in the debit or credit column. Lines can be in any order."));
        function num(v) { v = String(v).replace(/[$,\s]/g, ""); return v === "" ? null : parseFloat(v); }
        return {
          check: function () {
            var got = [], td = 0, tc = 0, bad = false;
            rowsJ.forEach(function (r) {
              r[3].classList.remove("wrong");
              var d = num(r[1].value), c = num(r[2].value);
              if (!r[0].value || (d === null && c === null) || (d !== null && c !== null) || (d !== null && isNaN(d)) || (c !== null && isNaN(c))) bad = true;
              got.push({ a: r[0].value, side: d !== null ? 0 : 1, v: d !== null ? d : c, row: r[3] });
              td += d || 0; tc += c || 0;
            });
            if (bad) return { ok: false, msg: "Fill every line: an account and one amount, in either the debit or the credit column." };
            if (Math.abs(td - tc) > 0.005) return { ok: false, msg: "Debits (" + td.toLocaleString("en-US") + ") don't equal credits (" + tc.toLocaleString("en-US") + ")." };
            var used = [], right = 0;
            it.lines.forEach(function (l) {
              var side = l[1] ? 0 : 1, amt = l[1] || l[2];
              for (var i = 0; i < got.length; i++) {
                if (used.indexOf(i) < 0 && got[i].a === l[0] && got[i].side === side && Math.abs(got[i].v - amt) < 0.005) { used.push(i); right++; break; }
              }
            });
            got.forEach(function (g, i) { if (used.indexOf(i) < 0) g.row.classList.add("wrong"); });
            return right === it.lines.length ? { ok: true } : { ok: false, msg: right + " of " + it.lines.length + " lines are right. The lines marked need another look: check the account, the side and the amount." };
          },
          show: function () {
            it.lines.forEach(function (l, i) {
              var r = rowsJ[i]; r[3].classList.remove("wrong"); r[0].value = l[0];
              var fmt = function (v) { return v ? v.toLocaleString("en-US", { minimumFractionDigits: v % 1 ? 2 : 0 }) : ""; };
              r[1].value = fmt(l[1]); r[2].value = fmt(l[2]);
            });
          }
        };
      }
      if (it.type === "num") {
        var wrap = el("div", "ex-num"), unit = el("span", "ex-unit", it.unit || "");
        var inp = document.createElement("input"); inp.type = "text"; inp.inputMode = "decimal"; inp.setAttribute("aria-label", "Your answer");
        if (it.unit) wrap.appendChild(unit); wrap.appendChild(inp); area.appendChild(wrap);
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { var b = area.parentNode.querySelector(".ex-btn"); if (b) b.click(); } });
        return {
          check: function () {
            var v = parseFloat(String(inp.value).replace(/[$,\s]/g, ""));
            if (isNaN(v)) return { ok: false, msg: "Enter a number first." };
            return { ok: Math.abs(v - it.a) <= (it.tol || 0.5) };
          },
          show: function () { inp.value = it.a.toLocaleString("en-US", { minimumFractionDigits: it.a % 1 ? 2 : 0 }); }
        };
      }
    }

    var reset = el("button", "ex-link", "Reset my progress"); reset.type = "button";
    reset.onclick = function () { state = { done: [] }; save(); cur = 0; draw(); };
    root.appendChild(reset);
    draw();
  }

  document.addEventListener("DOMContentLoaded", function () {
    var root = document.getElementById("acct-ex");
    if (root) mount(root);
    if (document.querySelector("[data-acct-lecture]")) window.ACCTProgress();
  });
})();
