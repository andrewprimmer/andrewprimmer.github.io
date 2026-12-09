/* End-of-lecture exercises for ACCA FR Financial Reporting.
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
   "q": "Fundamental or enhancing characteristic?",
   "cats": [
    "Fundamental",
    "Enhancing"
   ],
   "items": [
    [
     "Relevance",
     0
    ],
    [
     "Faithful representation",
     0
    ],
    [
     "Comparability",
     1
    ],
    [
     "Timeliness",
     1
    ],
    [
     "Verifiability",
     1
    ],
    [
     "Understandability",
     1
    ]
   ],
   "why": "Relevance and faithful representation are fundamental; the other four enhance them.",
   "video": "1.2"
  },
  {
   "type": "match",
   "q": "Match each element to its definition.",
   "pairs": [
    [
     "Asset",
     "Present economic resource controlled"
    ],
    [
     "Liability",
     "Present obligation to transfer a resource"
    ],
    [
     "Equity",
     "Residual interest after liabilities"
    ],
    [
     "Expense",
     "Decrease in assets or increase in liabilities"
    ]
   ],
   "why": "These are the Conceptual Framework definitions.",
   "video": "1.3"
  },
  {
   "type": "mcq",
   "q": "Which measurement basis uses the present value of cash flows from using an asset?",
   "opts": [
    "Historical cost",
    "Current cost",
    "Value in use",
    "Fair value"
   ],
   "a": 2,
   "why": "Value in use is entity-specific: the PV of cash flows from continuing use.",
   "video": "1.4"
  },
  {
   "type": "num",
   "q": "Malvern's warehouse cost $2,000,000 ten years ago and is depreciated over 40 years. What is its historical cost carrying amount now?",
   "a": 1500000,
   "unit": "$",
   "why": "2,000,000 − 10 × 50,000 = 1,500,000.",
   "video": "1.4"
  },
  {
   "type": "order",
   "q": "Put the IASB's due process in order.",
   "items": [
    "Research and agenda",
    "Discussion paper",
    "Exposure draft",
    "IFRS Accounting Standard issued",
    "Post-implementation review"
   ],
   "why": "Research, discussion, exposure, standard, review.",
   "video": "1.5"
  },
  {
   "type": "mcq",
   "q": "Which statement about a principles-based framework is correct?",
   "opts": [
    "It removes the need for judgement",
    "It is harder to get around than detailed rules",
    "It has a rule for every situation",
    "It cannot be combined with rules"
   ],
   "a": 1,
   "why": "Broad principles are harder to avoid by structuring around a rule, but need judgement.",
   "video": "1.5"
  },
  {
   "type": "mcq",
   "q": "IFRS S2 deals with…",
   "opts": [
    "Revenue recognition",
    "Climate-related disclosures",
    "Leases",
    "Group accounts"
   ],
   "a": 1,
   "why": "IFRS S1 is general sustainability disclosure; S2 is climate.",
   "video": "1.6"
  },
  {
   "type": "sort",
   "q": "Should Malvern recognise it as an asset now?",
   "cats": [
    "Recognise",
    "Do not recognise"
   ],
   "items": [
    [
     "A press bought for cash",
     0
    ],
    [
     "An internally built cider brand",
     1
    ],
    [
     "Trade receivables from supermarkets",
     0
    ],
    [
     "A skilled workforce",
     1
    ],
    [
     "A brand bought from a rival",
     0
    ]
   ],
   "why": "Recognise items that meet the asset definition and can be measured faithfully; staff and internal brands can't.",
   "video": "1.3"
  }
 ],
 "2": [
  {
   "type": "sort",
   "q": "Capitalise or expense when Malvern installs a new press?",
   "cats": [
    "Capitalise",
    "Expense"
   ],
   "items": [
    [
     "Delivery",
     0
    ],
    [
     "Installation",
     0
    ],
    [
     "Testing",
     0
    ],
    [
     "Staff training",
     1
    ],
    [
     "Head office admin",
     1
    ],
    [
     "Launch party",
     1
    ]
   ],
   "why": "Only costs needed to bring the asset to working condition are capitalised.",
   "video": "2.1"
  },
  {
   "type": "num",
   "q": "A $2,000,000 loan at 7.5% funds a building. Construction runs for 8 months of the year and idle funds earn $12,000. How much is capitalised?",
   "a": 88000,
   "unit": "$",
   "why": "2,000,000 × 7.5% × 8/12 = 100,000 − 12,000 = 88,000.",
   "video": "2.2"
  },
  {
   "type": "num",
   "q": "A $600,000 kiln has a lining costing $60,000 that lasts 3 years; the rest lasts 15 years. What is annual depreciation?",
   "a": 56000,
   "unit": "$",
   "why": "60,000 ÷ 3 = 20,000; 540,000 ÷ 15 = 36,000; total 56,000.",
   "video": "2.3"
  },
  {
   "type": "num",
   "q": "Equipment cost $90,000 with residual $10,000 and a 5-year life. After 2 years, the remaining life is revised to 4 years (residual unchanged). What is the new annual charge?",
   "a": 12000,
   "unit": "$",
   "why": "Carrying amount 90,000 − 2 × 16,000 = 58,000; (58,000 − 10,000) ÷ 4 = 12,000.",
   "video": "2.4"
  },
  {
   "type": "mcq",
   "q": "A revaluation gain on property is recognised in…",
   "opts": [
    "Profit or loss",
    "Other comprehensive income",
    "Retained earnings directly",
    "Share premium"
   ],
   "a": 1,
   "why": "Gains go to OCI and accumulate in the revaluation surplus.",
   "video": "2.5"
  },
  {
   "type": "num",
   "q": "Property carried at $1,400,000 (after revaluation) is sold for $1,550,000. What gain goes to profit or loss?",
   "a": 150000,
   "unit": "$",
   "why": "Proceeds less carrying amount; the surplus is transferred to retained earnings separately.",
   "video": "2.5"
  },
  {
   "type": "match",
   "q": "Match each item to its treatment.",
   "pairs": [
    [
     "Grant for an asset",
     "Deferred income or deduct from cost"
    ],
    [
     "Grant for wages",
     "Income as the wages are expensed"
    ],
    [
     "Grant repayable",
     "Change in estimate"
    ],
    [
     "Change in useful life",
     "Prospective adjustment"
    ]
   ],
   "why": "IAS 20 matches grants to costs; estimates change prospectively.",
   "video": "2.6"
  },
  {
   "type": "num",
   "q": "A $300,000 grant relates to an asset with a 6-year life. How much grant income is recognised each year?",
   "a": 50000,
   "unit": "$",
   "why": "300,000 ÷ 6 = 50,000.",
   "video": "2.6"
  }
 ],
 "3": [
  {
   "type": "sort",
   "q": "Investment property, PPE or inventory?",
   "cats": [
    "Investment property",
    "PPE",
    "Inventory"
   ],
   "items": [
    [
     "Offices let to unrelated tenants",
     0
    ],
    [
     "Malvern's own warehouse",
     1
    ],
    [
     "Flats built to sell",
     2
    ],
    [
     "Land held for capital growth",
     0
    ],
    [
     "Head office",
     1
    ]
   ],
   "why": "IP earns rentals or appreciation; PPE is used in the business; inventory is held for sale.",
   "video": "3.1"
  },
  {
   "type": "num",
   "q": "Investment property cost $2,500,000. At the year end its fair value is $2,750,000. Under the fair value model, what gain is recognised in profit or loss?",
   "a": 250000,
   "unit": "$",
   "why": "2,750,000 − 2,500,000.",
   "video": "3.2"
  },
  {
   "type": "mcq",
   "q": "Under the IAS 40 cost model, investment property is…",
   "opts": [
    "Not depreciated",
    "Depreciated, with fair value disclosed",
    "Revalued through OCI",
    "Held at the lower of cost and NRV"
   ],
   "a": 1,
   "why": "The cost model follows IAS 16, plus fair value disclosure.",
   "video": "3.2"
  },
  {
   "type": "match",
   "q": "Match each item to its treatment.",
   "pairs": [
    [
     "Purchased brand",
     "Recognise at cost"
    ],
    [
     "Internally generated brand",
     "Never recognise"
    ],
    [
     "Research",
     "Expense"
    ],
    [
     "Purchased goodwill",
     "Impairment test each year"
    ]
   ],
   "why": "IAS 38 and IFRS 3 treatments.",
   "video": "3.3"
  },
  {
   "type": "num",
   "q": "Malvern pays $3,400,000 for a business with identifiable net assets at fair value of $2,950,000. What is goodwill?",
   "a": 450000,
   "unit": "$",
   "why": "3,400,000 − 2,950,000.",
   "video": "3.4"
  },
  {
   "type": "num",
   "q": "Development spending was $40,000 a month for 12 months. The criteria were all met from 1 September. How much is capitalised for the year to 31 December?",
   "a": 160000,
   "unit": "$",
   "why": "Four months (Sep–Dec) × 40,000.",
   "video": "3.5"
  },
  {
   "type": "mcq",
   "q": "Which is NOT one of the criteria for capitalising development costs?",
   "opts": [
    "Technical feasibility",
    "Adequate resources to complete",
    "The project is already profitable",
    "Costs can be measured reliably"
   ],
   "a": 2,
   "why": "It must be probable that future benefits will flow, not already profitable.",
   "video": "3.5"
  },
  {
   "type": "num",
   "q": "A patent costing $120,000 with an 8-year life is bought on 1 October. With a 31 December year end, what is the first year's amortisation?",
   "a": 3750,
   "unit": "$",
   "why": "120,000 ÷ 8 = 15,000 × 3/12 = 3,750.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "sort",
   "q": "External or internal indicator of impairment?",
   "cats": [
    "External",
    "Internal"
   ],
   "items": [
    [
     "Market interest rates rise",
     0
    ],
    [
     "Machine damaged in a flood",
     1
    ],
    [
     "Competitor's new technology",
     0
    ],
    [
     "Plan to close the plant",
     1
    ],
    [
     "Cash flows worse than budget",
     1
    ]
   ],
   "why": "External indicators come from the market and economy; internal ones from the asset and the business.",
   "video": "4.1"
  },
  {
   "type": "num",
   "q": "Carrying amount $650,000; FVLCD $520,000; value in use $580,000. What is the impairment loss?",
   "a": 70000,
   "unit": "$",
   "why": "RA is the higher, 580,000; 650,000 − 580,000.",
   "video": "4.2"
  },
  {
   "type": "num",
   "q": "A machine will generate $50,000 a year for 3 years. Discount factors: 0.909, 0.826, 0.751. What is its value in use?",
   "a": 124300,
   "unit": "$",
   "why": "50,000 × 2.486 = 124,300.",
   "video": "4.2"
  },
  {
   "type": "num",
   "q": "A CGU has goodwill $80,000, PPE $400,000 and a licence $100,000. Recoverable amount is $460,000. What is the PPE after the impairment?",
   "a": 368000,
   "unit": "$",
   "why": "Loss 120,000: goodwill 80,000; remaining 40,000 pro rata: PPE 32,000. 400,000 − 32,000.",
   "video": "4.3"
  },
  {
   "type": "order",
   "q": "Put the allocation of a CGU impairment loss in order.",
   "items": [
    "Any specifically damaged asset",
    "Goodwill",
    "Other assets pro rata to carrying amount"
   ],
   "why": "Specific assets, then goodwill, then pro rata.",
   "video": "4.3"
  },
  {
   "type": "mcq",
   "q": "An impairment loss on goodwill recognised last year…",
   "opts": [
    "Can be reversed through profit",
    "Can be reversed through OCI",
    "Can never be reversed",
    "Is reversed when the CGU is sold"
   ],
   "a": 2,
   "why": "IAS 36 prohibits reversing goodwill impairments.",
   "video": "4.4"
  },
  {
   "type": "num",
   "q": "An asset held for sale has carrying amount $400,000, fair value $380,000 and costs to sell $12,000. At what amount is it carried?",
   "a": 368000,
   "unit": "$",
   "why": "Lower of 400,000 and 380,000 − 12,000 = 368,000.",
   "video": "4.5"
  },
  {
   "type": "mcq",
   "q": "How is a discontinued operation shown in the statement of profit or loss?",
   "opts": [
    "Each line split between continuing and discontinued",
    "A single amount after profit from continuing operations",
    "Only in the notes",
    "Through OCI"
   ],
   "a": 1,
   "why": "IFRS 5 requires a single amount on the face, with analysis in the notes.",
   "video": "4.6"
  }
 ],
 "5": [
  {
   "type": "num",
   "q": "Cost per unit is $20. Selling price is $24, with $3 to complete and $2 to sell. What is each unit valued at?",
   "a": 19,
   "unit": "$",
   "why": "NRV = 24 − 3 − 2 = 19, lower than cost.",
   "video": "5.1"
  },
  {
   "type": "sort",
   "q": "Include in the cost of inventory?",
   "cats": [
    "Include",
    "Exclude"
   ],
   "items": [
    [
     "Direct labour",
     0
    ],
    [
     "Factory rent",
     0
    ],
    [
     "Abnormal waste",
     1
    ],
    [
     "Selling costs",
     1
    ],
    [
     "Head office admin",
     1
    ],
    [
     "Materials",
     0
    ]
   ],
   "why": "Production costs at normal levels are included; waste, admin and selling costs are not.",
   "video": "5.1"
  },
  {
   "type": "num",
   "q": "Opening 400 units at $10; purchased 600 at $12; 700 units sold. What is closing inventory under FIFO?",
   "a": 3600,
   "unit": "$",
   "why": "Closing 300 units from the latest purchase at $12.",
   "video": "5.2"
  },
  {
   "type": "mcq",
   "q": "Which cost formula is NOT permitted under IAS 2?",
   "opts": [
    "FIFO",
    "Weighted average",
    "LIFO",
    "Specific identification"
   ],
   "a": 2,
   "why": "LIFO is prohibited.",
   "video": "5.2"
  },
  {
   "type": "match",
   "q": "Match each item at Teme Valley Farms to its standard.",
   "pairs": [
    [
     "Apple trees",
     "IAS 16"
    ],
    [
     "Sheep",
     "IAS 41"
    ],
    [
     "Picked apples in store",
     "IAS 2"
    ],
    [
     "Apples still on the tree",
     "IAS 41"
    ]
   ],
   "why": "Bearer plants are PPE; living animals and growing produce are biological assets; harvested produce is inventory.",
   "video": "5.3"
  },
  {
   "type": "num",
   "q": "At harvest, produce has a market value of $75,000 and costs to sell of $5,000. At what cost does it enter inventory?",
   "a": 70000,
   "unit": "$",
   "why": "Fair value less costs to sell at the point of harvest.",
   "video": "5.4"
  },
  {
   "type": "mcq",
   "q": "Which is the strongest indicator of an entity's functional currency?",
   "opts": [
    "The currency of its share capital",
    "The currency that mainly influences its selling prices",
    "Its parent's currency",
    "The currency of its bank account"
   ],
   "a": 1,
   "why": "Sales prices and costs are primary indicators; financing is secondary.",
   "video": "5.5"
  },
  {
   "type": "num",
   "q": "A €50,000 payable was recorded when €1.25 = $1. At the year end €1.20 = $1. What exchange loss is recognised (to the nearest $)?",
   "a": 1667,
   "unit": "$",
   "why": "50,000 ÷ 1.20 = 41,667 − 40,000 = 1,667.",
   "video": "5.6"
  }
 ],
 "6": [
  {
   "type": "sort",
   "q": "Financial asset, financial liability or neither?",
   "cats": [
    "Financial asset",
    "Financial liability",
    "Neither"
   ],
   "items": [
    [
     "Trade receivables",
     0
    ],
    [
     "Bank overdraft",
     1
    ],
    [
     "Inventory",
     2
    ],
    [
     "Redeemable preference shares issued",
     1
    ],
    [
     "Prepayment for rent",
     2
    ],
    [
     "Shares held in a listed company",
     0
    ]
   ],
   "why": "Financial instruments are contractual rights or obligations to cash or financial assets.",
   "video": "6.1"
  },
  {
   "type": "mcq",
   "q": "Redeemable preference shares with a fixed dividend are presented as…",
   "opts": [
    "Equity",
    "A financial liability",
    "Share premium",
    "Retained earnings"
   ],
   "a": 1,
   "why": "There is an unavoidable obligation to pay cash.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "Malvern issues 2,000,000 $0.50 shares at $1.50 with issue costs of $80,000. By how much does share premium increase?",
   "a": 1920000,
   "unit": "$",
   "why": "(1.50 − 0.50) × 2,000,000 = 2,000,000 − 80,000.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "A loan is recognised at $1,850,000. The effective rate is 8% and the annual coupon paid is $100,000. What is the carrying amount after one year?",
   "a": 1898000,
   "unit": "$",
   "why": "1,850,000 + 148,000 − 100,000.",
   "video": "6.3"
  },
  {
   "type": "num",
   "q": "A $1,000,000 convertible bond has a liability component of $910,000. What is the equity component?",
   "a": 90000,
   "unit": "$",
   "why": "Proceeds less the liability component.",
   "video": "6.4"
  },
  {
   "type": "match",
   "q": "Match each financial asset to its usual measurement.",
   "pairs": [
    [
     "Bond held to collect interest and principal",
     "Amortised cost"
    ],
    [
     "Shares held for trading",
     "FVTPL"
    ],
    [
     "Strategic shares, election made",
     "FVOCI, no recycling"
    ],
    [
     "Bonds held to collect and sell",
     "FVOCI, recycled"
    ]
   ],
   "why": "IFRS 9 categories depend on business model and cash flow characteristics.",
   "video": "6.5"
  },
  {
   "type": "num",
   "q": "Shares bought for $40,000 plus $800 costs are measured at FVTPL. At the year end they are worth $43,000. What gain goes to profit or loss?",
   "a": 3000,
   "unit": "$",
   "why": "Under FVTPL transaction costs are expensed; gain 43,000 − 40,000.",
   "video": "6.5"
  },
  {
   "type": "mcq",
   "q": "Receivables are factored without recourse for less than their face value. The difference is…",
   "opts": [
    "A loan",
    "An expense on derecognition",
    "Added to receivables",
    "Shown in equity"
   ],
   "a": 1,
   "why": "Risks and rewards pass to the factor, so derecognise and expense the difference.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "sort",
   "q": "Lease or not a lease?",
   "cats": [
    "Lease",
    "Not a lease"
   ],
   "items": [
    [
     "A named bottling machine Malvern controls for 3 years",
     0
    ],
    [
     "A courier service using any of its vans",
     1
    ],
    [
     "A specific warehouse unit for 10 years",
     0
    ],
    [
     "Storage space the owner can move at will",
     1
    ]
   ],
   "why": "A lease needs an identified asset and control of its use.",
   "video": "7.1"
  },
  {
   "type": "num",
   "q": "Lease payments are $80,000 a year in arrears for 3 years. The 3-year annuity factor at 6% is 2.673. What is the initial lease liability?",
   "a": 213840,
   "unit": "$",
   "why": "80,000 × 2.673.",
   "video": "7.2"
  },
  {
   "type": "num",
   "q": "Lease liability $150,000; initial direct costs $4,000; dismantling provision $10,000; incentive received $6,000. What is the right-of-use asset?",
   "a": 158000,
   "unit": "$",
   "why": "150,000 + 4,000 + 10,000 − 6,000.",
   "video": "7.2"
  },
  {
   "type": "num",
   "q": "Opening lease liability $250,000; rate 6%; payment in arrears $60,000. What is the closing liability?",
   "a": 205000,
   "unit": "$",
   "why": "250,000 + 15,000 − 60,000.",
   "video": "7.3"
  },
  {
   "type": "mcq",
   "q": "A right-of-use asset is depreciated over…",
   "opts": [
    "The useful life always",
    "The lease term always",
    "The shorter of lease term and useful life, unless ownership transfers",
    "20 years"
   ],
   "a": 2,
   "why": "If ownership transfers or a purchase option is reasonably certain, use the useful life.",
   "video": "7.3"
  },
  {
   "type": "num",
   "q": "The lease liability is $205,000 at the end of year 1 and $157,300 at the end of year 2. What is the current liability at the end of year 1?",
   "a": 47700,
   "unit": "$",
   "why": "205,000 − 157,300.",
   "video": "7.4"
  },
  {
   "type": "match",
   "q": "Match each arrangement to its treatment.",
   "pairs": [
    [
     "6-month forklift rental",
     "Short-term exemption: expense"
    ],
    [
     "Laptops for staff",
     "Low-value exemption: expense"
    ],
    [
     "5-year lorry lease",
     "ROU asset and liability"
    ],
    [
     "Haulage service, any lorry",
     "Not a lease: expense"
    ]
   ],
   "why": "Exemptions are optional for short-term and low-value leases; services aren't leases.",
   "video": "7.5"
  },
  {
   "type": "num",
   "q": "An asset with carrying amount $600,000 is sold at fair value $1,000,000 and leased back; the PV of lease payments is $400,000. What gain is recognised?",
   "a": 240000,
   "unit": "$",
   "why": "Total gain 400,000 × (1,000,000 − 400,000) ÷ 1,000,000 = 240,000.",
   "video": "7.6"
  }
 ],
 "8": [
  {
   "type": "sort",
   "q": "Provision, disclose or nothing?",
   "cats": [
    "Provision",
    "Disclose only",
    "Nothing"
   ],
   "items": [
    [
     "Probable loss of a lawsuit",
     0
    ],
    [
     "Possible loss of a lawsuit",
     1
    ],
    [
     "Remote chance of a claim",
     2
    ],
    [
     "Probable gain from a lawsuit",
     1
    ],
    [
     "Planned staff training",
     2
    ]
   ],
   "why": "IAS 37: probable outflows are provided; possible ones disclosed; probable inflows disclosed.",
   "video": "8.4"
  },
  {
   "type": "mcq",
   "q": "Which is an example of a constructive obligation?",
   "opts": [
    "A loan agreement",
    "An established public practice of refunds",
    "A board plan not yet announced",
    "A tax liability"
   ],
   "a": 1,
   "why": "Practice creates a valid expectation in others.",
   "video": "8.2"
  },
  {
   "type": "num",
   "q": "Malvern sold 4,000 units with warranties. 90% need nothing, 8% cost $20 to fix and 2% cost $150. What is the provision?",
   "a": 18400,
   "unit": "$",
   "why": "4,000 × (0.08 × 20 + 0.02 × 150) = 4,000 × 4.60.",
   "video": "8.3"
  },
  {
   "type": "num",
   "q": "A contract costs $90,000 to complete and will earn $70,000. Cancelling costs a penalty of $25,000. What is the onerous contract provision?",
   "a": 20000,
   "unit": "$",
   "why": "Net cost to fulfil 20,000 is lower than the 25,000 penalty.",
   "video": "8.5"
  },
  {
   "type": "num",
   "q": "A decommissioning provision of $200,000 is discounted at 6%. What is the unwinding charge for the first year?",
   "a": 12000,
   "unit": "$",
   "why": "200,000 × 6%, charged as a finance cost.",
   "video": "8.5"
  },
  {
   "type": "sort",
   "q": "Which costs go in a restructuring provision?",
   "cats": [
    "Include",
    "Exclude"
   ],
   "items": [
    [
     "Redundancy pay",
     0
    ],
    [
     "Retraining staff",
     1
    ],
    [
     "Relocating equipment",
     1
    ],
    [
     "Lease termination penalties",
     0
    ],
    [
     "Future operating losses",
     1
    ]
   ],
   "why": "Only direct costs of the restructuring, not those of continuing activities.",
   "video": "8.5"
  },
  {
   "type": "sort",
   "q": "Adjusting or non-adjusting? (31 December year end)",
   "cats": [
    "Adjusting",
    "Non-adjusting"
   ],
   "items": [
    [
     "Customer insolvent in January",
     0
    ],
    [
     "Fire in February",
     1
    ],
    [
     "Inventory sold below cost in January",
     0
    ],
    [
     "Share issue in February",
     1
    ],
    [
     "Discovery of a year-end fraud",
     0
    ]
   ],
   "why": "Adjusting events give evidence of conditions at the year end.",
   "video": "8.6"
  },
  {
   "type": "mcq",
   "q": "An ordinary dividend is declared on 15 February for the year ended 31 December. It is…",
   "opts": [
    "A liability at 31 December",
    "Disclosed in the notes",
    "Deducted from profit",
    "Ignored"
   ],
   "a": 1,
   "why": "No obligation existed at the year end; IAS 10 requires disclosure.",
   "video": "8.6"
  }
 ],
 "9": [
  {
   "type": "num",
   "q": "This year's tax estimate is $300,000. Last year was over-provided by $12,000. Deferred tax fell by $8,000. What is the tax charge?",
   "a": 280000,
   "unit": "$",
   "why": "300,000 − 12,000 − 8,000.",
   "video": "9.1"
  },
  {
   "type": "num",
   "q": "An asset has a carrying amount of $750,000 and a tax base of $450,000. The tax rate is 25%. What is the deferred tax liability?",
   "a": 75000,
   "unit": "$",
   "why": "300,000 × 25%.",
   "video": "9.2"
  },
  {
   "type": "mcq",
   "q": "Deferred tax on a revaluation surplus is charged to…",
   "opts": [
    "Profit or loss",
    "Other comprehensive income",
    "Current tax",
    "Share premium"
   ],
   "a": 1,
   "why": "Deferred tax follows the item it relates to.",
   "video": "9.2"
  },
  {
   "type": "sort",
   "q": "How is each change accounted for under IAS 8?",
   "cats": [
    "Retrospective",
    "Prospective"
   ],
   "items": [
    [
     "Change from FIFO to weighted average",
     0
    ],
    [
     "Revised useful life",
     1
    ],
    [
     "Prior year error",
     0
    ],
    [
     "Revised bad debt allowance",
     1
    ],
    [
     "Revised warranty provision",
     1
    ]
   ],
   "why": "Policies and errors are retrospective; estimates prospective.",
   "video": "9.3"
  },
  {
   "type": "num",
   "q": "A company had 8m shares and issued 2m at full price on 1 October. The year end is 31 December. What is the weighted average number of shares?",
   "a": 8500000,
   "unit": "",
   "why": "8m + 2m × 3/12.",
   "video": "9.4"
  },
  {
   "type": "num",
   "q": "Market price $5; 1 for 4 rights issue at $3. What is the theoretical ex-rights price (in $)?",
   "a": 4.6,
   "unit": "$",
   "why": "(4 × 5 + 3) ÷ 5 = 4.60.",
   "video": "9.4"
  },
  {
   "type": "num",
   "q": "Options over 600,000 shares at $3 are outstanding; the average market price is $4. How many free shares are added for diluted EPS?",
   "a": 150000,
   "unit": "",
   "why": "600,000 × (4 − 3) ÷ 4.",
   "video": "9.5"
  },
  {
   "type": "order",
   "q": "Put the four IFRS S1 core content pillars in the order the standard presents them.",
   "items": [
    "Governance",
    "Strategy",
    "Risk management",
    "Metrics and targets"
   ],
   "why": "The same four pillars as the TCFD recommendations.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "order",
   "q": "Put the five steps of IFRS 15 in order.",
   "items": [
    "Identify the contract",
    "Identify the performance obligations",
    "Determine the transaction price",
    "Allocate the transaction price",
    "Recognise revenue as obligations are satisfied"
   ],
   "why": "Contract, obligations, price, allocate, recognise.",
   "video": "10.1"
  },
  {
   "type": "num",
   "q": "A $1,000 bundle contains a product (SSP $900) and a service (SSP $300). How much revenue is allocated to the service?",
   "a": 250,
   "unit": "$",
   "why": "1,000 × 300 ÷ 1,200.",
   "video": "10.2"
  },
  {
   "type": "sort",
   "q": "Over time or at a point in time?",
   "cats": [
    "Over time",
    "Point in time"
   ],
   "items": [
    [
     "Monthly cleaning service",
     0
    ],
    [
     "Sale of bottled cider",
     1
    ],
    [
     "Building on the customer's land",
     0
    ],
    [
     "Sale of a standard machine",
     1
    ],
    [
     "Annual maintenance contract",
     0
    ]
   ],
   "why": "Over time if the customer benefits or controls as the work is done.",
   "video": "10.3"
  },
  {
   "type": "num",
   "q": "Contract price $8m; expected total costs $6m; costs to date $2.4m. Using the input method, what profit is recognised?",
   "a": 800000,
   "unit": "$",
   "why": "Progress 40%; revenue 3.2m − costs 2.4m = 0.8m.",
   "video": "10.4"
  },
  {
   "type": "num",
   "q": "Costs incurred $1.2m, profit recognised $0.3m, amounts billed $1.7m. What is the contract liability?",
   "a": 200000,
   "unit": "$",
   "why": "1.2 + 0.3 − 1.7 = −0.2m, a liability.",
   "video": "10.4"
  },
  {
   "type": "mcq",
   "q": "Which cost is capitalised as a cost of obtaining a contract?",
   "opts": [
    "Travel to a pitch",
    "A commission paid only if the contract is won",
    "Legal fees for a lost bid",
    "Head office costs"
   ],
   "a": 1,
   "why": "Only incremental costs that wouldn't otherwise arise.",
   "video": "10.5"
  },
  {
   "type": "mcq",
   "q": "An online marketplace that never controls the goods it lists reports as revenue…",
   "opts": [
    "The full sale price",
    "Its commission",
    "Nothing",
    "The supplier's profit"
   ],
   "a": 1,
   "why": "As an agent it reports its net fee.",
   "video": "10.6"
  },
  {
   "type": "match",
   "q": "Match each arrangement to its treatment.",
   "pairs": [
    [
     "Must buy goods back at a higher price",
     "Financing: no revenue"
    ],
    [
     "Goods on consignment, unsold",
     "Seller's inventory"
    ],
    [
     "Bill-and-hold, customer has control",
     "Revenue now"
    ],
    [
     "Advance payment for future delivery",
     "Contract liability"
    ]
   ],
   "why": "Each turns on who controls the goods.",
   "video": "10.6"
  }
 ],
 "11": [
  {
   "type": "sort",
   "q": "Current or non-current in Malvern's SOFP?",
   "cats": [
    "Current",
    "Non-current"
   ],
   "items": [
    [
     "Trade receivables",
     0
    ],
    [
     "Deferred tax liability",
     1
    ],
    [
     "Lease liability due after 12 months",
     1
    ],
    [
     "Current tax payable",
     0
    ],
    [
     "Investment property",
     1
    ],
    [
     "Bank overdraft",
     0
    ]
   ],
   "why": "Current items are realised or due within 12 months; deferred tax is always non-current.",
   "video": "11.1"
  },
  {
   "type": "mcq",
   "q": "Which of these is presented in other comprehensive income?",
   "opts": [
    "Dividends paid",
    "A gain on revaluation of property",
    "A fair value gain on investment property",
    "Depreciation"
   ],
   "a": 1,
   "why": "IAS 16 revaluation gains go to OCI; IAS 40 gains go to profit.",
   "video": "11.2"
  },
  {
   "type": "num",
   "q": "Retained earnings: opening $5,200,000; profit $1,100,000; dividends $300,000; transfer from revaluation surplus $40,000. What is the closing balance?",
   "a": 6040000,
   "unit": "$",
   "why": "5,200 + 1,100 − 300 + 40 = 6,040 ($000).",
   "video": "11.3"
  },
  {
   "type": "match",
   "q": "Match each item to where it appears.",
   "pairs": [
    [
     "Dividend paid",
     "SOCIE"
    ],
    [
     "Revaluation gain",
     "OCI"
    ],
    [
     "Lease interest",
     "Finance costs"
    ],
    [
     "Inventory write-down",
     "Cost of sales"
    ]
   ],
   "why": "Each item follows its standard's presentation.",
   "video": "11.4"
  },
  {
   "type": "num",
   "q": "Profit before tax $400,000; depreciation $60,000; finance costs $25,000; inventory rose $20,000; payables rose $15,000. What is cash generated from operations?",
   "a": 480000,
   "unit": "$",
   "why": "400 + 60 + 25 − 20 + 15.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "Opening tax liabilities (current and deferred) $300,000; tax charge $250,000; closing liabilities $320,000. How much tax was paid?",
   "a": 230000,
   "unit": "$",
   "why": "300 + 250 − 320.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "PPE: opening $2,000,000; closing $2,400,000; depreciation $300,000; disposals at carrying amount $50,000; no revaluation. What were purchases?",
   "a": 750000,
   "unit": "$",
   "why": "2,400 − 2,000 + 300 + 50.",
   "video": "11.6"
  },
  {
   "type": "sort",
   "q": "Which section of the cash flow statement?",
   "cats": [
    "Operating",
    "Investing",
    "Financing"
   ],
   "items": [
    [
     "Tax paid",
     0
    ],
    [
     "Purchase of machinery",
     1
    ],
    [
     "Proceeds of a share issue",
     2
    ],
    [
     "Repayment of lease principal",
     2
    ],
    [
     "Proceeds from selling a building",
     1
    ]
   ],
   "why": "IAS 7 classification; interest and dividends can vary by policy.",
   "video": "11.6"
  }
 ],
 "12": [
  {
   "type": "sort",
   "q": "Subsidiary or not?",
   "cats": [
    "Subsidiary",
    "Not a subsidiary"
   ],
   "items": [
    [
     "60% of voting shares",
     0
    ],
    [
     "30% with no other rights",
     1
    ],
    [
     "40% plus power to appoint most directors",
     0
    ],
    [
     "15% held as an investment",
     1
    ],
    [
     "45% plus an agreement giving control",
     0
    ]
   ],
   "why": "Control can come from votes, board appointments or agreements.",
   "video": "12.1"
  },
  {
   "type": "mcq",
   "q": "A parent owns 70% of a subsidiary. In the consolidated SOFP, the subsidiary's receivables are included at…",
   "opts": [
    "70%",
    "100%",
    "30%",
    "Nil"
   ],
   "a": 1,
   "why": "Assets are consolidated in full; the NCI's share is shown in equity.",
   "video": "12.2"
  },
  {
   "type": "num",
   "q": "Consideration $4.5m; NCI at fair value $1.0m; fair value of net assets $4.8m. What is goodwill?",
   "a": 700000,
   "unit": "$",
   "why": "4.5 + 1.0 − 4.8 = 0.7m.",
   "video": "12.3"
  },
  {
   "type": "num",
   "q": "Deferred consideration of $2,200,000 is payable in one year. The discount rate is 10%. At what amount is it included in consideration?",
   "a": 2000000,
   "unit": "$",
   "why": "2,200,000 ÷ 1.10.",
   "video": "12.3"
  },
  {
   "type": "num",
   "q": "A subsidiary's plant had a fair value $300,000 above carrying amount with 6 years left. What extra depreciation is charged each year?",
   "a": 50000,
   "unit": "$",
   "why": "300,000 ÷ 6.",
   "video": "12.4"
  },
  {
   "type": "num",
   "q": "Parent owns 60%. NCI at acquisition $800,000. Subsidiary's post-acquisition profit (after adjustments) $500,000. What is NCI at the year end?",
   "a": 1000000,
   "unit": "$",
   "why": "800,000 + 40% × 500,000.",
   "video": "12.5"
  },
  {
   "type": "num",
   "q": "Goodwill (NCI at fair value) is impaired by $250,000. The parent owns 80%. By how much is group retained earnings reduced?",
   "a": 200000,
   "unit": "$",
   "why": "80% × 250,000; the NCI bears 50,000.",
   "video": "12.6"
  },
  {
   "type": "mcq",
   "q": "A bargain purchase gain is…",
   "opts": [
    "Deducted from goodwill on other acquisitions",
    "Recognised in profit after reassessing the figures",
    "Credited to OCI",
    "Deferred over 5 years"
   ],
   "a": 1,
   "why": "IFRS 3 requires a reassessment, then the gain goes to profit.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "num",
   "q": "Parent revenue $10m; subsidiary revenue $4m; intra-group sales $0.6m. What is consolidated revenue?",
   "a": 13400000,
   "unit": "$",
   "why": "10 + 4 − 0.6.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "Goods were sold intra-group for $90,000 at a mark-up of 50% on cost; all are still held. What is the URP?",
   "a": 30000,
   "unit": "$",
   "why": "90,000 × 50/150.",
   "video": "13.2"
  },
  {
   "type": "mcq",
   "q": "When a subsidiary sells goods to its parent at a profit and they're still held, the URP adjustment…",
   "opts": [
    "Affects the parent only",
    "Is shared with the NCI",
    "Is ignored",
    "Increases inventory"
   ],
   "a": 1,
   "why": "The subsidiary made the profit, so the NCI shares the adjustment.",
   "video": "13.2"
  },
  {
   "type": "num",
   "q": "A parent sold a machine to its subsidiary for $100,000 (carrying amount $70,000) at the start of the year; remaining life 3 years. What is the net adjustment to PPE at the year end?",
   "a": 20000,
   "unit": "$",
   "why": "30,000 profit − 10,000 excess depreciation.",
   "video": "13.3"
  },
  {
   "type": "sort",
   "q": "Subsidiary, associate or investment?",
   "cats": [
    "Subsidiary",
    "Associate",
    "Investment"
   ],
   "items": [
    [
     "70% of votes",
     0
    ],
    [
     "30% with a board seat",
     1
    ],
    [
     "8% passive holding",
     2
    ],
    [
     "25%, major supplier, shares managers",
     1
    ],
    [
     "40% plus control of the board",
     0
    ]
   ],
   "why": "Control → subsidiary; significant influence → associate.",
   "video": "13.4"
  },
  {
   "type": "num",
   "q": "Cost of 30% of an associate $500,000; the associate's post-acquisition profits are $400,000; impairment $20,000. What is the investment in associate?",
   "a": 600000,
   "unit": "$",
   "why": "500 + 120 − 20.",
   "video": "13.4"
  },
  {
   "type": "num",
   "q": "A 25% associate made profit after tax of $640,000. It sold goods to the investor, leaving $40,000 of unrealised profit in the investor's inventory. What is the share of profit of associate?",
   "a": 150000,
   "unit": "$",
   "why": "160,000 − 25% × 40,000.",
   "video": "13.5"
  },
  {
   "type": "num",
   "q": "A wholly owned subsidiary is sold for $4.5m. Its net assets at disposal are $3.6m and goodwill is $0.4m. What is the group gain?",
   "a": 500000,
   "unit": "$",
   "why": "4.5 − (3.6 + 0.4).",
   "video": "13.6"
  }
 ],
 "14": [
  {
   "type": "num",
   "q": "Revenue $8m; gross profit $3m. What is the gross margin (%)?",
   "a": 37.5,
   "unit": "%",
   "why": "3 ÷ 8.",
   "video": "14.1"
  },
  {
   "type": "num",
   "q": "PBIT $1.2m; equity $6m; non-current liabilities $2m. What is ROCE (%)?",
   "a": 15,
   "unit": "%",
   "why": "1.2 ÷ 8.",
   "video": "14.1"
  },
  {
   "type": "num",
   "q": "Current assets $900,000, of which inventory $300,000; current liabilities $500,000. What is the quick ratio?",
   "a": 1.2,
   "unit": "",
   "why": "(900 − 300) ÷ 500.",
   "video": "14.2"
  },
  {
   "type": "num",
   "q": "Inventory $450,000; cost of sales $3,285,000. Inventory days (to the nearest day)?",
   "a": 50,
   "unit": "",
   "why": "450 ÷ 3,285 × 365.",
   "video": "14.2"
  },
  {
   "type": "num",
   "q": "PBIT $2.4m; finance costs $300,000. What is interest cover (times)?",
   "a": 8,
   "unit": "",
   "why": "2.4 ÷ 0.3.",
   "video": "14.3"
  },
  {
   "type": "match",
   "q": "Match each user to the ratio they'd focus on most.",
   "pairs": [
    [
     "Bank lender",
     "Interest cover"
    ],
    [
     "Shareholder",
     "Earnings per share"
    ],
    [
     "Supplier",
     "Current ratio"
    ],
    [
     "Charity donor",
     "Share of spending on services"
    ]
   ],
   "why": "Each user's interest shapes the analysis.",
   "video": "14.4"
  },
  {
   "type": "mcq",
   "q": "A large acquisition just before the year end will tend to…",
   "opts": [
    "Increase ROCE",
    "Reduce ROCE, as capital rises without a full year's profit",
    "Have no effect",
    "Reduce gearing"
   ],
   "a": 1,
   "why": "Year-end capital includes the acquisition, but profit includes little of it.",
   "video": "14.5"
  },
  {
   "type": "sort",
   "q": "A limitation of financial statements or of ratio analysis?",
   "cats": [
    "Financial statements",
    "Ratio analysis"
   ],
   "items": [
    [
     "Figures are historical",
     0
    ],
    [
     "Ratios defined differently by analysts",
     1
    ],
    [
     "Seasonal year-end position",
     0
    ],
    [
     "Comparing firms with different policies",
     1
    ],
    [
     "Creative accounting",
     0
    ]
   ],
   "why": "Some limits lie in the statements, some in how ratios are used.",
   "video": "14.5"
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
