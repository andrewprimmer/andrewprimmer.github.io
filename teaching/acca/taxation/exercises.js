/* End-of-lecture exercises for ACCA TX Taxation (UK).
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
   "q": "Direct or indirect tax?",
   "cats": [
    "Direct",
    "Indirect"
   ],
   "items": [
    [
     "Income tax",
     0
    ],
    [
     "VAT",
     1
    ],
    [
     "Corporation tax",
     0
    ],
    [
     "Inheritance tax",
     0
    ],
    [
     "Capital gains tax",
     0
    ]
   ],
   "why": "Only VAT, a tax on spending collected by the seller, is indirect here.",
   "video": "1.1"
  },
  {
   "type": "match",
   "q": "Match each situation to the right description.",
   "pairs": [
    [
     "Hiding cash sales from HMRC",
     "Tax evasion"
    ],
    [
     "Saving into an ISA",
     "Tax avoidance"
    ],
    [
     "A contrived scheme with no real purpose",
     "Countered by the GAAR"
    ],
    [
     "Client refuses to disclose an error",
     "Cease to act"
    ]
   ],
   "why": "Evasion is illegal; ordinary avoidance is legal; the GAAR targets abusive arrangements.",
   "video": "1.2"
  },
  {
   "type": "mcq",
   "q": "Kwame spends 190 days in the UK in 2025/26. Which statement is correct?",
   "opts": [
    "He is not resident: check ties",
    "He is automatically UK resident",
    "He is resident only if he works here",
    "He is resident only if his family is here"
   ],
   "a": 1,
   "why": "183 days or more is an automatic UK test.",
   "video": "1.3"
  },
  {
   "type": "order",
   "q": "Put the stages of the statutory residence test in order.",
   "items": [
    "Automatic overseas tests",
    "Automatic UK tests",
    "Sufficient ties tests"
   ],
   "why": "Overseas tests first; if none met, UK tests; if neither, ties.",
   "video": "1.3"
  },
  {
   "type": "sort",
   "q": "Taxable or exempt?",
   "cats": [
    "Taxable",
    "Exempt"
   ],
   "items": [
    [
     "Bank interest",
     0
    ],
    [
     "ISA dividends",
     1
    ],
    [
     "Premium bond prize",
     1
    ],
    [
     "Rent from a flat",
     0
    ],
    [
     "Lottery win",
     1
    ]
   ],
   "why": "ISA income, premium bond prizes and gambling wins are exempt.",
   "video": "1.4"
  },
  {
   "type": "num",
   "q": "Adjusted net income is £109,000. What is the personal allowance?",
   "a": 8070,
   "unit": "£",
   "why": "12,570 − (9,000 ÷ 2) = 8,070.",
   "video": "1.5"
  },
  {
   "type": "num",
   "q": "Taxable non-savings income is £50,000. What is the income tax?",
   "a": 12460,
   "unit": "£",
   "why": "37,700 × 20% = 7,540 + 12,300 × 40% = 4,920 = 12,460.",
   "video": "1.6"
  },
  {
   "type": "num",
   "q": "Employment income is £30,000 and PAYE of £3,600 was deducted. What is the income tax payable?",
   "a": -114,
   "unit": "£",
   "why": "(30,000 − 12,570) × 20% = 3,486; less 3,600 = 114 repayable, so −114.",
   "video": "1.6"
  }
 ],
 "2": [
  {
   "type": "num",
   "q": "Taxable non-savings income is £1,500. Savings income is £7,000. How much tax is due on the savings?",
   "a": 500,
   "unit": "£",
   "why": "Starting band 5,000 − 1,500 = 3,500 at 0%; savings allowance 1,000 at 0%; 7,000 − 4,500 = 2,500 × 20% = 500.",
   "video": "2.1"
  },
  {
   "type": "num",
   "q": "Dividends of £6,000 all fall within the basic rate band. What is the tax on them?",
   "a": 481.25,
   "unit": "£",
   "why": "(6,000 − 500) × 8.75% = 481.25.",
   "video": "2.2"
  },
  {
   "type": "mcq",
   "q": "In which order are the types of income taxed?",
   "opts": [
    "Dividends, savings, non-savings",
    "Savings, non-savings, dividends",
    "Non-savings, savings, dividends",
    "Non-savings, dividends, savings"
   ],
   "a": 2,
   "why": "Non-savings first, then savings, with dividends as the top slice.",
   "video": "2.3"
  },
  {
   "type": "sort",
   "q": "Deductible from rental income, or not?",
   "cats": [
    "Deductible",
    "Not deductible"
   ],
   "items": [
    [
     "Letting agent's fees",
     0
    ],
    [
     "Replacing a worn-out sofa",
     0
    ],
    [
     "Building an extension",
     1
    ],
    [
     "Buildings insurance",
     0
    ],
    [
     "Mortgage interest on a house let",
     1
    ]
   ],
   "why": "Revenue costs are deductible; capital is not; residential finance costs get a 20% tax reducer instead.",
   "video": "2.4"
  },
  {
   "type": "num",
   "q": "A 15-year lease is granted for a premium of £50,000. How much is taxed as property income?",
   "a": 36000,
   "unit": "£",
   "why": "50,000 − (2% × 50,000 × 14) = 50,000 − 14,000 = 36,000.",
   "video": "2.5"
  },
  {
   "type": "num",
   "q": "A landlord pays £6,000 of mortgage interest on a let house. Assuming no cap applies, what is the tax reduction?",
   "a": 1200,
   "unit": "£",
   "why": "20% × 6,000 = 1,200.",
   "video": "2.5"
  },
  {
   "type": "match",
   "q": "Match each item to its limit.",
   "pairs": [
    [
     "ISA subscription",
     "£20,000"
    ],
    [
     "Rent-a-room relief",
     "£7,500"
    ],
    [
     "Property allowance",
     "£1,000"
    ],
    [
     "Dividend allowance",
     "£500"
    ]
   ],
   "why": "These limits are in the tax tables or must be learnt.",
   "video": "2.6"
  },
  {
   "type": "num",
   "q": "ANI is £72,000 and child benefit is £2,252. What is the high income child benefit charge?",
   "a": 1351.2,
   "unit": "£",
   "why": "12,000 ÷ 200 = 60% × 2,252 = 1,351.20.",
   "video": "2.6"
  }
 ],
 "3": [
  {
   "type": "sort",
   "q": "Does each point suggest employment or self-employment?",
   "cats": [
    "Employment",
    "Self-employment"
   ],
   "items": [
    [
     "Paid holiday and sick pay",
     0
    ],
    [
     "Provides own tools",
     1
    ],
    [
     "Can send a substitute",
     1
    ],
    [
     "Told how to do the work",
     0
    ],
    [
     "Bears the risk of loss",
     1
    ]
   ],
   "why": "Control, no risk and personal service point to employment.",
   "video": "3.1"
  },
  {
   "type": "num",
   "q": "An employee drives 12,000 business miles in her own car and is paid 20p a mile. What is her allowable deduction?",
   "a": 2600,
   "unit": "£",
   "why": "Approved 4,500 + 2,000 × 25p = 5,000; paid 2,400; shortfall 2,600.",
   "video": "3.2"
  },
  {
   "type": "num",
   "q": "A petrol car has a list price of £25,000 and CO2 emissions of 79 g/km. It is available all year. What is the car benefit?",
   "a": 5250,
   "unit": "£",
   "why": "79 g/km rounds down to 75: 17% + (75 − 55) ÷ 5 = 21%; 25,000 × 21% = 5,250.",
   "video": "3.3"
  },
  {
   "type": "num",
   "q": "The car benefit percentage is 25%. The employer pays for all fuel, private included. What is the fuel benefit?",
   "a": 7050,
   "unit": "£",
   "why": "28,200 × 25% = 7,050.",
   "video": "3.3"
  },
  {
   "type": "num",
   "q": "A house cost the employer £195,000. Its annual value is £4,000. It is not job-related. What is the benefit?",
   "a": 8500,
   "unit": "£",
   "why": "4,000 + (195,000 − 75,000) × 3.75% = 4,000 + 4,500 = 8,500.",
   "video": "3.4"
  },
  {
   "type": "num",
   "q": "An employee has a £40,000 loan at 2% interest all year. What is the taxable benefit?",
   "a": 700,
   "unit": "£",
   "why": "40,000 × (3.75% − 2%) = 700.",
   "video": "3.4"
  },
  {
   "type": "sort",
   "q": "Taxable or exempt?",
   "cats": [
    "Taxable",
    "Exempt"
   ],
   "items": [
    [
     "Private medical insurance",
     0
    ],
    [
     "One mobile phone",
     1
    ],
    [
     "£130 a head staff party",
     1
    ],
    [
     "Use of a company van privately",
     0
    ],
    [
     "Employer pension contribution",
     1
    ]
   ],
   "why": "Medical insurance and private van use are taxable; the others are specific exemptions.",
   "video": "3.5"
  },
  {
   "type": "match",
   "q": "Match each form to its deadline for 2025/26.",
   "pairs": [
    [
     "P60",
     "31 May 2026"
    ],
    [
     "P11D",
     "6 July 2026"
    ],
    [
     "Class 1A NIC (electronic)",
     "22 July 2026"
    ],
    [
     "Full payment submission",
     "By payday"
    ]
   ],
   "why": "These are the key PAYE deadlines.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "sort",
   "q": "Add back or no adjustment?",
   "cats": [
    "Add back",
    "No adjustment"
   ],
   "items": [
    [
     "Depreciation",
     0
    ],
    [
     "Staff Christmas party",
     1
    ],
    [
     "Entertaining a customer",
     0
    ],
    [
     "Repairing a broken window",
     1
    ],
    [
     "Owner's drawings",
     0
    ]
   ],
   "why": "Depreciation, customer entertaining and drawings are disallowed; staff entertaining and repairs are allowed.",
   "video": "4.3"
  },
  {
   "type": "mcq",
   "q": "Which item is deducted from net profit in the adjustment of profit?",
   "opts": [
    "Depreciation",
    "Rent received from letting a flat",
    "Fines",
    "Customer gifts of wine"
   ],
   "a": 1,
   "why": "Rent received is property income, not trading income: deduct it.",
   "video": "4.2"
  },
  {
   "type": "num",
   "q": "A trader leases a car with CO2 of 120 g/km for £5,000 a year. How much is disallowed?",
   "a": 750,
   "unit": "£",
   "why": "15% × 5,000 = 750 for cars over 50 g/km.",
   "video": "4.3"
  },
  {
   "type": "num",
   "q": "A trader takes goods costing £400 with a selling price of £650 without paying. Nothing is recorded. What is added back?",
   "a": 650,
   "unit": "£",
   "why": "Goods for own use are added back at selling price.",
   "video": "4.4"
  },
  {
   "type": "num",
   "q": "Net profit £20,000 includes depreciation £2,000, customer entertaining £500 and bank interest received £100. Capital allowances are £3,000. What is the adjusted trading profit?",
   "a": 19400,
   "unit": "£",
   "why": "20,000 + 2,000 + 500 − 100 − 3,000 = 19,400.",
   "video": "4.4"
  },
  {
   "type": "match",
   "q": "Match each badge of trade to its example.",
   "pairs": [
    [
     "Supplementary work",
     "Renovating before selling"
    ],
    [
     "Frequency",
     "Buying and selling 30 phones"
    ],
    [
     "Length of ownership",
     "Sold a week after buying"
    ],
    [
     "Subject matter",
     "A warehouse of toilet rolls"
    ]
   ],
   "why": "Each badge points towards trading.",
   "video": "4.1"
  },
  {
   "type": "mcq",
   "q": "Under the default cash basis, which asset still gets capital allowances?",
   "opts": [
    "A van",
    "A computer",
    "A car",
    "A cider press"
   ],
   "a": 2,
   "why": "Cars are excluded from the cash basis deduction for equipment.",
   "video": "4.5"
  },
  {
   "type": "num",
   "q": "A trader's gross trading receipts are £1,800 and actual costs £300. Using the trading allowance, what is taxable?",
   "a": 800,
   "unit": "£",
   "why": "1,800 − 1,000 = 800, better than 1,800 − 300 = 1,500.",
   "video": "4.1"
  }
 ],
 "5": [
  {
   "type": "sort",
   "q": "Main pool, special rate pool, or no plant allowances?",
   "cats": [
    "Main pool",
    "Special rate",
    "Not plant"
   ],
   "items": [
    [
     "Delivery van",
     0
    ],
    [
     "Electrical system",
     1
    ],
    [
     "Office building",
     2
    ],
    [
     "Car at 120 g/km",
     1
    ],
    [
     "Computer",
     0
    ]
   ],
   "why": "Integral features and high-emission cars are special rate; buildings get SBA, not plant allowances.",
   "video": "5.1"
  },
  {
   "type": "num",
   "q": "Main pool TWDV b/f is £30,000. There are no additions or disposals. What is the WDA for a 12-month period?",
   "a": 5400,
   "unit": "£",
   "why": "30,000 × 18% = 5,400.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Main pool TWDV b/f is £2,000. An asset costing £3,000 is sold for £2,600. What is the balancing charge?",
   "a": 600,
   "unit": "£",
   "why": "2,000 − 2,600 = −600: a balancing charge of 600.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "A sole trader's car (own column, 18%) has a TWDV of £10,000. Business use is 60%. What allowance is claimed?",
   "a": 1080,
   "unit": "£",
   "why": "10,000 × 18% = 1,800 × 60% = 1,080.",
   "video": "5.3"
  },
  {
   "type": "mcq",
   "q": "Which asset can never get the annual investment allowance?",
   "opts": [
    "A van",
    "A car",
    "A lift",
    "A computer"
   ],
   "a": 1,
   "why": "Cars are excluded from the AIA.",
   "video": "5.3"
  },
  {
   "type": "num",
   "q": "A 6-month period of account. Main pool TWDV b/f £40,000. What is the WDA?",
   "a": 3600,
   "unit": "£",
   "why": "40,000 × 18% × 6/12 = 3,600.",
   "video": "5.5"
  },
  {
   "type": "num",
   "q": "A building's construction cost is £500,000 (land extra). What is the annual SBA?",
   "a": 15000,
   "unit": "£",
   "why": "500,000 × 3% = 15,000.",
   "video": "5.6"
  },
  {
   "type": "order",
   "q": "Put the lines of a pool computation in order.",
   "items": [
    "TWDV brought forward",
    "Additions without AIA",
    "Less disposals",
    "Writing down allowance",
    "AIA additions and AIA",
    "TWDV carried forward"
   ],
   "why": "B/f, non-AIA additions, disposals, WDA, AIA additions, c/f.",
   "video": "5.2"
  }
 ],
 "6": [
  {
   "type": "num",
   "q": "Accounts to 31 December. Year to 31 December 2025 profit £48,000; year to 31 December 2026 £60,000. What is the taxable profit for 2025/26? (Use months.)",
   "a": 51000,
   "unit": "£",
   "why": "9/12 × 48,000 = 36,000 + 3/12 × 60,000 = 15,000 = 51,000.",
   "video": "6.1"
  },
  {
   "type": "num",
   "q": "A trade began on 1 October 2025 with accounts to 30 September 2026 showing £36,000. What is the 2025/26 taxable profit? (Use months.)",
   "a": 18000,
   "unit": "£",
   "why": "1 October 2025 to 5 April 2026 = 6 months: 6/12 × 36,000 = 18,000.",
   "video": "6.1"
  },
  {
   "type": "mcq",
   "q": "Which is an advantage of a 31 March accounting date under the tax year basis?",
   "opts": [
    "Lower tax rates",
    "No apportionment or provisional figures",
    "More time to pay tax",
    "Extra capital allowances"
   ],
   "a": 1,
   "why": "Profits match the tax year.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "Profit £80,000. X: salary £10,000. Interest on capital: X £1,000, Y £3,000. Balance shared X 40%, Y 60%. What is Y's share?",
   "a": 42600,
   "unit": "£",
   "why": "Balance 66,000 × 60% = 39,600 + 3,000 = 42,600.",
   "video": "6.3"
  },
  {
   "type": "match",
   "q": "Match each loss relief to its set-off.",
   "pairs": [
    [
     "Against total income",
     "Same or previous tax year"
    ],
    [
     "Carry forward",
     "Future profits of the same trade"
    ],
    [
     "Early years",
     "Three previous years, earliest first"
    ],
    [
     "Terminal",
     "Trade profits, latest year first"
    ]
   ],
   "why": "Each relief has its own years and order.",
   "video": "6.4"
  },
  {
   "type": "num",
   "q": "Adjusted total income is £300,000. What is the cap on loss relief against other income?",
   "a": 75000,
   "unit": "£",
   "why": "Higher of £50,000 and 25% × 300,000 = 75,000.",
   "video": "6.4"
  },
  {
   "type": "mcq",
   "q": "A trader's loss arises in her second tax year of trading. She was employed for ten years before. Which relief gives the earliest repayment from her past salary?",
   "opts": [
    "Carry forward",
    "Terminal loss relief",
    "Early years loss relief",
    "Against gains only"
   ],
   "a": 2,
   "why": "Early years relief carries the loss back three years against total income.",
   "video": "6.5"
  },
  {
   "type": "sort",
   "q": "Does each point favour a claim against total income now, or carrying the loss forward?",
   "cats": [
    "Claim now",
    "Carry forward"
   ],
   "items": [
    [
     "Needs cash quickly",
     0
    ],
    [
     "Other income would be covered by the PA anyway",
     1
    ],
    [
     "Pays 40% tax this year",
     0
    ],
    [
     "Expects high future profits taxed at 40%",
     1
    ]
   ],
   "why": "Claim when it saves tax at a high rate now; carry forward when a current claim would waste the PA or future rates are higher.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "num",
   "q": "An employee earns £45,000. What is the employee's Class 1 NIC?",
   "a": 2594.4,
   "unit": "£",
   "why": "(45,000 − 12,570) × 8% = 32,430 × 8% = 2,594.40.",
   "video": "7.1"
  },
  {
   "type": "num",
   "q": "An employee earns £45,000. What is the employer's Class 1 NIC, ignoring the employment allowance?",
   "a": 6000,
   "unit": "£",
   "why": "(45,000 − 5,000) × 15% = 6,000.",
   "video": "7.1"
  },
  {
   "type": "num",
   "q": "Taxable benefits are £12,000. What is the employer's Class 1A NIC?",
   "a": 1800,
   "unit": "£",
   "why": "12,000 × 15% = 1,800.",
   "video": "7.2"
  },
  {
   "type": "num",
   "q": "Trading profits are £25,000. What is the Class 4 NIC?",
   "a": 745.8,
   "unit": "£",
   "why": "(25,000 − 12,570) × 6% = 12,430 × 6% = 745.80.",
   "video": "7.3"
  },
  {
   "type": "num",
   "q": "A higher rate taxpayer pays £8,000 net into a personal pension. By how much is the basic rate band extended?",
   "a": 10000,
   "unit": "£",
   "why": "Gross 8,000 × 100/80 = 10,000.",
   "video": "7.4"
  },
  {
   "type": "mcq",
   "q": "Which income counts as relevant earnings for pension relief?",
   "opts": [
    "Dividends",
    "Rental income",
    "Trading profits",
    "Bank interest"
   ],
   "a": 2,
   "why": "Relevant earnings are employment income and trading profits.",
   "video": "7.4"
  },
  {
   "type": "num",
   "q": "Adjusted income is £290,000 and threshold income £230,000. What is the annual allowance?",
   "a": 45000,
   "unit": "£",
   "why": "60,000 − (30,000 ÷ 2) = 45,000.",
   "video": "7.5"
  },
  {
   "type": "match",
   "q": "Match each NIC class to who pays it.",
   "pairs": [
    [
     "Class 1 primary",
     "Employee"
    ],
    [
     "Class 1 secondary",
     "Employer on earnings"
    ],
    [
     "Class 1A",
     "Employer on benefits"
    ],
    [
     "Class 4",
     "Self-employed on profits"
    ]
   ],
   "why": "Each class has its own payer.",
   "video": "7.3"
  }
 ],
 "8": [
  {
   "type": "sort",
   "q": "Chargeable or exempt?",
   "cats": [
    "Chargeable",
    "Exempt"
   ],
   "items": [
    [
     "Quoted shares",
     0
    ],
    [
     "A car",
     1
    ],
    [
     "Gilts",
     1
    ],
    [
     "A holiday cottage",
     0
    ],
    [
     "A racehorse",
     1
    ]
   ],
   "why": "Cars, gilts and wasting chattels are exempt.",
   "video": "8.1"
  },
  {
   "type": "num",
   "q": "Current-year gains £15,000; losses brought forward £20,000. How much loss is carried forward to next year?",
   "a": 8000,
   "unit": "£",
   "why": "Use 12,000 to bring gains to the £3,000 AEA; 20,000 − 12,000 = 8,000.",
   "video": "8.2"
  },
  {
   "type": "num",
   "q": "Taxable income £30,000; taxable gains after the AEA £10,000. What is the CGT?",
   "a": 1938,
   "unit": "£",
   "why": "7,700 × 18% = 1,386 + 2,300 × 24% = 552 → 1,938.",
   "video": "8.3"
  },
  {
   "type": "num",
   "q": "Land cost £80,000. Part is sold for £50,000; the rest is worth £150,000. What is the gain?",
   "a": 30000,
   "unit": "£",
   "why": "Cost 80,000 × 50 ÷ 200 = 20,000; gain 50,000 − 20,000 = 30,000.",
   "video": "8.4"
  },
  {
   "type": "num",
   "q": "A painting cost £3,000 and sold for £7,500. What is the chargeable gain?",
   "a": 2500,
   "unit": "£",
   "why": "Normal 4,500; cap 5/3 × 1,500 = 2,500.",
   "video": "8.5"
  },
  {
   "type": "num",
   "q": "A chattel cost £10,000 and sold for £2,000. What is the allowable loss?",
   "a": 4000,
   "unit": "£",
   "why": "Deemed proceeds £6,000: loss 10,000 − 6,000 = 4,000.",
   "video": "8.5"
  },
  {
   "type": "mcq",
   "q": "A house is owned for 8 years and lived in for the first 5 only. What fraction of the gain is chargeable?",
   "opts": [
    "3/8",
    "2.25/8",
    "2.5/8",
    "Nil"
   ],
   "a": 1,
   "why": "Exempt 5 + 0.75 = 5.75; chargeable 2.25/8.",
   "video": "8.6"
  },
  {
   "type": "match",
   "q": "Match each period to its PRR treatment.",
   "pairs": [
    [
     "Last 9 months of ownership",
     "Always exempt"
    ],
    [
     "Working abroad, returned after",
     "Deemed occupation"
    ],
    [
     "Up to 3 years for any reason",
     "Deemed if occupied before and after"
    ],
    [
     "Let after moving out, never returned",
     "Chargeable"
    ]
   ],
   "why": "These are the PRR rules.",
   "video": "8.6"
  }
 ],
 "9": [
  {
   "type": "order",
   "q": "Put the matching rules for an individual's share disposal in order.",
   "items": [
    "Same-day acquisitions",
    "Acquisitions in the next 30 days",
    "The share pool"
   ],
   "why": "Same day, next 30 days (earliest first), then the pool.",
   "video": "9.1"
  },
  {
   "type": "num",
   "q": "A pool holds 20,000 shares costing £50,000. 8,000 are sold for £30,000. What is the gain?",
   "a": 10000,
   "unit": "£",
   "why": "Cost 50,000 × 8/20 = 20,000; 30,000 − 20,000 = 10,000.",
   "video": "9.2"
  },
  {
   "type": "num",
   "q": "A pool of 6,000 shares cost £9,000. A 1 for 3 rights issue at £2 is taken up. What is the pool's cost afterwards?",
   "a": 13000,
   "unit": "£",
   "why": "2,000 new shares × £2 = 4,000; 9,000 + 4,000 = 13,000.",
   "video": "9.3"
  },
  {
   "type": "mcq",
   "q": "In a takeover, Kim receives only shares in the acquiring company. What is the CGT effect?",
   "opts": [
    "A disposal at market value",
    "No disposal: new shares take the old cost",
    "A part disposal",
    "An exempt disposal with a new base cost at MV"
   ],
   "a": 1,
   "why": "Paper-for-paper exchanges are not disposals.",
   "video": "9.3"
  },
  {
   "type": "num",
   "q": "A gain of £200,000 qualifies for business asset disposal relief. The AEA has been used elsewhere. What is the CGT?",
   "a": 28000,
   "unit": "£",
   "why": "200,000 × 14% = 28,000.",
   "video": "9.4"
  },
  {
   "type": "num",
   "q": "Gift of unquoted trading shares: gain £90,000. Company's chargeable business assets £600,000; total chargeable assets £800,000. How much gain can be held over?",
   "a": 67500,
   "unit": "£",
   "why": "90,000 × 600/800 = 67,500.",
   "video": "9.5"
  },
  {
   "type": "num",
   "q": "A building used in the trade is sold for £300,000 (gain £80,000). A replacement costing £260,000 is bought a year later. How much gain is chargeable now?",
   "a": 40000,
   "unit": "£",
   "why": "Proceeds not reinvested 40,000 are chargeable; the other 40,000 is rolled over.",
   "video": "9.6"
  },
  {
   "type": "sort",
   "q": "Qualifying asset for rollover relief?",
   "cats": [
    "Qualifies",
    "Doesn't"
   ],
   "items": [
    [
     "Factory used in the trade",
     0
    ],
    [
     "Goodwill of a sole trade",
     0
    ],
    [
     "Shares in a trading company",
     1
    ],
    [
     "Fixed plant",
     0
    ],
    [
     "A let investment flat",
     1
    ]
   ],
   "why": "Land and buildings, fixed plant and goodwill used in the trade qualify; shares and investments don't.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "sort",
   "q": "Exempt, PET or CLT?",
   "cats": [
    "Exempt",
    "PET",
    "CLT"
   ],
   "items": [
    [
     "Gift to a spouse",
     0
    ],
    [
     "Cash to a nephew",
     1
    ],
    [
     "Shares into a discretionary trust",
     2
    ],
    [
     "Gift to a UK charity",
     0
    ],
    [
     "House to a daughter",
     1
    ]
   ],
   "why": "Spouse and charity gifts are exempt; gifts to individuals are PETs; gifts into most trusts are CLTs.",
   "video": "10.1"
  },
  {
   "type": "num",
   "q": "A grandparent gives £6,000 to a grandchild on their marriage. No other gifts this year or last. What is the PET?",
   "a": 0,
   "unit": "£",
   "why": "6,000 − 2,500 marriage − 3,000 − 3,000 annual exemptions = nil.",
   "video": "10.2"
  },
  {
   "type": "num",
   "q": "A CLT of £360,000 after exemptions is made; no earlier CLTs; the donor pays the tax. What is the lifetime tax?",
   "a": 8750,
   "unit": "£",
   "why": "Excess 35,000 × 25% = 8,750.",
   "video": "10.3"
  },
  {
   "type": "match",
   "q": "Match the years between gift and death to the taper relief.",
   "pairs": [
    [
     "Under 3 years",
     "0%"
    ],
    [
     "3 to 4 years",
     "20%"
    ],
    [
     "4 to 5 years",
     "40%"
    ],
    [
     "6 to 7 years",
     "80%"
    ]
   ],
   "why": "Taper relief reduces death tax on older gifts.",
   "video": "10.4"
  },
  {
   "type": "num",
   "q": "A PET of £400,000 made 4½ years before death; the full NRB of £325,000 is available. What is the death tax?",
   "a": 18000,
   "unit": "£",
   "why": "75,000 × 40% = 30,000 less 40% taper = 18,000.",
   "video": "10.4"
  },
  {
   "type": "num",
   "q": "Estate £900,000 including a home of £350,000 left to children. No lifetime gifts. Full NRB and RNRB, nothing transferred. What is the IHT?",
   "a": 160000,
   "unit": "£",
   "why": "900,000 − 325,000 − 175,000 = 400,000 × 40% = 160,000.",
   "video": "10.5"
  },
  {
   "type": "mcq",
   "q": "A widow's husband died using none of his nil rate band. What is her nil rate band at death?",
   "opts": [
    "£325,000",
    "£500,000",
    "£650,000",
    "£1,000,000"
   ],
   "a": 2,
   "why": "Her own £325,000 plus his unused 100%.",
   "video": "10.5"
  },
  {
   "type": "num",
   "q": "A person dies on 10 March 2026. By what date (day of month) in September 2026 is IHT on the estate due? Enter the day.",
   "a": 30,
   "unit": "",
   "why": "Six months after the end of March 2026: 30 September 2026.",
   "video": "10.6"
  }
 ],
 "11": [
  {
   "type": "mcq",
   "q": "Financial year 2025 runs…",
   "opts": [
    "6 April 2025 to 5 April 2026",
    "1 January to 31 December 2025",
    "1 April 2025 to 31 March 2026",
    "1 April 2024 to 31 March 2025"
   ],
   "a": 2,
   "why": "Financial years run 1 April to 31 March and are named after the year they start.",
   "video": "11.1"
  },
  {
   "type": "sort",
   "q": "Included in TTP, or not?",
   "cats": [
    "In TTP",
    "Not in TTP"
   ],
   "items": [
    [
     "Rent received",
     0
    ],
    [
     "Dividends from a UK company",
     1
    ],
    [
     "Bank interest received",
     0
    ],
    [
     "Chargeable gain on a warehouse",
     0
    ],
    [
     "Dividends paid",
     1
    ]
   ],
   "why": "Dividends received are exempt and dividends paid aren't deductible.",
   "video": "11.2"
  },
  {
   "type": "num",
   "q": "Net profit £50,000 after depreciation £8,000 and including interest received £3,000. Capital allowances £10,000. What is trading profit?",
   "a": 45000,
   "unit": "£",
   "why": "50,000 + 8,000 − 3,000 − 10,000 = 45,000.",
   "video": "11.3"
  },
  {
   "type": "num",
   "q": "Trading profit £200,000; property income £10,000; interest £5,000; QCD £15,000. What is TTP?",
   "a": 200000,
   "unit": "£",
   "why": "215,000 − 15,000 = 200,000.",
   "video": "11.4"
  },
  {
   "type": "num",
   "q": "No associates; 12-month period; augmented profits = TTP = £300,000. What is the corporation tax?",
   "a": 75000,
   "unit": "£",
   "why": "Above £250,000: 300,000 × 25% = 75,000.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "No associates; 12-month period; TTP = augmented profits = £150,000. What is the corporation tax?",
   "a": 36000,
   "unit": "£",
   "why": "37,500 − 3/200 × 100,000 × 1 = 37,500 − 1,500 = 36,000.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "A company has two associated companies. What is its upper limit for a 12-month period?",
   "a": 83333,
   "unit": "£",
   "why": "250,000 ÷ 3 = 83,333.",
   "video": "11.5",
   "tol": 1
  },
  {
   "type": "order",
   "q": "A 16-month period of account starts on 1 January 2025. Put its accounting periods in order.",
   "items": [
    "1 January 2025 to 31 December 2025",
    "1 January 2026 to 30 April 2026"
   ],
   "why": "12 months, then the remaining 4 months.",
   "video": "11.6"
  }
 ],
 "12": [
  {
   "type": "num",
   "q": "A company's trading loss is £50,000. It has property income of £8,000 this year and total profits of £30,000 last year. After current-year and carry-back claims, how much loss is carried forward?",
   "a": 12000,
   "unit": "£",
   "why": "50,000 − 8,000 − 30,000 = 12,000.",
   "video": "12.1"
  },
  {
   "type": "mcq",
   "q": "Which loss relief lets a company choose how much loss to use?",
   "opts": [
    "Current period",
    "Carry back 12 months",
    "Carry forward",
    "Terminal loss relief"
   ],
   "a": 2,
   "why": "Carry forward claims can be restricted; the others are all or nothing.",
   "video": "12.2"
  },
  {
   "type": "num",
   "q": "Proceeds £90,000; cost £40,000 in 2001; indexation factor 0.540. What is the company's chargeable gain?",
   "a": 28400,
   "unit": "£",
   "why": "Unindexed 50,000 − indexation 21,600 = 28,400.",
   "video": "12.3"
  },
  {
   "type": "num",
   "q": "Proceeds £60,000; cost £55,000; indexation factor 0.300. What is the company's chargeable gain or loss?",
   "a": 0,
   "unit": "£",
   "why": "Indexation (16,500) can only reduce the 5,000 gain to nil.",
   "video": "12.3"
  },
  {
   "type": "order",
   "q": "Put the share matching rules for a company in order.",
   "items": [
    "Same-day acquisitions",
    "Acquisitions in the previous 9 days",
    "The FA 1985 share pool"
   ],
   "why": "Same day, previous nine days, then the pool.",
   "video": "12.4"
  },
  {
   "type": "num",
   "q": "A company's pool: 5,000 shares, indexed cost £20,000. It sells 2,000 for £11,000. What is the gain?",
   "a": 3000,
   "unit": "£",
   "why": "Indexed cost 20,000 × 2/5 = 8,000; 11,000 − 8,000 = 3,000.",
   "video": "12.4"
  },
  {
   "type": "sort",
   "q": "Which subsidiaries of P are in its group relief group?",
   "cats": [
    "In the group",
    "Not in the group"
   ],
   "items": [
    [
     "P owns 100% of Q",
     0
    ],
    [
     "P owns 75% of R",
     0
    ],
    [
     "P owns 70% of S",
     1
    ],
    [
     "P owns 80% of T; T owns 80% of U (U)",
     1
    ]
   ],
   "why": "Effective interest must be at least 75%: U is 64%.",
   "video": "12.5"
  },
  {
   "type": "mcq",
   "q": "A owns 75% of B and B owns 75% of C. Which is true?",
   "opts": [
    "C is in A's group relief and gains groups",
    "C is in A's gains group only",
    "C is in A's group relief group only",
    "C is in neither"
   ],
   "a": 1,
   "why": "Effective 56.25%: below 75% for group relief, but over 50% with 75% at each level for gains.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "num",
   "q": "A trader's taxable supplies first exceed £90,000 over the 12 months to 30 April 2026. By what day in May 2026 must it notify HMRC? (enter the day number)",
   "a": 30,
   "unit": "",
   "why": "Within 30 days of the end of the month: 30 May 2026, registered from 1 June.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "Pre-registration VAT: machinery bought 3 years ago and still held £1,800; legal fees 4 months ago £300; consultancy 9 months ago £500. How much is recoverable?",
   "a": 2100,
   "unit": "£",
   "why": "Goods within 4 years and still held, services within 6 months: 1,800 + 300.",
   "video": "13.2"
  },
  {
   "type": "mcq",
   "q": "Goods are delivered on 1 June, invoiced on 25 June and paid on 5 June. What is the tax point?",
   "opts": [
    "1 June",
    "5 June",
    "25 June",
    "30 June"
   ],
   "a": 1,
   "why": "Payment before the basic tax point creates an actual tax point on 5 June.",
   "video": "13.2"
  },
  {
   "type": "sort",
   "q": "Sort each supply.",
   "cats": [
    "Taxable (any rate)",
    "Exempt"
   ],
   "items": [
    [
     "Fresh apples",
     0
    ],
    [
     "Cider",
     0
    ],
    [
     "Insurance",
     1
    ],
    [
     "Domestic fuel",
     0
    ],
    [
     "Lending money",
     1
    ]
   ],
   "why": "Zero-rated and reduced-rated supplies are still taxable; insurance and finance are exempt.",
   "video": "13.3"
  },
  {
   "type": "num",
   "q": "Standard-rated sales £50,000; standard-rated purchases £20,000; customer entertaining £1,000 (all excluding VAT). What is the VAT payable?",
   "a": 6000,
   "unit": "£",
   "why": "10,000 − 4,000; entertaining VAT is blocked.",
   "video": "13.4"
  },
  {
   "type": "match",
   "q": "Match each penalty trigger to its result.",
   "pairs": [
    [
     "4th late quarterly return",
     "£200 penalty"
    ],
    [
     "VAT unpaid at day 15",
     "3% of tax unpaid"
    ],
    [
     "VAT still unpaid at day 30",
     "Further 3%"
    ],
    [
     "From day 31",
     "10% a year"
    ]
   ],
   "why": "The points-based and late payment rules for VAT.",
   "video": "13.4"
  },
  {
   "type": "mcq",
   "q": "Which is true of a VAT group?",
   "opts": [
    "Each member files its own return",
    "Intra-group supplies are ignored",
    "Members are not liable for each other's VAT",
    "Only 100% subsidiaries can join"
   ],
   "a": 1,
   "why": "One return, intra-group supplies ignored, joint and several liability, common control.",
   "video": "13.5"
  },
  {
   "type": "match",
   "q": "Match each scheme to its joining limit.",
   "pairs": [
    [
     "Cash accounting",
     "£1.35m"
    ],
    [
     "Annual accounting",
     "£1.35m (same)"
    ],
    [
     "Flat rate scheme",
     "£150,000"
    ],
    [
     "Compulsory registration",
     "£90,000"
    ]
   ],
   "why": "Learn these limits for the exam.",
   "video": "13.6"
  }
 ],
 "14": [
  {
   "type": "match",
   "q": "Match each 2025/26 event to its deadline.",
   "pairs": [
    [
     "Notify chargeability",
     "5 October 2026"
    ],
    [
     "Paper return",
     "31 October 2026"
    ],
    [
     "Online return",
     "31 January 2027"
    ],
    [
     "Second payment on account",
     "31 July 2026"
    ]
   ],
   "why": "The key self-assessment dates.",
   "video": "14.1"
  },
  {
   "type": "num",
   "q": "Last year's income tax payable by self-assessment was £6,000. What is each payment on account this year?",
   "a": 3000,
   "unit": "£",
   "why": "50% of the previous year's relevant amount.",
   "video": "14.2"
  },
  {
   "type": "num",
   "q": "Liability for the year £9,000; payments on account £3,500 each. What is the balancing payment?",
   "a": 2000,
   "unit": "£",
   "why": "9,000 − 7,000.",
   "video": "14.2"
  },
  {
   "type": "mcq",
   "q": "A company with no associates has augmented profits of £1.2m for a 9-month period. Is it large?",
   "opts": [
    "No: under £1.5m",
    "Yes: limit £1,125,000",
    "Yes: all companies over £1m are",
    "Only if large last year"
   ],
   "a": 1,
   "why": "1.5m × 9/12 = 1,125,000, which is exceeded (ignoring the first-year exemption).",
   "video": "14.3"
  },
  {
   "type": "order",
   "q": "Put the appeal stages in order.",
   "items": [
    "Appeal to HMRC within 30 days",
    "Internal review (optional)",
    "First-tier Tribunal",
    "Upper Tribunal"
   ],
   "why": "Appeal, review, then the tribunals.",
   "video": "14.4"
  },
  {
   "type": "match",
   "q": "Match each behaviour to its discovery time limit.",
   "pairs": [
    [
     "No careless or deliberate behaviour",
     "4 years"
    ],
    [
     "Careless",
     "6 years"
    ],
    [
     "Deliberate",
     "20 years"
    ]
   ],
   "why": "Measured from the end of the tax year.",
   "video": "14.4"
  },
  {
   "type": "num",
   "q": "A deliberate but not concealed error loses tax of £10,000. What is the maximum penalty?",
   "a": 7000,
   "unit": "£",
   "why": "70% of potential lost revenue.",
   "video": "14.5"
  },
  {
   "type": "sort",
   "q": "Which are due on 31 January 2027?",
   "cats": [
    "31 January 2027",
    "Another date"
   ],
   "items": [
    [
     "2025/26 balancing payment",
     0
    ],
    [
     "2025/26 CGT",
     0
    ],
    [
     "1st POA for 2026/27",
     0
    ],
    [
     "2nd POA for 2025/26",
     1
    ],
    [
     "MFF CT for y/e 31.3.26",
     1
    ]
   ],
   "why": "The 2nd 2025/26 POA was 31 July 2026; MFF's CT is due 1 January 2027.",
   "video": "14.6"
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
