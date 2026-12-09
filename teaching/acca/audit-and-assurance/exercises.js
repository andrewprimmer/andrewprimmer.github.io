/* End-of-lecture exercises for ACCA AA Audit and Assurance.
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
   "type": "match",
   "q": "Match each element of the Brindley audit to its role.",
   "pairs": [
    [
     "Hollins Webb & Co",
     "Practitioner"
    ],
    [
     "Brindley's directors",
     "Responsible party"
    ],
    [
     "Ellen Brindley and Ironbridge",
     "Intended users"
    ],
    [
     "IFRS Accounting Standards",
     "Criteria"
    ]
   ],
   "why": "Three parties plus the criteria used to judge the subject matter.",
   "video": "1.2"
  },
  {
   "type": "mcq",
   "q": "The agency problem arises because…",
   "opts": [
    "Auditors are paid by the company",
    "Owners and managers may have different interests",
    "Accounting standards are complex",
    "Banks lend to companies"
   ],
   "a": 1,
   "why": "Managers (agents) may act in their own interests rather than the owners' (principals).",
   "video": "1.1"
  },
  {
   "type": "sort",
   "q": "Reasonable or limited assurance?",
   "cats": [
    "Reasonable",
    "Limited"
   ],
   "items": [
    [
     "Statutory audit",
     0
    ],
    [
     "Review of interim accounts",
     1
    ],
    [
     "Positive opinion",
     0
    ],
    [
     "Negative conclusion",
     1
    ],
    [
     "Mainly enquiry and analytical procedures",
     1
    ]
   ],
   "why": "Audit: reasonable, positive. Review: limited, negative.",
   "video": "1.3"
  },
  {
   "type": "mcq",
   "q": "Which body issues International Standards on Auditing?",
   "opts": [
    "IASB",
    "IAASB",
    "FRC",
    "IFAC Ethics Board"
   ],
   "a": 1,
   "why": "The International Auditing and Assurance Standards Board.",
   "video": "1.4"
  },
  {
   "type": "order",
   "q": "Put the five elements of an assurance engagement in a sensible order.",
   "items": [
    "Three-party relationship",
    "Subject matter",
    "Suitable criteria",
    "Sufficient appropriate evidence",
    "Written assurance report"
   ],
   "why": "Who, what, against what, evidence, then report.",
   "video": "1.2"
  },
  {
   "type": "sort",
   "q": "Statutory right or duty of the auditor?",
   "cats": [
    "Right",
    "Duty"
   ],
   "items": [
    [
     "Access to books and records",
     0
    ],
    [
     "Report to members on the accounts",
     1
    ],
    [
     "Attend and speak at general meetings",
     0
    ],
    [
     "Require explanations from officers",
     0
    ],
    [
     "Report if proper records were not kept",
     1
    ]
   ],
   "why": "Rights help the auditor do the job; the duty is to report.",
   "video": "1.5"
  },
  {
   "type": "mcq",
   "q": "Who normally appoints the auditor after the first year?",
   "opts": [
    "The directors",
    "The audit committee",
    "The shareholders",
    "ACCA"
   ],
   "a": 2,
   "why": "Shareholders, by ordinary resolution; directors only appoint the first auditor or fill a casual vacancy.",
   "video": "1.5"
  },
  {
   "type": "mcq",
   "q": "Which statement shows the expectation gap?",
   "opts": [
    "The audit gives reasonable assurance",
    "The auditor should have found every fraud",
    "The directors prepare the accounts",
    "Auditors use sampling"
   ],
   "a": 1,
   "why": "Users often expect auditors to detect all fraud; they give reasonable assurance only.",
   "video": "1.6"
  }
 ],
 "2": [
  {
   "type": "match",
   "q": "Match each standard to what it covers.",
   "pairs": [
    [
     "ISQM 1",
     "Quality management for the firm"
    ],
    [
     "ISA 220",
     "Quality management for an audit"
    ],
    [
     "ISA 200",
     "Overall objectives of the auditor"
    ],
    [
     "ISQM 2",
     "Engagement quality reviews"
    ]
   ],
   "why": "ISQM 1 and 2 are firm-level; ISAs are engagement-level.",
   "video": "2.1"
  },
  {
   "type": "order",
   "q": "Put the review chain on the Brindley audit in order.",
   "items": [
    "Ben Carter prepares working papers",
    "Sam Lowe reviews",
    "Grace Okafor reviews",
    "David Hollins reviews key areas",
    "Auditor's report is dated"
   ],
   "why": "Each level reviews the work below before the report is dated.",
   "video": "2.2"
  },
  {
   "type": "mcq",
   "q": "Which is a quality deficiency?",
   "opts": [
    "The manager reviews the senior's work",
    "A junior attends a complex count alone",
    "The firm consults on a difficult issue",
    "The team is briefed on the client's risks"
   ],
   "a": 1,
   "why": "Inexperienced staff unsupervised on a high-risk area threatens quality.",
   "video": "2.3"
  },
  {
   "type": "mcq",
   "q": "Corporate governance is best described as…",
   "opts": [
    "The audit of a company",
    "The system by which companies are directed and controlled",
    "The law on company formation",
    "Accounting standards for listed companies"
   ],
   "a": 1,
   "why": "The Cadbury Report definition.",
   "video": "2.4"
  },
  {
   "type": "sort",
   "q": "Responsibility of the directors or the auditor?",
   "cats": [
    "Directors",
    "Auditor"
   ],
   "items": [
    [
     "Prepare the financial statements",
     0
    ],
    [
     "Design internal controls",
     0
    ],
    [
     "Express an opinion",
     1
    ],
    [
     "Prevent and detect fraud",
     0
    ],
    [
     "Report significant control deficiencies",
     1
    ]
   ],
   "why": "Directors own the accounts and controls; auditors give an opinion and report what they find.",
   "video": "2.5"
  },
  {
   "type": "match",
   "q": "Match each Brindley governance weakness to its fix.",
   "pairs": [
    [
     "MD sets executive pay",
     "Remuneration committee"
    ],
    [
     "One independent NED",
     "Appoint more independent NEDs"
    ],
    [
     "No oversight of auditor",
     "Audit committee"
    ],
    [
     "Board meets when chair calls it",
     "Schedule regular meetings"
    ]
   ],
   "why": "Each fix follows governance code principles.",
   "video": "2.5"
  },
  {
   "type": "mcq",
   "q": "Which is a LIMITATION of an audit committee?",
   "opts": [
    "Gives the auditor a route to the board",
    "Improves financial reporting",
    "Members may lack time and expertise",
    "Monitors auditor independence"
   ],
   "a": 2,
   "why": "The others are benefits.",
   "video": "2.6"
  },
  {
   "type": "mcq",
   "q": "Who should normally recommend the appointment of the external auditor in a listed company?",
   "opts": [
    "The finance director",
    "The audit committee",
    "The auditor itself",
    "The remuneration committee"
   ],
   "a": 1,
   "why": "The audit committee recommends appointment and fees to the board and shareholders.",
   "video": "2.6"
  }
 ],
 "3": [
  {
   "type": "match",
   "q": "Match each situation to the threat it creates.",
   "pairs": [
    [
     "Team member holds client shares",
     "Self-interest"
    ],
    [
     "Firm prepares the accounts it audits",
     "Self-review"
    ],
    [
     "Firm represents client in a tax tribunal",
     "Advocacy"
    ],
    [
     "Same partner for 12 years",
     "Familiarity"
    ],
    [
     "Client threatens to replace auditor",
     "Intimidation"
    ]
   ],
   "why": "The five threats in ACCA's Code.",
   "video": "3.2"
  },
  {
   "type": "mcq",
   "q": "Which principle requires an accountant to keep skills up to date?",
   "opts": [
    "Integrity",
    "Objectivity",
    "Professional competence and due care",
    "Professional behaviour"
   ],
   "a": 2,
   "why": "Competence includes continuing professional development.",
   "video": "3.1"
  },
  {
   "type": "order",
   "q": "Put the steps of the conceptual framework in order.",
   "items": [
    "Identify threats",
    "Evaluate their significance",
    "Apply safeguards or eliminate",
    "Decline or end the engagement if still unacceptable"
   ],
   "why": "Identify, evaluate, address.",
   "video": "3.2"
  },
  {
   "type": "sort",
   "q": "Acceptable or not for a non-listed audit client (assuming normal safeguards)?",
   "cats": [
    "Acceptable",
    "Not acceptable"
   ],
   "items": [
    [
     "Trivial branded pen",
     0
    ],
    [
     "30% discount on e-bikes for the team",
     1
    ],
    [
     "Preparing the tax return, client approves",
     0
    ],
    [
     "Audit fee contingent on profit",
     1
    ],
    [
     "Loan from the client to the audit partner",
     1
    ]
   ],
   "why": "Only trivial gifts; no contingent audit fees; no loans from clients.",
   "video": "3.3"
  },
  {
   "type": "mcq",
   "q": "For a listed client, how long may a key audit partner serve before rotating?",
   "opts": [
    "3 years",
    "5 years",
    "7 years",
    "10 years"
   ],
   "a": 2,
   "why": "Seven years on, then a cooling-off period.",
   "video": "3.5"
  },
  {
   "type": "mcq",
   "q": "Which non-audit service is most clearly a management responsibility?",
   "opts": [
    "Preparing a tax return for approval",
    "Deciding which internal controls to implement",
    "Giving training on IFRS",
    "Reporting on a grant claim"
   ],
   "a": 1,
   "why": "Deciding on controls is management's job; the auditor must not take it on.",
   "video": "3.4"
  },
  {
   "type": "mcq",
   "q": "Hollins Webb audits two competitors. The best response is…",
   "opts": [
    "Resign from both",
    "Say nothing",
    "Inform both, get consent, use separate teams",
    "Share information to be efficient"
   ],
   "a": 2,
   "why": "Conflicts can be managed with disclosure, consent and barriers.",
   "video": "3.6"
  },
  {
   "type": "sort",
   "q": "Can the auditor disclose without client consent?",
   "cats": [
    "Yes",
    "No"
   ],
   "items": [
    [
     "Suspected money laundering report",
     0
    ],
    [
     "A journalist asks about results",
     1
    ],
    [
     "Regulator's quality inspection",
     0
    ],
    [
     "A competitor asks for margins",
     1
    ]
   ],
   "why": "Disclosure is required by law or a professional duty; otherwise confidential.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "order",
   "q": "Put the professional clearance steps in order.",
   "items": [
    "Ask the client's permission to contact the previous auditor",
    "Write to the previous auditor",
    "Previous auditor obtains client's permission to reply",
    "Previous auditor replies",
    "New auditor considers the reply and decides"
   ],
   "why": "Permission, enquiry, reply, decision.",
   "video": "4.1"
  },
  {
   "type": "mcq",
   "q": "Which is NOT a precondition for an audit under ISA 210?",
   "opts": [
    "Acceptable financial reporting framework",
    "Management accepts responsibility for the accounts",
    "Management agrees to give access to information",
    "The client has an internal audit function"
   ],
   "a": 3,
   "why": "Internal audit isn't required.",
   "video": "4.2"
  },
  {
   "type": "sort",
   "q": "Required in the engagement letter by ISA 210, or common extra?",
   "cats": [
    "Required",
    "Common extra"
   ],
   "items": [
    [
     "Objective and scope of the audit",
     0
    ],
    [
     "Management's responsibilities",
     0
    ],
    [
     "Fee basis",
     1
    ],
    [
     "Financial reporting framework",
     0
    ],
    [
     "Timetable",
     1
    ],
    [
     "Expected form of the auditor's report",
     0
    ]
   ],
   "why": "ISA 210's five items, plus practical terms.",
   "video": "4.3"
  },
  {
   "type": "mcq",
   "q": "Professional scepticism means…",
   "opts": [
    "Assuming management is dishonest",
    "A questioning mind and critical assessment of evidence",
    "Rejecting all management explanations",
    "Testing every transaction"
   ],
   "a": 1,
   "why": "Neither assume honesty nor dishonesty; corroborate.",
   "video": "4.4"
  },
  {
   "type": "match",
   "q": "Match each component of audit risk to its meaning.",
   "pairs": [
    [
     "Inherent risk",
     "Susceptibility to misstatement before controls"
    ],
    [
     "Control risk",
     "Controls fail to prevent or detect"
    ],
    [
     "Detection risk",
     "Auditor's procedures fail to detect"
    ],
    [
     "Audit risk",
     "Wrong opinion on misstated accounts"
    ]
   ],
   "why": "AR = IR × CR × DR.",
   "video": "4.5"
  },
  {
   "type": "mcq",
   "q": "Inherent and control risk are high. The auditor should…",
   "opts": [
    "Accept higher detection risk",
    "Reduce sample sizes",
    "Reduce detection risk with more and better testing",
    "Rely more on controls"
   ],
   "a": 2,
   "why": "Low detection risk keeps audit risk acceptable.",
   "video": "4.5"
  },
  {
   "type": "sort",
   "q": "Audit risk or business risk only?",
   "cats": [
    "Audit risk",
    "Business risk only"
   ],
   "items": [
    [
     "Development costs may not meet IAS 38 criteria",
     0
    ],
    [
     "A rival is cutting prices",
     1
    ],
    [
     "Warranty provision may be understated",
     0
    ],
    [
     "Battery supply could be disrupted",
     1
    ],
    [
     "ERP migration may have lost receivables data",
     0
    ]
   ],
   "why": "An audit risk names a balance and how it could be misstated.",
   "video": "4.6"
  },
  {
   "type": "mcq",
   "q": "Joanna Pike's bonus is 1% of profit and the loan has an interest cover covenant. The main audit risk is…",
   "opts": [
    "Profit may be understated",
    "Profit may be overstated through manipulation",
    "Revenue may be understated",
    "No risk"
   ],
   "a": 1,
   "why": "Incentives to overstate profit increase the risk of management bias.",
   "video": "4.6"
  }
 ],
 "5": [
  {
   "type": "num",
   "q": "Brindley's profit before tax is $3,200,000. What is 5% of PBT?",
   "a": 160000,
   "unit": "$",
   "why": "3,200,000 × 5% = 160,000.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Total assets are $36,400,000. What is 1% of total assets?",
   "a": 364000,
   "unit": "$",
   "why": "36,400,000 × 1% = 364,000.",
   "video": "5.2"
  },
  {
   "type": "num",
   "q": "Overall materiality is $160,000. Performance materiality is set at 75%. What is it?",
   "a": 120000,
   "unit": "$",
   "why": "160,000 × 75% = 120,000.",
   "video": "5.3"
  },
  {
   "type": "mcq",
   "q": "Which is material by nature regardless of amount?",
   "opts": [
    "Small depreciation rounding",
    "Directors' remuneration disclosure",
    "A trivial cut-off error",
    "Stationery expense"
   ],
   "a": 1,
   "why": "Users and law take a particular interest in directors' remuneration.",
   "video": "5.1"
  },
  {
   "type": "sort",
   "q": "Is it part of understanding the entity under ISA 315?",
   "cats": [
    "Yes",
    "No"
   ],
   "items": [
    [
     "Ownership and governance",
     0
    ],
    [
     "Industry and regulatory factors",
     0
    ],
    [
     "The auditor's fee budget",
     1
    ],
    [
     "Performance measures used by management",
     0
    ],
    [
     "The audit partner's other clients",
     1
    ]
   ],
   "why": "ISA 315 covers the entity, its environment, framework and controls.",
   "video": "5.4"
  },
  {
   "type": "num",
   "q": "Receivables $7,900,000; revenue $48,600,000. Receivables days (to the nearest day)?",
   "a": 59,
   "tol": 1,
   "unit": "days",
   "why": "7.9 ÷ 48.6 × 365 = 59.3.",
   "video": "5.6"
  },
  {
   "type": "num",
   "q": "Inventory $9,800,000; cost of sales $33,500,000. Inventory days (to the nearest day)?",
   "a": 107,
   "tol": 1,
   "unit": "days",
   "why": "9.8 ÷ 33.5 × 365 = 106.8.",
   "video": "5.6"
  },
  {
   "type": "match",
   "q": "Match each ratio change to the audit risk it suggests.",
   "pairs": [
    [
     "Receivables days up",
     "Allowance for doubtful debts understated"
    ],
    [
     "Inventory days up",
     "Inventory above NRV"
    ],
    [
     "Gross margin down unexpectedly",
     "Cost of sales or cut-off misstated"
    ],
    [
     "Interest cover near covenant",
     "Incentive to overstate profit"
    ]
   ],
   "why": "Interpret each ratio in terms of a possible misstatement.",
   "video": "5.5"
  }
 ],
 "6": [
  {
   "type": "sort",
   "q": "Error, fraudulent financial reporting, or misappropriation?",
   "cats": [
    "Error",
    "Fraudulent reporting",
    "Misappropriation"
   ],
   "items": [
    [
     "Invoice posted to wrong month by mistake",
     0
    ],
    [
     "Provision deliberately understated",
     1
    ],
    [
     "Employee steals batteries",
     2
    ],
    [
     "Fictitious sales recorded at year end",
     1
    ],
    [
     "Payroll clerk pays a ghost employee",
     2
    ]
   ],
   "why": "Intent separates fraud from error; theft is misappropriation.",
   "video": "6.1"
  },
  {
   "type": "order",
   "q": "Put the elements of the fraud triangle in the order the course lists them.",
   "items": [
    "Pressure or incentive",
    "Opportunity",
    "Rationalisation"
   ],
   "why": "All three make fraud more likely.",
   "video": "6.1"
  },
  {
   "type": "mcq",
   "q": "Which procedure responds to the risk of management override?",
   "opts": [
    "Circularising receivables",
    "Testing year-end journal entries",
    "Attending the inventory count",
    "Confirming the bank balance"
   ],
   "a": 1,
   "why": "ISA 240 requires journal testing, review of estimates for bias and unusual transactions.",
   "video": "6.2"
  },
  {
   "type": "match",
   "q": "Match each law to its ISA 250 category.",
   "pairs": [
    [
     "Corporate tax",
     "Direct effect: obtain evidence"
    ],
    [
     "Pensions law",
     "Direct effect: obtain evidence"
    ],
    [
     "Battery safety rules",
     "Other: enquire and inspect"
    ],
    [
     "Data protection",
     "Other: enquire and inspect"
    ]
   ],
   "why": "Direct-effect laws determine amounts; others affect operations.",
   "video": "6.3"
  },
  {
   "type": "mcq",
   "q": "Sam suspects a Brindley customer is laundering money. He should…",
   "opts": [
    "Tell the customer",
    "Tell Brindley's directors",
    "Report to the firm's MLRO without tipping off",
    "Ignore it"
   ],
   "a": 2,
   "why": "Report internally to the MLRO; tipping off is an offence.",
   "video": "6.3"
  },
  {
   "type": "sort",
   "q": "Audit strategy or audit plan?",
   "cats": [
    "Strategy",
    "Plan"
   ],
   "items": [
    [
     "Reporting deadline of 30 June",
     0
    ],
    [
     "Sample of 40 sales invoices for cut-off",
     1
    ],
    [
     "Use of an IT audit specialist",
     0
    ],
    [
     "Steps to test NRV of batteries",
     1
    ],
    [
     "Overall materiality",
     0
    ]
   ],
   "why": "Strategy is high-level; the plan lists detailed procedures.",
   "video": "6.4"
  },
  {
   "type": "mcq",
   "q": "Which is typical interim audit work?",
   "opts": [
    "Subsequent events review",
    "Tests of controls over purchases",
    "Obtaining written representations",
    "Signing the auditor's report"
   ],
   "a": 1,
   "why": "Interim audits focus on systems and controls.",
   "video": "6.5"
  },
  {
   "type": "mcq",
   "q": "The final audit file should be assembled within…",
   "opts": [
    "7 days",
    "60 days of the auditor's report",
    "1 year",
    "5 years"
   ],
   "a": 1,
   "why": "ISQM 1 and ISA 230: usually within 60 days; retain at least 5 years.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "match",
   "q": "Match each Brindley feature to its component of internal control.",
   "pairs": [
    [
     "Code of ethics and tone at the top",
     "Control environment"
    ],
    [
     "Ironbridge's risk register",
     "Risk assessment process"
    ],
    [
     "Board review of control reports",
     "Monitoring"
    ],
    [
     "ERP sales module",
     "Information system"
    ],
    [
     "Approval of payments over $20k",
     "Control activities"
    ]
   ],
   "why": "The five components in ISA 315.",
   "video": "7.2"
  },
  {
   "type": "sort",
   "q": "Preventive or detective control?",
   "cats": [
    "Preventive",
    "Detective"
   ],
   "items": [
    [
     "Credit limit check before order accepted",
     0
    ],
    [
     "Monthly bank reconciliation",
     1
    ],
    [
     "Locked battery store",
     0
    ],
    [
     "Review of exception reports",
     1
    ],
    [
     "Password access to the ERP",
     0
    ]
   ],
   "why": "Preventive stops errors; detective finds them later.",
   "video": "7.3"
  },
  {
   "type": "mcq",
   "q": "Which is the clearest segregation of duties weakness?",
   "opts": [
    "Two people count cash together",
    "The same clerk approves suppliers and makes payments",
    "The FD approves large payments",
    "Inventory is counted twice a year"
   ],
   "a": 1,
   "why": "Authorising and paying together lets one person commit and conceal fraud.",
   "video": "7.3"
  },
  {
   "type": "match",
   "q": "Match each recording method to a disadvantage.",
   "pairs": [
    [
     "Narrative notes",
     "Long and hard to spot gaps"
    ],
    [
     "Flowcharts",
     "Time-consuming to draw and update"
    ],
    [
     "ICQ",
     "Can be answered mechanically"
    ],
    [
     "ICEQ",
     "Hard to draft"
    ]
   ],
   "why": "Each method has trade-offs.",
   "video": "7.4"
  },
  {
   "type": "mcq",
   "q": "A walkthrough test is mainly used to…",
   "opts": [
    "Test controls over the whole year",
    "Confirm the auditor's understanding of the system",
    "Verify year-end balances",
    "Detect fraud"
   ],
   "a": 1,
   "why": "It follows a transaction through to confirm documentation and implementation.",
   "video": "7.4"
  },
  {
   "type": "mcq",
   "q": "A significant deficiency is one that…",
   "opts": [
    "Is any missing control",
    "Merits the attention of those charged with governance",
    "Always causes material misstatement",
    "Relates only to IT"
   ],
   "a": 1,
   "why": "Judgement: important enough for TCWG.",
   "video": "7.5"
  },
  {
   "type": "sort",
   "q": "General IT control or information processing control?",
   "cats": [
    "General IT",
    "Information processing"
   ],
   "items": [
    [
     "User access rights by role",
     0
    ],
    [
     "Three-way matching in the ERP",
     1
    ],
    [
     "Backups and disaster recovery",
     0
    ],
    [
     "Range check on hours worked",
     1
    ],
    [
     "Testing program changes before release",
     0
    ]
   ],
   "why": "General controls cover the IT environment; processing controls cover transactions.",
   "video": "7.6"
  },
  {
   "type": "mcq",
   "q": "Which is an inherent limitation of internal control?",
   "opts": [
    "Segregation of duties",
    "Management override",
    "Authorisation limits",
    "Reconciliations"
   ],
   "a": 1,
   "why": "Management can override controls; the others are controls.",
   "video": "7.5"
  }
 ],
 "8": [
  {
   "type": "sort",
   "q": "Test of control or substantive procedure?",
   "cats": [
    "Test of control",
    "Substantive"
   ],
   "items": [
    [
     "Inspect orders for evidence of approval",
     0
    ],
    [
     "Confirm receivable balances with customers",
     1
    ],
    [
     "Reperform a bank reconciliation review",
     0
    ],
    [
     "Recalculate depreciation",
     1
    ],
    [
     "Observe the cash banking procedure",
     0
    ]
   ],
   "why": "Tests of controls test controls; substantive procedures test amounts.",
   "video": "8.1"
  },
  {
   "type": "match",
   "q": "Match each purchases control to its test.",
   "pairs": [
    [
     "Orders over $10k approved",
     "Inspect orders for approval"
    ],
    [
     "Three-way match in ERP",
     "Test data with a mismatched invoice"
    ],
    [
     "New suppliers approved",
     "Inspect supplier set-up forms"
    ],
    [
     "Supplier statement reconciliations",
     "Inspect and reperform"
    ]
   ],
   "why": "Each test gives evidence that the control operated.",
   "video": "8.2"
  },
  {
   "type": "mcq",
   "q": "Which deficiency creates the greatest risk of a ghost employee?",
   "opts": [
    "Overtime approved by supervisors",
    "Payroll staff can add new employees without HR approval",
    "Tax tables updated annually",
    "Payslips emailed to staff"
   ],
   "a": 1,
   "why": "Payroll staff who can add employees could create fictitious ones.",
   "video": "8.3"
  },
  {
   "type": "mcq",
   "q": "The best control over battery theft at Brierley Hill is…",
   "opts": [
    "Monthly profit review",
    "Independent rolling counts compared with ERP records",
    "Annual audit",
    "Sales targets"
   ],
   "a": 1,
   "why": "Independent counts detect differences between physical and recorded inventory.",
   "video": "8.4"
  },
  {
   "type": "mcq",
   "q": "Brindley's warehouse fit-out was approved only by the MD. The best recommendation is…",
   "opts": [
    "Capex over a threshold approved by the board",
    "Depreciate faster",
    "Count the racking",
    "No change needed"
   ],
   "a": 0,
   "why": "Significant capital spending should be authorised at board level.",
   "video": "8.5"
  },
  {
   "type": "order",
   "q": "Put the three parts of each point in a deficiency report in order.",
   "items": [
    "Deficiency",
    "Implication",
    "Recommendation"
   ],
   "why": "Describe the weakness, why it matters, and what to do.",
   "video": "8.6"
  },
  {
   "type": "mcq",
   "q": "Under ISA 265, significant deficiencies are communicated…",
   "opts": [
    "Orally to the FD",
    "In writing to those charged with governance",
    "In the auditor's report",
    "To the regulator"
   ],
   "a": 1,
   "why": "In writing, on a timely basis.",
   "video": "8.6"
  },
  {
   "type": "match",
   "q": "Match each cycle to a key control objective.",
   "pairs": [
    [
     "Sales",
     "Sell only to creditworthy customers"
    ],
    [
     "Purchases",
     "Record all liabilities"
    ],
    [
     "Payroll",
     "Pay only genuine employees"
    ],
    [
     "Non-current assets",
     "Capital spending authorised"
    ]
   ],
   "why": "Each cycle has its own control objectives.",
   "video": "8.1"
  }
 ],
 "9": [
  {
   "type": "sort",
   "q": "Factor in favour of internal audit at Brindley?",
   "cats": [
    "In favour",
    "Not relevant"
   ],
   "items": [
    [
     "New ERP with control problems",
     0
    ],
    [
     "Theft allegation at a warehouse",
     0
    ],
    [
     "The company sells bikes in three colours",
     1
    ],
    [
     "Planned AIM listing",
     0
    ],
    [
     "The auditor's office is in Birmingham",
     1
    ]
   ],
   "why": "Complexity, control problems, fraud risk and governance drive the need.",
   "video": "9.1"
  },
  {
   "type": "mcq",
   "q": "Which arrangement best protects internal audit's independence?",
   "opts": [
    "Reports to the finance director",
    "Reports to the audit committee",
    "Plan set by the managing director",
    "Staff rotate from finance"
   ],
   "a": 1,
   "why": "Functional reporting to the audit committee.",
   "video": "9.2"
  },
  {
   "type": "sort",
   "q": "Internal or external audit?",
   "cats": [
    "Internal",
    "External"
   ],
   "items": [
    [
     "Opinion on the financial statements",
     1
    ],
    [
     "Scope set by management",
     0
    ],
    [
     "Appointed by shareholders",
     1
    ],
    [
     "Reviews value for money",
     0
    ],
    [
     "Required by law for most companies",
     1
    ]
   ],
   "why": "Different objectives, reporting and appointment.",
   "video": "9.3"
  },
  {
   "type": "mcq",
   "q": "Which is a DISADVANTAGE of outsourcing internal audit?",
   "opts": [
    "Access to specialist skills",
    "Flexible cost",
    "Less knowledge of the business",
    "Greater independence"
   ],
   "a": 2,
   "why": "An outside provider may not understand the business as well.",
   "video": "9.4"
  },
  {
   "type": "match",
   "q": "Match each assignment to its type.",
   "pairs": [
    [
     "Battery purchase prices",
     "Value for money"
    ],
    [
     "ERP user access review",
     "IT audit"
    ],
    [
     "Brierley Hill theft allegation",
     "Fraud investigation"
    ],
    [
     "Battery safety rules",
     "Regulatory compliance"
    ],
    [
     "Online query response times",
     "Customer experience"
    ]
   ],
   "why": "Each assignment type has a different focus.",
   "video": "9.5"
  },
  {
   "type": "match",
   "q": "Match each E to its meaning.",
   "pairs": [
    [
     "Economy",
     "Lowest cost inputs of the right quality"
    ],
    [
     "Efficiency",
     "Most output for the inputs"
    ],
    [
     "Effectiveness",
     "Achieving the objectives"
    ]
   ],
   "why": "The three Es of value for money.",
   "video": "9.5"
  },
  {
   "type": "order",
   "q": "Put the sections of an internal audit report in a sensible order.",
   "items": [
    "Terms of reference",
    "Executive summary",
    "Scope and work performed",
    "Findings",
    "Recommendations",
    "Management responses"
   ],
   "why": "Purpose, summary, work, findings, actions, responses.",
   "video": "9.6"
  },
  {
   "type": "mcq",
   "q": "An operational internal audit focuses on…",
   "opts": [
    "The true and fair view",
    "How efficiently and effectively a process or department runs",
    "Tax compliance only",
    "Share capital"
   ],
   "a": 1,
   "why": "Operational audits review operations, not just financial records.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "match",
   "q": "Match each risk to the assertion.",
   "pairs": [
    [
     "Batteries worth less than cost",
     "Valuation"
    ],
    [
     "Bikes held for a customer counted as inventory",
     "Rights and obligations"
    ],
    [
     "Unrecorded supplier invoices",
     "Completeness"
    ],
    [
     "Fictitious year-end sales",
     "Occurrence"
    ],
    [
     "March sale recorded in April",
     "Cut-off"
    ]
   ],
   "why": "Each risk links to a specific assertion.",
   "video": "10.1"
  },
  {
   "type": "order",
   "q": "Rank this evidence from MOST to LEAST reliable.",
   "items": [
    "Bank confirmation received directly by the auditor",
    "Supplier statement held by the client",
    "Client's own bank reconciliation",
    "Finance director's verbal explanation"
   ],
   "why": "External and direct beats internal and oral.",
   "video": "10.2"
  },
  {
   "type": "match",
   "q": "Match each procedure to an example.",
   "pairs": [
    [
     "Inspection",
     "Examine the purchase invoice for new racking"
    ],
    [
     "Observation",
     "Watch the inventory count"
    ],
    [
     "External confirmation",
     "Letter from Midshire Bank"
    ],
    [
     "Recalculation",
     "Recompute depreciation"
    ],
    [
     "Reperformance",
     "Redo the bank reconciliation"
    ]
   ],
   "why": "Seven procedures in ISA 500.",
   "video": "10.3"
  },
  {
   "type": "mcq",
   "q": "Tracing a sample of despatch notes to sales invoices tests which assertion?",
   "opts": [
    "Occurrence",
    "Completeness",
    "Existence",
    "Valuation"
   ],
   "a": 1,
   "why": "From source documents to records tests completeness.",
   "video": "10.2"
  },
  {
   "type": "mcq",
   "q": "Which step comes FIRST in a substantive analytical procedure?",
   "opts": [
    "Investigate differences",
    "Develop an expectation",
    "Compare with the recorded amount",
    "Set sample size"
   ],
   "a": 1,
   "why": "Expectation, threshold, comparison, investigation.",
   "video": "10.4"
  },
  {
   "type": "num",
   "q": "Errors of $4,000 were found in a sample worth $400,000. The population is $7,900,000. What is the projected error?",
   "a": 79000,
   "unit": "$",
   "why": "4,000 ÷ 400,000 × 7,900,000 = 79,000.",
   "video": "10.5"
  },
  {
   "type": "sort",
   "q": "Statistical or non-statistical selection?",
   "cats": [
    "Statistical",
    "Non-statistical"
   ],
   "items": [
    [
     "Random selection",
     0
    ],
    [
     "Monetary unit sampling",
     0
    ],
    [
     "Haphazard selection",
     1
    ],
    [
     "Systematic selection with random start",
     0
    ],
    [
     "Selecting items the auditor finds interesting",
     1
    ]
   ],
   "why": "Statistical methods give every item a known chance and use probability theory.",
   "video": "10.5"
  },
  {
   "type": "sort",
   "q": "Audit software / data analytics, or test data?",
   "cats": [
    "Software or analytics",
    "Test data"
   ],
   "items": [
    [
     "Search all journals posted on Sundays",
     0
    ],
    [
     "Enter an order over a credit limit to see if it's blocked",
     1
    ],
    [
     "Find duplicate supplier payments",
     0
    ],
    [
     "Input 70 hours to test the payroll range check",
     1
    ]
   ],
   "why": "Software interrogates data; test data tests system controls.",
   "video": "10.6"
  }
 ],
 "11": [
  {
   "type": "order",
   "q": "Put the receivables confirmation steps in order.",
   "items": [
    "Obtain the client's permission",
    "Select the sample from the aged listing",
    "Client prepares the requests",
    "Auditor sends them; replies go to the auditor",
    "Investigate differences and non-replies"
   ],
   "why": "The auditor controls the process from sending to receipt.",
   "video": "11.1"
  },
  {
   "type": "mcq",
   "q": "A customer doesn't reply to a positive confirmation. The best alternative procedure is…",
   "opts": [
    "Assume the balance is correct",
    "Check cash received after the year end",
    "Send a negative request",
    "Remove the balance"
   ],
   "a": 1,
   "why": "After-date cash gives strong evidence of existence and valuation.",
   "video": "11.1"
  },
  {
   "type": "match",
   "q": "Match each revenue procedure to the assertion it tests.",
   "pairs": [
    [
     "Vouch invoices to despatch notes",
     "Occurrence"
    ],
    [
     "Trace despatch notes to invoices",
     "Completeness"
    ],
    [
     "Test despatches around 31 March",
     "Cut-off"
    ],
    [
     "Agree prices to price list",
     "Accuracy"
    ]
   ],
   "why": "Direction and timing determine the assertion.",
   "video": "11.2"
  },
  {
   "type": "sort",
   "q": "Test count direction: which assertion?",
   "cats": [
    "Existence",
    "Completeness"
   ],
   "items": [
    [
     "Select from the inventory records, find on the floor",
     0
    ],
    [
     "Select on the floor, trace to the count sheets",
     1
    ],
    [
     "Pick ERP lines with high values and inspect them",
     0
    ],
    [
     "Choose items in a corner of the warehouse and look for them in the records",
     1
    ]
   ],
   "why": "Records to floor tests existence; floor to records tests completeness.",
   "video": "11.3"
  },
  {
   "type": "mcq",
   "q": "120 Cargo bikes are in Brindley's warehouse but paid for by customers. They should be…",
   "opts": [
    "Included in inventory",
    "Excluded from inventory",
    "Included at NRV",
    "Disclosed only"
   ],
   "a": 1,
   "why": "Rights and obligations: they belong to the customers.",
   "video": "11.4"
  },
  {
   "type": "num",
   "q": "1,500 batteries cost $400 each. Selling price $300, costs to sell $20. What is the write-down?",
   "a": 180000,
   "unit": "$",
   "why": "NRV 280; write-down 1,500 × 120 = 180,000.",
   "video": "11.5"
  },
  {
   "type": "mcq",
   "q": "Payments of $350,000 recorded on 30 March were not sent until 8 April. The effect is…",
   "opts": [
    "Payables overstated",
    "Payables understated and overdraft overstated",
    "Revenue overstated",
    "No effect"
   ],
   "a": 1,
   "why": "Window dressing: reverse the payments, increasing payables and reducing the overdraft.",
   "video": "11.6"
  },
  {
   "type": "mcq",
   "q": "Which is the strongest evidence of Brindley's loan balance?",
   "opts": [
    "The loan agreement",
    "A bank confirmation received directly",
    "The ERP ledger",
    "Board minutes"
   ],
   "a": 1,
   "why": "External, direct, and at the year end.",
   "video": "11.6"
  }
 ],
 "12": [
  {
   "type": "mcq",
   "q": "The main risk for trade payables is…",
   "opts": [
    "Existence",
    "Completeness",
    "Rights",
    "Valuation"
   ],
   "a": 1,
   "why": "Liabilities tend to be understated.",
   "video": "12.1"
  },
  {
   "type": "sort",
   "q": "Does the procedure test completeness of payables?",
   "cats": [
    "Yes",
    "No"
   ],
   "items": [
    [
     "Review payments made after the year end",
     0
    ],
    [
     "Vouch payables ledger balances to invoices",
     1
    ],
    [
     "Investigate GRNs with no invoice",
     0
    ],
    [
     "Reconcile statements of major suppliers with nil balances",
     0
    ],
    [
     "Agree ledger balances to the trial balance",
     1
    ]
   ],
   "why": "Completeness tests start outside the ledger.",
   "video": "12.1"
  },
  {
   "type": "mcq",
   "q": "A payroll proof in total compares…",
   "opts": [
    "Net pay with bank payments",
    "Recorded payroll with an expectation from headcount and pay rates",
    "Payslips with contracts",
    "Tax with returns"
   ],
   "a": 1,
   "why": "A substantive analytical procedure.",
   "video": "12.2"
  },
  {
   "type": "match",
   "q": "Match each NCA procedure to its assertion.",
   "pairs": [
    [
     "Inspect assets selected from the register",
     "Existence"
    ],
    [
     "Trace assets on site to the register",
     "Completeness"
    ],
    [
     "Inspect title deeds",
     "Rights and obligations"
    ],
    [
     "Recalculate depreciation",
     "Valuation"
    ]
   ],
   "why": "Direction and type of procedure decide the assertion.",
   "video": "12.3"
  },
  {
   "type": "order",
   "q": "Which IAS 38 criteria? Put them in the order the course lists them.",
   "items": [
    "Technical feasibility",
    "Intention to complete",
    "Ability to use or sell",
    "Probable future benefits",
    "Adequate resources",
    "Reliable measurement"
   ],
   "why": "All six must be met to capitalise.",
   "video": "12.4"
  },
  {
   "type": "sort",
   "q": "IAS 37 treatment?",
   "cats": [
    "Provision",
    "Disclose",
    "Nothing"
   ],
   "items": [
    [
     "Present obligation, probable outflow, estimable",
     0
    ],
    [
     "Possible obligation",
     1
    ],
    [
     "Remote chance of outflow",
     2
    ],
    [
     "Lawyers say claim is possible, not probable",
     1
    ]
   ],
   "why": "Probable: provide; possible: disclose; remote: nothing.",
   "video": "12.5"
  },
  {
   "type": "num",
   "q": "The $10m loan is repayable at $2m a year. How much is a current liability at 31 March 2027 (in $m)?",
   "a": 2,
   "unit": "$m",
   "why": "The instalment due within 12 months.",
   "video": "12.5"
  },
  {
   "type": "mcq",
   "q": "Joanna's bonus is 1% of profit. Audit adjustments reduce profit by $500,000. The bonus should…",
   "opts": [
    "Stay at $32,000",
    "Fall by $5,000",
    "Rise by $5,000",
    "Be removed"
   ],
   "a": 1,
   "why": "1% of $500,000 = $5,000 less.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "sort",
   "q": "Factor relates to the expert's competence or objectivity?",
   "cats": [
    "Competence",
    "Objectivity"
   ],
   "items": [
    [
     "Chartered engineer with battery experience",
     0
    ],
    [
     "Owns shares in Brindley",
     1
    ],
    [
     "Has published research on lithium cells",
     0
    ],
    [
     "Is Ellen Brindley's brother-in-law",
     1
    ]
   ],
   "why": "Competence is skills; objectivity is freedom from bias.",
   "video": "13.1"
  },
  {
   "type": "mcq",
   "q": "Under ISA 610, which is NOT one of the factors to evaluate about internal audit?",
   "opts": [
    "Objectivity",
    "Competence",
    "Systematic and disciplined approach",
    "Size of its budget compared with external audit fee"
   ],
   "a": 3,
   "why": "The three factors are objectivity, competence and approach.",
   "video": "13.2"
  },
  {
   "type": "match",
   "q": "Match each service auditor report to what it covers.",
   "pairs": [
    [
     "Type 1",
     "Design of controls at a date"
    ],
    [
     "Type 2",
     "Design and operating effectiveness over a period"
    ]
   ],
   "why": "Type 2 gives evidence controls operated.",
   "video": "13.3"
  },
  {
   "type": "mcq",
   "q": "For a charity like Lyecroft, materiality is usually based on…",
   "opts": [
    "Profit before tax",
    "Total income or expenditure",
    "Share capital",
    "Number of volunteers"
   ],
   "a": 1,
   "why": "Profit isn't the aim, so income or expenditure is used.",
   "video": "13.4"
  },
  {
   "type": "sort",
   "q": "Adjusting or non-adjusting event?",
   "cats": [
    "Adjusting",
    "Non-adjusting"
   ],
   "items": [
    [
     "Customer owing at year end goes into administration in April",
     0
    ],
    [
     "Flood at warehouse in May",
     1
    ],
    [
     "April sales show inventory NRV below cost at year end",
     0
    ],
    [
     "New share issue in May",
     1
    ],
    [
     "Court case settled in April for a year-end claim",
     0
    ]
   ],
   "why": "Adjusting events give evidence of year-end conditions.",
   "video": "13.5"
  },
  {
   "type": "num",
   "q": "The chain owed $1,100,000 and administrators expect to pay 10p in the dollar. What write-down is needed?",
   "a": 990000,
   "unit": "$",
   "why": "1,100,000 × 90% = 990,000.",
   "video": "13.5"
  },
  {
   "type": "order",
   "q": "Put the subsequent events periods in order and match the auditor's stance.",
   "items": [
    "Year end to report date: active procedures",
    "Report date to issue: act if aware",
    "After issue: act if aware, consider new report"
   ],
   "why": "Active duty ends at the report date.",
   "video": "13.5"
  },
  {
   "type": "mcq",
   "q": "A material uncertainty over going concern is NOT disclosed. The opinion is…",
   "opts": [
    "Unmodified",
    "Unmodified with emphasis of matter",
    "Qualified or adverse",
    "Disclaimer"
   ],
   "a": 2,
   "why": "Inadequate disclosure is a material misstatement.",
   "video": "13.6"
  }
 ],
 "14": [
  {
   "type": "sort",
   "q": "Required by ISA 580 or specific to the circumstances?",
   "cats": [
    "Required",
    "Specific"
   ],
   "items": [
    [
     "Management has prepared the accounts in line with IFRS",
     0
    ],
    [
     "All transactions have been recorded",
     0
    ],
    [
     "The board intends to launch the Cargo in 2027",
     1
    ],
    [
     "All information and access has been provided",
     0
    ],
    [
     "Ironbridge will provide extra funding if needed",
     1
    ]
   ],
   "why": "Three required representations; others relate to specific matters.",
   "video": "14.1"
  },
  {
   "type": "num",
   "q": "Revised materiality is $110,000. Uncorrected misstatements are $180,000 and $140,000. What is the total as a % of materiality (nearest whole %)?",
   "a": 291,
   "tol": 1,
   "unit": "%",
   "why": "320,000 ÷ 110,000 = 291%.",
   "video": "14.2"
  },
  {
   "type": "order",
   "q": "Put these sections of an unmodified auditor's report in order.",
   "items": [
    "Title",
    "Addressee",
    "Opinion",
    "Basis for opinion",
    "Responsibilities of management",
    "Auditor's responsibilities",
    "Signature, address and date"
   ],
   "why": "ISA 700 puts the opinion first.",
   "video": "14.3"
  },
  {
   "type": "match",
   "q": "Match each situation to the opinion.",
   "pairs": [
    [
     "Material misstatement, not pervasive",
     "Qualified: except for"
    ],
    [
     "Material misstatement, pervasive",
     "Adverse"
    ],
    [
     "Lack of evidence, not pervasive",
     "Qualified: except for possible effects"
    ],
    [
     "Lack of evidence, pervasive",
     "Disclaimer"
    ]
   ],
   "why": "The ISA 705 grid.",
   "video": "14.4"
  },
  {
   "type": "mcq",
   "q": "Which effect would make a misstatement pervasive?",
   "opts": [
    "It's above materiality",
    "It affects a substantial part of the financial statements",
    "It relates to one balance",
    "It was found late"
   ],
   "a": 1,
   "why": "Pervasive: not confined, substantial, or fundamental disclosures.",
   "video": "14.4"
  },
  {
   "type": "match",
   "q": "Match each section to its purpose.",
   "pairs": [
    [
     "Key audit matters",
     "Matters of most significance in the audit (listed)"
    ],
    [
     "Emphasis of matter",
     "Draws attention to a disclosed, fundamental matter"
    ],
    [
     "Other matter",
     "Relevant matter not presented in the accounts"
    ],
    [
     "Material uncertainty related to going concern",
     "Adequately disclosed going concern uncertainty"
    ]
   ],
   "why": "None of these modifies the opinion.",
   "video": "14.5"
  },
  {
   "type": "mcq",
   "q": "Management refuses to provide a required written representation. The auditor should normally…",
   "opts": [
    "Ignore it",
    "Give an unmodified opinion",
    "Disclaim an opinion",
    "Issue an emphasis of matter"
   ],
   "a": 2,
   "why": "ISA 580: doubt over integrity; normally disclaim.",
   "video": "14.1"
  },
  {
   "type": "order",
   "q": "Put the stages of the audit in order.",
   "items": [
    "Accept the engagement and agree terms",
    "Plan: risk and materiality",
    "Understand and test controls",
    "Substantive procedures",
    "Completion and reporting"
   ],
   "why": "The audit cycle from Lecture 1 to Lecture 14.",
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
