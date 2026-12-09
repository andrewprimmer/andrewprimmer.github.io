/* End-of-lecture exercises for ACCA FM Financial Management.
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
   "type": "mcq",
   "q": "Kestrel decides to keep 60% of its profit to fund a new factory. This is mainly the…",
   "opts": [
    "Investment decision",
    "Financing decision",
    "Dividend decision",
    "Working capital decision"
   ],
   "a": 2,
   "why": "Deciding how much profit to retain is the dividend decision, which is linked to financing.",
   "video": "1.1"
  },
  {
   "type": "sort",
   "q": "Is each a weakness of profit maximisation as an objective?",
   "cats": [
    "Weakness",
    "Not a weakness"
   ],
   "items": [
    [
     "Ignores risk",
     0
    ],
    [
     "Ignores the timing of cash flows",
     0
    ],
    [
     "Can be raised by cutting research",
     0
    ],
    [
     "Reflects the market's view of the future",
     1
    ],
    [
     "Is a short-term measure",
     0
    ]
   ],
   "why": "The share price, not profit, reflects the market's view of the future.",
   "video": "1.2"
  },
  {
   "type": "match",
   "q": "Match each stakeholder to its main interest.",
   "pairs": [
    [
     "Shareholders",
     "Dividends and share price growth"
    ],
    [
     "Lenders",
     "Interest and repayment"
    ],
    [
     "Employees",
     "Pay and job security"
    ],
    [
     "Customers",
     "Quality and price"
    ]
   ],
   "why": "Each group's interest can conflict with others'.",
   "video": "1.3"
  },
  {
   "type": "num",
   "q": "Operating profit is $9m. Equity is $40m and long-term debt is $20m. What is ROCE?",
   "a": 15,
   "unit": "%",
   "why": "9 ÷ (40 + 20) = 15%.",
   "video": "1.4",
   "tol": 0.1
  },
  {
   "type": "num",
   "q": "A share was $3.00 a year ago and is $3.24 now. A dividend of 15c was paid. What is the total shareholder return?",
   "a": 13,
   "unit": "%",
   "why": "(3.24 − 3.00 + 0.15) ÷ 3.00 = 13%.",
   "video": "1.4",
   "tol": 0.1
  },
  {
   "type": "mcq",
   "q": "Which reward is most likely to encourage long-term shareholder wealth?",
   "opts": [
    "An annual bonus on this year's profit",
    "A bonus based on sales growth",
    "Share options that vest after three years if TSR beats rivals",
    "A fixed salary only"
   ],
   "a": 2,
   "why": "It rewards long-term, relative share performance.",
   "video": "1.5"
  },
  {
   "type": "sort",
   "q": "Economy, efficiency or effectiveness?",
   "cats": [
    "Economy",
    "Efficiency",
    "Effectiveness"
   ],
   "items": [
    [
     "Cost per tonne of asphalt",
     0
    ],
    [
     "Kilometres of lane per $1m",
     1
    ],
    [
     "Rise in cycling journeys",
     2
    ],
    [
     "Bike hires per bike per day",
     1
    ],
    [
     "Price paid for each hire bike",
     0
    ]
   ],
   "why": "Inputs (economy), outputs per input (efficiency), outcomes (effectiveness).",
   "video": "1.6"
  },
  {
   "type": "mcq",
   "q": "Which is a problem in measuring performance in a not-for-profit organisation?",
   "opts": [
    "It has no costs",
    "Its objectives are many and hard to quantify",
    "It has too many shareholders",
    "It cannot use budgets"
   ],
   "a": 1,
   "why": "Multiple, non-financial objectives are hard to measure.",
   "video": "1.6"
  }
 ],
 "2": [
  {
   "type": "match",
   "q": "Match each policy to its tool.",
   "pairs": [
    [
     "Fiscal policy",
     "Taxation and government spending"
    ],
    [
     "Monetary policy",
     "Money supply and credit"
    ],
    [
     "Interest rates",
     "Central bank base rate"
    ],
    [
     "Exchange rates",
     "Value of the currency"
    ]
   ],
   "why": "Four tools for four targets.",
   "video": "2.1"
  },
  {
   "type": "mcq",
   "q": "Which is most likely to follow a rise in interest rates?",
   "opts": [
    "Consumer spending rises",
    "Investment rises",
    "Inflation falls",
    "The currency weakens"
   ],
   "a": 2,
   "why": "Dearer borrowing reduces demand, so inflation falls.",
   "video": "2.1"
  },
  {
   "type": "sort",
   "q": "Is each a form of government assistance to business?",
   "cats": [
    "Assistance",
    "Not assistance"
   ],
   "items": [
    [
     "Grant for new machinery",
     0
    ],
    [
     "Competition investigation",
     1
    ],
    [
     "Low-interest start-up loan",
     0
    ],
    [
     "Carbon tax",
     1
    ],
    [
     "Research and development tax relief",
     0
    ]
   ],
   "why": "Competition rules and carbon taxes regulate rather than assist.",
   "video": "2.2"
  },
  {
   "type": "match",
   "q": "Match each intermediary role to its meaning.",
   "pairs": [
    [
     "Aggregation",
     "Pooling many small deposits"
    ],
    [
     "Maturity transformation",
     "Lending long using short-term deposits"
    ],
    [
     "Risk transformation",
     "Spreading risk across many borrowers"
    ],
    [
     "Primary market",
     "Where new securities are issued"
    ]
   ],
   "why": "How intermediaries connect savers and borrowers.",
   "video": "2.3"
  },
  {
   "type": "order",
   "q": "Put these in order of the return investors require, lowest first.",
   "items": [
    "Government bonds",
    "Secured loan notes",
    "Unsecured loan notes",
    "Preference shares",
    "Ordinary shares"
   ],
   "why": "Return rises with risk and with ranking in a liquidation.",
   "video": "2.4"
  },
  {
   "type": "mcq",
   "q": "Crowdfunding and peer-to-peer lending are examples of…",
   "opts": [
    "Maturity transformation",
    "Disintermediation",
    "Monetary policy",
    "Discount instruments"
   ],
   "a": 1,
   "why": "Investors fund borrowers directly, cutting out banks.",
   "video": "2.5"
  },
  {
   "type": "sort",
   "q": "Interest-bearing or discount instrument?",
   "cats": [
    "Interest-bearing",
    "Discount"
   ],
   "items": [
    [
     "Treasury bill",
     1
    ],
    [
     "Certificate of deposit",
     0
    ],
    [
     "Commercial paper",
     1
    ],
    [
     "Money market deposit",
     0
    ]
   ],
   "why": "Discount instruments are bought below face value and pay no interest.",
   "video": "2.6"
  },
  {
   "type": "num",
   "q": "A three-month Treasury bill with face value $100 costs $98.80. What is the yield for the three months, to two decimal places?",
   "a": 1.21,
   "unit": "%",
   "why": "1.20 ÷ 98.80 = 1.21%.",
   "video": "2.6",
   "tol": 0.01
  }
 ],
 "3": [
  {
   "type": "sort",
   "q": "Current asset or current liability?",
   "cats": [
    "Current asset",
    "Current liability"
   ],
   "items": [
    [
     "Inventory of motors",
     0
    ],
    [
     "Trade payables",
     1
    ],
    [
     "Bank overdraft",
     1
    ],
    [
     "Trade receivables",
     0
    ],
    [
     "Cash at bank",
     0
    ]
   ],
   "why": "Assets the business owns; liabilities it owes within a year.",
   "video": "3.1"
  },
  {
   "type": "mcq",
   "q": "Which is a sign of overtrading?",
   "opts": [
    "Falling revenue",
    "Large cash balances",
    "Rapid sales growth with rising overdraft",
    "Paying suppliers early"
   ],
   "a": 2,
   "why": "Growth outruns the working capital to finance it.",
   "video": "3.2"
  },
  {
   "type": "num",
   "q": "Inventory days 45, receivables days 38, payables days 30. What is the cash operating cycle in days?",
   "a": 53,
   "unit": "days",
   "why": "45 + 38 − 30 = 53.",
   "video": "3.3"
  },
  {
   "type": "num",
   "q": "Inventory is $6m and cost of sales is $36.5m. What are inventory days?",
   "a": 60,
   "unit": "days",
   "why": "6 ÷ 36.5 × 365 = 60.",
   "video": "3.4",
   "tol": 0.5
  },
  {
   "type": "num",
   "q": "Payables are $4m and credit purchases $29.2m. What are payables days?",
   "a": 50,
   "unit": "days",
   "why": "4 ÷ 29.2 × 365 = 50.",
   "video": "3.4",
   "tol": 0.5
  },
  {
   "type": "num",
   "q": "Current assets $9m including inventory $3m; current liabilities $5m. What is the quick ratio?",
   "a": 1.2,
   "unit": "",
   "why": "(9 − 3) ÷ 5 = 1.2.",
   "video": "3.5",
   "tol": 0.01
  },
  {
   "type": "num",
   "q": "Credit sales are $36.5m. Receivables days fall from 55 to 45. How much cash is released, in $m?",
   "a": 1,
   "unit": "$m",
   "why": "36.5 × 10 ÷ 365 = $1m.",
   "video": "3.6",
   "tol": 0.01
  },
  {
   "type": "match",
   "q": "Match each policy to its description.",
   "pairs": [
    [
     "Conservative",
     "High current assets: safe but costly"
    ],
    [
     "Aggressive",
     "Low current assets: cheap but risky"
    ],
    [
     "Overtrading",
     "Too little working capital for the sales"
    ],
    [
     "Negative cycle",
     "Suppliers finance the business"
    ]
   ],
   "why": "How much working capital to hold.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "num",
   "q": "Annual demand 20,000 units, cost per order $100, holding cost $10 a unit a year. What is the EOQ?",
   "a": 632,
   "unit": "units",
   "why": "√(2 × 100 × 20,000 ÷ 10) = √400,000 = 632.",
   "video": "4.1",
   "tol": 1
  },
  {
   "type": "num",
   "q": "At an EOQ of 1,500 units with a holding cost of $6 a unit, what is the annual holding cost?",
   "a": 4500,
   "unit": "$",
   "why": "Average stock 750 × $6 = $4,500.",
   "video": "4.1",
   "tol": 1
  },
  {
   "type": "num",
   "q": "Usage is 120 units a day and the lead time is 7 days. With no buffer, what is the reorder level?",
   "a": 840,
   "unit": "units",
   "why": "120 × 7 = 840.",
   "video": "4.2"
  },
  {
   "type": "mcq",
   "q": "Which is a risk of just-in-time?",
   "opts": [
    "Higher storage costs",
    "More obsolete inventory",
    "Production stops if a delivery is late",
    "More cash tied up"
   ],
   "a": 2,
   "why": "With no buffer, any delay stops production.",
   "video": "4.3"
  },
  {
   "type": "order",
   "q": "Put these debt collection steps in order.",
   "items": [
    "Send a reminder",
    "Telephone the customer",
    "Stop further supplies",
    "Pass to a debt collector",
    "Take legal action"
   ],
   "why": "Escalate step by step.",
   "video": "4.4"
  },
  {
   "type": "num",
   "q": "A 1% discount is offered for payment in 10 days instead of 40. What is the annual cost, to one decimal place?",
   "a": 13.0,
   "unit": "%",
   "why": "(100 ÷ 99)^(365 ÷ 30) − 1 = 13.0%.",
   "video": "4.5",
   "tol": 0.1
  },
  {
   "type": "match",
   "q": "Match each method to its description.",
   "pairs": [
    [
     "Factoring",
     "Factor manages the sales ledger and advances cash"
    ],
    [
     "Invoice discounting",
     "Cash advanced against invoices, customers unaware"
    ],
    [
     "Non-recourse",
     "The factor bears bad debts"
    ],
    [
     "Letter of credit",
     "A bank guarantees an exporter is paid"
    ]
   ],
   "why": "Ways to finance and protect receivables.",
   "video": "4.5"
  },
  {
   "type": "mcq",
   "q": "A supplier's discount is worth 25% a year and the overdraft costs 8%. The company should…",
   "opts": [
    "Ignore the discount",
    "Borrow and take the discount",
    "Delay paying the supplier",
    "Ask for a longer credit period"
   ],
   "a": 1,
   "why": "Earning 25% by borrowing at 8% is worthwhile.",
   "video": "4.6"
  }
 ],
 "5": [
  {
   "type": "match",
   "q": "Match each motive to its example.",
   "pairs": [
    [
     "Transactions",
     "Paying the monthly payroll"
    ],
    [
     "Precautionary",
     "A buffer for a delayed customer payment"
    ],
    [
     "Speculative",
     "Buying a supplier cheaply if the chance arises"
    ],
    [
     "Opportunity cost",
     "Interest lost by holding cash"
    ]
   ],
   "why": "Keynes's three motives and the cost of holding cash.",
   "video": "5.1"
  },
  {
   "type": "sort",
   "q": "Include in a cash flow forecast?",
   "cats": [
    "Include",
    "Exclude"
   ],
   "items": [
    [
     "Receipts from customers",
     0
    ],
    [
     "Depreciation",
     1
    ],
    [
     "Dividend paid",
     0
    ],
    [
     "Purchase of a machine",
     0
    ],
    [
     "Provision for doubtful debts",
     1
    ]
   ],
   "why": "Only actual cash receipts and payments.",
   "video": "5.1"
  },
  {
   "type": "num",
   "q": "Sales are $40,000 in March and $50,000 in April. Customers pay 30% in the month of sale and 70% the month after. What are April's receipts in $?",
   "a": 43000,
   "unit": "$",
   "why": "30% × 50,000 + 70% × 40,000 = 15,000 + 28,000 = 43,000.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Annual cash need $9m, cost per transfer $50, interest rate 5%. What is the Baumol transfer size in $?",
   "a": 134164,
   "unit": "$",
   "why": "√(2 × 50 × 9,000,000 ÷ 0.05) = √18,000,000,000 = 134,164.",
   "video": "5.3",
   "tol": 50
  },
  {
   "type": "num",
   "q": "Lower limit $40,000 and spread $27,000. What is the Miller-Orr return point in $?",
   "a": 49000,
   "unit": "$",
   "why": "40,000 + 27,000 ÷ 3 = 49,000.",
   "video": "5.4"
  },
  {
   "type": "mcq",
   "q": "In the Miller-Orr model, when cash reaches the upper limit, the company should…",
   "opts": [
    "Sell investments to bring cash to the upper limit",
    "Buy investments to bring cash down to the return point",
    "Borrow to bring cash to the return point",
    "Do nothing until the lower limit"
   ],
   "a": 1,
   "why": "Excess cash is invested, returning the balance to the return point.",
   "video": "5.4"
  },
  {
   "type": "mcq",
   "q": "For surplus cash needed in three months, the most suitable investment is…",
   "opts": [
    "Ordinary shares",
    "Ten-year government bonds",
    "A three-month bank deposit or Treasury bills",
    "A property fund"
   ],
   "a": 2,
   "why": "Safety and liquidity matter most for short-term surpluses.",
   "video": "5.5"
  },
  {
   "type": "match",
   "q": "Match each funding policy to its description.",
   "pairs": [
    [
     "Matching",
     "Fluctuating assets short term, permanent long term"
    ],
    [
     "Conservative",
     "Long-term finance for some fluctuating assets"
    ],
    [
     "Aggressive",
     "Short-term finance for some permanent assets"
    ],
    [
     "Permanent current assets",
     "The minimum level always held"
    ]
   ],
   "why": "How working capital is financed.",
   "video": "5.6"
  }
 ],
 "6": [
  {
   "type": "sort",
   "q": "Relevant cash flow or not?",
   "cats": [
    "Relevant",
    "Not relevant"
   ],
   "items": [
    [
     "Rent lost on factory space used",
     0
    ],
    [
     "Market research already paid",
     1
    ],
    [
     "Depreciation of new machine",
     1
    ],
    [
     "Extra working capital needed",
     0
    ],
    [
     "Interest on the loan",
     1
    ],
    [
     "Extra sales revenue",
     0
    ]
   ],
   "why": "Future, incremental cash only; interest is in the discount rate.",
   "video": "6.1"
  },
  {
   "type": "num",
   "q": "A project costs $450,000 and earns $100,000 in year 1, then $150,000 a year. What is the payback in years, to two decimal places?",
   "a": 3.33,
   "unit": "years",
   "why": "Cumulative −350, −200, −50, +100: 3 + 50 ÷ 150 = 3.33.",
   "video": "6.2",
   "tol": 0.01
  },
  {
   "type": "num",
   "q": "Cost $200,000, scrap $40,000, average annual profit $30,000. What is ARR on average investment?",
   "a": 25,
   "unit": "%",
   "why": "Average investment (200 + 40) ÷ 2 = 120; 30 ÷ 120 = 25%.",
   "video": "6.3",
   "tol": 0.1
  },
  {
   "type": "num",
   "q": "What is the present value of $10,000 received in 5 years at 10% (discount factor 0.621)?",
   "a": 6210,
   "unit": "$",
   "why": "10,000 × 0.621 = $6,210.",
   "video": "6.4"
  },
  {
   "type": "num",
   "q": "What is the present value of $20,000 a year forever at 8%?",
   "a": 250000,
   "unit": "$",
   "why": "20,000 ÷ 0.08 = $250,000.",
   "video": "6.5"
  },
  {
   "type": "num",
   "q": "A project costs $50,000 and returns $15,000 a year for 4 years. The 4-year annuity factor at 10% is 3.170. What is the NPV in $?",
   "a": -2450,
   "unit": "$",
   "why": "15,000 × 3.170 = 47,550; NPV = −$2,450.",
   "video": "6.5"
  },
  {
   "type": "mcq",
   "q": "Discounted payback is always…",
   "opts": [
    "Shorter than simple payback",
    "Longer than simple payback (for positive inflows)",
    "Equal to the NPV",
    "Unaffected by the discount rate"
   ],
   "a": 1,
   "why": "Discounting reduces later inflows, so recovery takes longer.",
   "video": "6.6"
  },
  {
   "type": "match",
   "q": "Match each method to its weakness.",
   "pairs": [
    [
     "Payback",
     "Ignores cash flows after the payback period"
    ],
    [
     "ARR",
     "Uses accounting profit, not cash"
    ],
    [
     "NPV",
     "Needs an estimate of the cost of capital"
    ],
    [
     "Discounted payback",
     "Still ignores cash after payback"
    ]
   ],
   "why": "Each method's main limitation.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "num",
   "q": "NPV is $60,000 at 8% and −$30,000 at 14%. What is the IRR, by interpolation?",
   "a": 12,
   "unit": "%",
   "why": "8 + 60 ÷ 90 × 6 = 12%.",
   "video": "7.1",
   "tol": 0.1
  },
  {
   "type": "mcq",
   "q": "A project's IRR is 14% and the cost of capital is 11%. Its NPV at 11% is…",
   "opts": [
    "Negative",
    "Zero",
    "Positive",
    "Impossible to tell"
   ],
   "a": 2,
   "why": "If IRR exceeds the cost of capital, NPV at that rate is positive (conventional cash flows).",
   "video": "7.1"
  },
  {
   "type": "sort",
   "q": "Is each a weakness of IRR compared with NPV?",
   "cats": [
    "Weakness of IRR",
    "Not a weakness"
   ],
   "items": [
    [
     "Ignores the size of the project",
     0
    ],
    [
     "Assumes reinvestment at the IRR",
     0
    ],
    [
     "Can give multiple answers",
     0
    ],
    [
     "Uses cash flows",
     1
    ],
    [
     "Allows for the time value of money",
     1
    ]
   ],
   "why": "IRR shares NPV's strengths but has extra weaknesses.",
   "video": "7.2"
  },
  {
   "type": "num",
   "q": "The nominal rate is 12% and inflation is 4%. What is the real rate, to one decimal place?",
   "a": 7.7,
   "unit": "%",
   "why": "1.12 ÷ 1.04 − 1 = 7.7%.",
   "video": "7.3",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "Sales of $500,000 in today's prices inflate at 3% a year. What is the year 3 sales figure, to the nearest $?",
   "a": 546364,
   "unit": "$",
   "why": "500,000 × 1.03³ = 546,364.",
   "video": "7.4",
   "tol": 2
  },
  {
   "type": "num",
   "q": "A machine costs $800,000, with 25% reducing balance allowances. What is the year 2 allowance?",
   "a": 150000,
   "unit": "$",
   "why": "Y1 200,000; WDV 600,000; Y2 25% = 150,000.",
   "video": "7.5"
  },
  {
   "type": "num",
   "q": "Written-down value at the start of the final year is $270,000 and the asset is sold for $100,000. At 30% tax, what is the tax saved on the balancing allowance?",
   "a": 51000,
   "unit": "$",
   "why": "(270,000 − 100,000) × 30% = 51,000.",
   "video": "7.5"
  },
  {
   "type": "num",
   "q": "Debt costs 7% before tax and the tax rate is 25%. What is the after-tax cost, to two decimal places?",
   "a": 5.25,
   "unit": "%",
   "why": "7 × 0.75 = 5.25%.",
   "video": "7.6",
   "tol": 0.01
  }
 ],
 "8": [
  {
   "type": "num",
   "q": "NPV is $150,000 and the PV of the initial investment is $1.2m. What is the sensitivity to the investment, to one decimal place?",
   "a": 12.5,
   "unit": "%",
   "why": "150 ÷ 1,200 = 12.5%.",
   "video": "8.1",
   "tol": 0.1
  },
  {
   "type": "mcq",
   "q": "A key weakness of sensitivity analysis is that it…",
   "opts": [
    "Uses probabilities",
    "Changes one variable at a time",
    "Ignores the time value of money",
    "Gives too many answers"
   ],
   "a": 1,
   "why": "Variables often change together, which sensitivity ignores.",
   "video": "8.1"
  },
  {
   "type": "num",
   "q": "NPVs: $800k (p 0.25), $300k (p 0.5), −$200k (p 0.25). What is the expected NPV in $000?",
   "a": 300,
   "unit": "$000",
   "why": "200 + 150 − 50 = 300.",
   "video": "8.2"
  },
  {
   "type": "match",
   "q": "Match each technique to what it does.",
   "pairs": [
    [
     "Simulation",
     "Varies many inputs at once with random values"
    ],
    [
     "Adjusted payback",
     "Shorter payback target for riskier projects"
    ],
    [
     "Risk-adjusted rate",
     "Adds a premium to the discount rate"
    ],
    [
     "Expected NPV",
     "Probability-weighted average NPV"
    ]
   ],
   "why": "Ways to handle risk in appraisal.",
   "video": "8.3"
  },
  {
   "type": "mcq",
   "q": "In a lease or buy decision, the discount rate should be…",
   "opts": [
    "The WACC",
    "The pre-tax cost of borrowing",
    "The after-tax cost of borrowing",
    "The cost of equity"
   ],
   "a": 2,
   "why": "It's a financing decision, compared with borrowing to buy, after tax.",
   "video": "8.4"
  },
  {
   "type": "num",
   "q": "The PV of costs of a 3-year replacement cycle is $75,000 and the 3-year annuity factor is 2.487. What is the EAC, to the nearest $?",
   "a": 30157,
   "unit": "$",
   "why": "75,000 ÷ 2.487 = 30,157.",
   "video": "8.5",
   "tol": 2
  },
  {
   "type": "num",
   "q": "A project costs $2.5m and has an NPV of $0.75m. What is its profitability index (NPV ÷ investment)?",
   "a": 0.3,
   "unit": "",
   "why": "0.75 ÷ 2.5 = 0.30.",
   "video": "8.6",
   "tol": 0.001
  },
  {
   "type": "sort",
   "q": "Hard or soft capital rationing?",
   "cats": [
    "Hard",
    "Soft"
   ],
   "items": [
    [
     "Bank refuses further lending",
     0
    ],
    [
     "Directors limit spending to avoid issuing shares",
     1
    ],
    [
     "Stock market unwilling to fund a small firm",
     0
    ],
    [
     "Divisions given fixed budgets to encourage discipline",
     1
    ]
   ],
   "why": "Hard is external; soft is self-imposed.",
   "video": "8.6"
  }
 ],
 "9": [
  {
   "type": "sort",
   "q": "Short-term or long-term source?",
   "cats": [
    "Short-term",
    "Long-term"
   ],
   "items": [
    [
     "Overdraft",
     0
    ],
    [
     "Ten-year loan notes",
     1
    ],
    [
     "Trade credit",
     0
    ],
    [
     "Rights issue",
     1
    ],
    [
     "Venture capital",
     1
    ]
   ],
   "why": "Short-term finance is repaid within a year.",
   "video": "9.1"
  },
  {
   "type": "order",
   "q": "Order by risk to the investor, lowest first.",
   "items": [
    "Secured loan notes",
    "Unsecured loan notes",
    "Preference shares",
    "Ordinary shares"
   ],
   "why": "The creditor hierarchy: secured debt first, ordinary shares last.",
   "video": "9.2"
  },
  {
   "type": "num",
   "q": "Shares are $3.00. A 1 for 2 rights issue is at $2.40. What is the TERP, to two decimal places?",
   "a": 2.8,
   "unit": "$",
   "why": "(2 × 3.00 + 2.40) ÷ 3 = $2.80.",
   "video": "9.3",
   "tol": 0.005
  },
  {
   "type": "num",
   "q": "TERP is $5.70 and the rights price is $4.80. What is the value of a right per new share?",
   "a": 0.9,
   "unit": "$",
   "why": "5.70 − 4.80 = $0.90.",
   "video": "9.3",
   "tol": 0.005
  },
  {
   "type": "mcq",
   "q": "Issuing new shares to selected institutional investors is a…",
   "opts": [
    "Rights issue",
    "Placing",
    "Public offer",
    "Bonus issue"
   ],
   "a": 1,
   "why": "A placing is cheaper and quicker than a public offer.",
   "video": "9.3"
  },
  {
   "type": "match",
   "q": "Match each dividend idea to its meaning.",
   "pairs": [
    [
     "Signalling",
     "Dividend changes convey information"
    ],
    [
     "Clientele effect",
     "Investors choose firms for their payout policy"
    ],
    [
     "Residual theory",
     "Pay out what's left after funding projects"
    ],
    [
     "MM irrelevance",
     "Payout doesn't affect value in perfect markets"
    ]
   ],
   "why": "Theories and influences on dividend policy.",
   "video": "9.4"
  },
  {
   "type": "match",
   "q": "Match each Islamic instrument to its conventional equivalent.",
   "pairs": [
    [
     "Murabaha",
     "Trade credit with a mark-up"
    ],
    [
     "Ijara",
     "Lease"
    ],
    [
     "Sukuk",
     "Asset-backed bond"
    ],
    [
     "Musharaka",
     "Joint venture"
    ]
   ],
   "why": "Islamic finance avoids riba by linking returns to assets or shared risk.",
   "video": "9.5"
  },
  {
   "type": "mcq",
   "q": "Supply chain finance helps a small supplier mainly by…",
   "opts": [
    "Providing equity",
    "Letting it be paid early on invoices approved by a large buyer",
    "Giving government grants",
    "Listing its shares"
   ],
   "a": 1,
   "why": "The finance rests on the big buyer's credit rating.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "num",
   "q": "Dividend just paid 25c, growth 4%, ex-div share price $2.60. What is Ke, to one decimal place?",
   "a": 14.0,
   "unit": "%",
   "why": "26 ÷ 260 + 4% = 10% + 4% = 14.0%.",
   "video": "10.1",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "A dividend grew from 20c to 29.3c over 5 years. What is the annual growth rate, to one decimal place?",
   "a": 7.9,
   "unit": "%",
   "why": "(29.3 ÷ 20)^(1/5) − 1 = 7.9%.",
   "video": "10.2",
   "tol": 0.1
  },
  {
   "type": "num",
   "q": "Retention ratio 70%, return on reinvestment 12%. What is g?",
   "a": 8.4,
   "unit": "%",
   "why": "0.7 × 12 = 8.4%.",
   "video": "10.2",
   "tol": 0.01
  },
  {
   "type": "sort",
   "q": "Systematic or unsystematic risk?",
   "cats": [
    "Systematic",
    "Unsystematic"
   ],
   "items": [
    [
     "A recession",
     0
    ],
    [
     "A fire at the company's warehouse",
     1
    ],
    [
     "A rise in interest rates",
     0
    ],
    [
     "Loss of a key customer",
     1
    ],
    [
     "A strike at one factory",
     1
    ]
   ],
   "why": "Systematic affects the whole market; unsystematic is company-specific.",
   "video": "10.3"
  },
  {
   "type": "num",
   "q": "Rf 4%, market return 11%, beta 1.2. What is Ke by CAPM, to one decimal place?",
   "a": 12.4,
   "unit": "%",
   "why": "4 + 1.2 × 7 = 12.4%.",
   "video": "10.4",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "10% irredeemable debt trades at $125. Tax is 25%. What is the after-tax cost, as a %?",
   "a": 6,
   "unit": "%",
   "why": "10 × 0.75 ÷ 125 = 6%.",
   "video": "10.5",
   "tol": 0.01
  },
  {
   "type": "mcq",
   "q": "The cost of redeemable debt is found by…",
   "opts": [
    "Dividing interest by the market price",
    "Calculating the IRR of the after-tax cash flows",
    "Using the CAPM",
    "Adding growth to the yield"
   ],
   "a": 1,
   "why": "Interest and redemption are discounted to equal today's price.",
   "video": "10.5"
  },
  {
   "type": "num",
   "q": "Equity $150m at 11%, debt $50m at 5% after tax. What is the WACC, to one decimal place?",
   "a": 9.5,
   "unit": "%",
   "why": "(150 × 11 + 50 × 5) ÷ 200 = 9.5%.",
   "video": "10.6",
   "tol": 0.05
  }
 ],
 "11": [
  {
   "type": "order",
   "q": "Put the creditor hierarchy in order, paid first to last.",
   "items": [
    "Secured lenders",
    "Unsecured lenders",
    "Preference shareholders",
    "Ordinary shareholders"
   ],
   "why": "Return required rises as you go down.",
   "video": "11.1"
  },
  {
   "type": "num",
   "q": "Debt (market value) $45m, equity (market value) $135m. What is gearing as debt ÷ equity, to one decimal place?",
   "a": 33.3,
   "unit": "%",
   "why": "45 ÷ 135 = 33.3%.",
   "video": "11.2",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "PBIT $20m, interest $2.5m, tax 25%, 50m shares. What is EPS in cents?",
   "a": 26.25,
   "unit": "c",
   "why": "(20 − 2.5) × 0.75 ÷ 50 = $0.2625 = 26.25c.",
   "video": "11.2",
   "tol": 0.01
  },
  {
   "type": "match",
   "q": "Match each theory to its prediction.",
   "pairs": [
    [
     "Traditional view",
     "U-shaped WACC with an optimal gearing"
    ],
    [
     "MM without tax",
     "WACC constant at any gearing"
    ],
    [
     "MM with tax",
     "WACC falls as gearing rises"
    ],
    [
     "Pecking order",
     "Retained earnings, then debt, then equity"
    ]
   ],
   "why": "Four views of capital structure.",
   "video": "11.3"
  },
  {
   "type": "sort",
   "q": "Does each limit the benefit of debt predicted by MM with tax?",
   "cats": [
    "Limits it",
    "Doesn't"
   ],
   "items": [
    [
     "Bankruptcy costs",
     0
    ],
    [
     "Agency costs and covenants",
     0
    ],
    [
     "Tax exhaustion",
     0
    ],
    [
     "Tax relief on interest",
     1
    ],
    [
     "Lenders' limits on borrowing",
     0
    ]
   ],
   "why": "Market imperfections that make very high gearing costly.",
   "video": "11.4"
  },
  {
   "type": "mcq",
   "q": "Kestrel should NOT use its WACC to appraise…",
   "opts": [
    "A new commuter bike model",
    "A small upgrade to the paint shop",
    "A chain of bike cafés",
    "A new delivery van fleet"
   ],
   "a": 2,
   "why": "A café chain has different business risk.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "Equity beta 1.5, Ve $80m, Vd $20m, tax 25%. What is the asset beta (debt beta zero), to two decimal places?",
   "a": 1.26,
   "unit": "",
   "why": "1.5 × 80 ÷ (80 + 15) = 1.26.",
   "video": "11.6",
   "tol": 0.005
  },
  {
   "type": "num",
   "q": "Asset beta 1.0. A company has Ve $60m and Vd $40m, tax 25%. What is its regeared equity beta?",
   "a": 1.5,
   "unit": "",
   "why": "1.0 × (60 + 30) ÷ 60 = 1.5.",
   "video": "11.6",
   "tol": 0.005
  }
 ],
 "12": [
  {
   "type": "sort",
   "q": "Is each a reason a business might need a valuation?",
   "cats": [
    "Yes",
    "No"
   ],
   "items": [
    [
     "A takeover bid",
     0
    ],
    [
     "A stock market listing",
     0
    ],
    [
     "Selling unlisted shares",
     0
    ],
    [
     "Calculating depreciation",
     1
    ],
    [
     "Agreeing inheritance tax",
     0
    ]
   ],
   "why": "Valuations are needed whenever ownership changes or tax is assessed.",
   "video": "12.1"
  },
  {
   "type": "num",
   "q": "Earnings $4m, proxy P/E 15, discount of one third for being unlisted. Value in $m?",
   "a": 40,
   "unit": "$m",
   "why": "P/E 10 × 4 = $40m.",
   "video": "12.2",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "Next year's dividend $2m, growth 3%, cost of equity 11%. Value of the equity in $m?",
   "a": 25,
   "unit": "$m",
   "why": "2 ÷ (0.11 − 0.03) = $25m.",
   "video": "12.3",
   "tol": 0.05
  },
  {
   "type": "mcq",
   "q": "Which valuation best suits a buyer acquiring 100% and expecting synergies?",
   "opts": [
    "Dividend growth model",
    "Net book value",
    "DCF of free cash flows with synergies",
    "Nominal value"
   ],
   "a": 2,
   "why": "A controlling buyer values all the cash flows it can generate.",
   "video": "12.3"
  },
  {
   "type": "num",
   "q": "Irredeemable 7% debt; lenders require 10%. Market value per $100 nominal?",
   "a": 70,
   "unit": "$",
   "why": "7 ÷ 0.10 = $70.",
   "video": "12.4",
   "tol": 0.05
  },
  {
   "type": "num",
   "q": "6% loan note redeemable at par in 2 years; lenders want 8%. Value per $100 (DF 0.926, 0.857)?",
   "a": 96.4,
   "unit": "$",
   "why": "6 × 0.926 + 106 × 0.857 = 5.556 + 90.84 = $96.40.",
   "video": "12.4",
   "tol": 0.1
  },
  {
   "type": "match",
   "q": "Match each form of market efficiency to its information set.",
   "pairs": [
    [
     "Weak",
     "Past share prices"
    ],
    [
     "Semi-strong",
     "All public information"
    ],
    [
     "Strong",
     "All information, public and private"
    ]
   ],
   "why": "Each form includes the one before it.",
   "video": "12.5"
  },
  {
   "type": "match",
   "q": "Match each behavioural bias to its description.",
   "pairs": [
    [
     "Overconfidence",
     "Believing your forecasts are better than they are"
    ],
    [
     "Herding",
     "Following what other investors do"
    ],
    [
     "Anchoring",
     "Sticking to a past price as a reference"
    ],
    [
     "Overreaction",
     "Prices moving too far on news, then reversing"
    ]
   ],
   "why": "Behavioural finance explains departures from efficiency.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "sort",
   "q": "Classify each exposure for Kestrel.",
   "cats": [
    "Transaction",
    "Translation",
    "Economic"
   ],
   "items": [
    [
     "€6m due from dealers",
     0
    ],
    [
     "Amsterdam office's net assets",
     1
    ],
    [
     "Weaker euro helps Dutch rivals",
     2
    ],
    [
     "€2.5m owed to a German supplier",
     0
    ]
   ],
   "why": "Transaction risk has a cash flow on a specific deal.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "Spot €1.2000/$. $ inflation 4%, € inflation 2%. PPP spot in one year, to four decimal places?",
   "a": 1.1769,
   "unit": "€/$",
   "why": "1.2000 × 1.02 ÷ 1.04 = 1.1769.",
   "video": "13.2",
   "tol": 5e-05
  },
  {
   "type": "num",
   "q": "Spot €1.1000/$. $ interest 5%, € interest 2%. One-year forward rate by IRP, to four decimal places?",
   "a": 1.0686,
   "unit": "€/$",
   "why": "1.1000 × 1.02 ÷ 1.05 = 1.0686.",
   "video": "13.2",
   "tol": 5e-05
  },
  {
   "type": "match",
   "q": "Match each internal technique to its description.",
   "pairs": [
    [
     "Netting",
     "Offsetting receipts and payments in the same currency"
    ],
    [
     "Matching",
     "Funding € assets with a € loan"
    ],
    [
     "Leading",
     "Paying early"
    ],
    [
     "Lagging",
     "Paying late"
    ]
   ],
   "why": "Internal techniques cost little.",
   "video": "13.3"
  },
  {
   "type": "num",
   "q": "Kestrel will receive €2m. Forward €1.0920–1.1030/$. Dollar receipt to the nearest dollar?",
   "a": 1813237,
   "unit": "$",
   "why": "2,000,000 ÷ 1.1030 = $1,813,237.",
   "video": "13.4",
   "tol": 1
  },
  {
   "type": "mcq",
   "q": "A money market hedge of a foreign currency receipt involves…",
   "opts": [
    "Depositing foreign currency now",
    "Borrowing foreign currency now and converting at spot",
    "Buying foreign currency forward",
    "Borrowing home currency now"
   ],
   "a": 1,
   "why": "Borrow the PV of the receipt, convert at spot and deposit at home.",
   "video": "13.5"
  },
  {
   "type": "num",
   "q": "€ receipt of €1.01m in 3 months, € borrowing rate 4% a year. How much should Kestrel borrow now, in €?",
   "a": 1000000,
   "unit": "€",
   "why": "1,010,000 ÷ 1.01 = €1,000,000.",
   "video": "13.5",
   "tol": 1
  },
  {
   "type": "match",
   "q": "Match each derivative to its feature.",
   "pairs": [
    [
     "Futures",
     "Standardised and exchange traded"
    ],
    [
     "Options",
     "Right but not obligation"
    ],
    [
     "Swaps",
     "Exchange of currencies over several years"
    ],
    [
     "Forward contract",
     "Tailored, binding OTC agreement"
    ]
   ],
   "why": "Choose by certainty, size and term.",
   "video": "13.6"
  }
 ],
 "14": [
  {
   "type": "num",
   "q": "Floating rate assets $8m, floating rate liabilities $15m. What is the annual cost of a 1% rise in rates, in $?",
   "a": 70000,
   "unit": "$",
   "why": "Gap −$7m × 1% = $70,000.",
   "video": "14.1",
   "tol": 1
  },
  {
   "type": "mcq",
   "q": "Kestrel's deposits earn base rate but its loan floats on a market reference rate. This is…",
   "opts": [
    "Gap exposure",
    "Basis risk",
    "Translation risk",
    "Credit risk"
   ],
   "a": 1,
   "why": "Different benchmarks that don't move exactly together.",
   "video": "14.1"
  },
  {
   "type": "mcq",
   "q": "An inverted yield curve suggests the market expects interest rates to…",
   "opts": [
    "Rise",
    "Fall",
    "Stay the same",
    "Become volatile"
   ],
   "a": 1,
   "why": "Short rates above long rates imply expected falls.",
   "video": "14.2"
  },
  {
   "type": "match",
   "q": "Match each theory to its explanation of the yield curve.",
   "pairs": [
    [
     "Expectations",
     "Long rates reflect expected short rates"
    ],
    [
     "Liquidity preference",
     "Investors need a premium to lend longer"
    ],
    [
     "Market segmentation",
     "Different investors in short and long markets"
    ]
   ],
   "why": "Three explanations of the term structure.",
   "video": "14.3"
  },
  {
   "type": "sort",
   "q": "Is each an internal technique for managing interest rate risk?",
   "cats": [
    "Internal",
    "External"
   ],
   "items": [
    [
     "Matching",
     0
    ],
    [
     "Smoothing",
     0
    ],
    [
     "Netting",
     0
    ],
    [
     "Forward rate agreement",
     1
    ],
    [
     "Interest rate swap",
     1
    ]
   ],
   "why": "Internal methods come before buying a hedge.",
   "video": "14.4"
  },
  {
   "type": "num",
   "q": "Kestrel buys a 3–9 FRA at 5.2% on $20m and borrows at reference + 1%. The reference rate turns out at 5.0%. What is its effective borrowing rate, in %?",
   "a": 6.2,
   "unit": "%",
   "why": "Loan costs 6.0%; Kestrel pays the bank 5.2 − 5.0 = 0.2% under the FRA: 6.2%.",
   "video": "14.5",
   "tol": 0.01
  },
  {
   "type": "num",
   "q": "A 2–5 FRA at 4% on $8m; the reference rate is 5%. How much does the bank pay the company, in $?",
   "a": 20000,
   "unit": "$",
   "why": "8m × 1% × 3/12 = $20,000.",
   "video": "14.5",
   "tol": 1
  },
  {
   "type": "num",
   "q": "A company pays reference + 2% on a loan and enters a swap paying fixed 4.5% and receiving the reference rate. Net cost, in %?",
   "a": 6.5,
   "unit": "%",
   "why": "(R + 2) − R + 4.5 = 6.5%.",
   "video": "14.6",
   "tol": 0.01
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
