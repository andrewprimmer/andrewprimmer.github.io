/* End-of-lecture exercises for ACCA LW Corporate and Business Law.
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
   "q": "Criminal or civil?",
   "cats": [
    "Criminal",
    "Civil"
   ],
   "items": [
    [
     "Prosecution by the Crown Prosecution Service",
     0
    ],
    [
     "Claim for damages for breach of contract",
     1
    ],
    [
     "Proof beyond reasonable doubt",
     0
    ],
    [
     "Proof on the balance of probabilities",
     1
    ],
    [
     "The parties are claimant and defendant",
     1
    ],
    [
     "A fine or prison sentence",
     0
    ]
   ],
   "why": "Criminal law punishes on behalf of the state; civil law gives remedies to the person wronged.",
   "video": "1.1"
  },
  {
   "type": "order",
   "q": "Put the civil courts in order, lowest first.",
   "items": [
    "County court",
    "High Court",
    "Court of Appeal",
    "Supreme Court"
   ],
   "why": "Most claims start in the county court; the Supreme Court is the final court of appeal.",
   "video": "1.2"
  },
  {
   "type": "num",
   "q": "What is the upper limit, in pounds, for most claims on the small claims track?",
   "a": 10000,
   "unit": "£",
   "why": "Most claims up to £10,000 go on the small claims track.",
   "video": "1.2"
  },
  {
   "type": "mcq",
   "q": "Remarks made by a judge 'by the way', such as on hypothetical facts, are called…",
   "opts": [
    "Ratio decidendi",
    "Obiter dicta",
    "Stare decisis",
    "Per incuriam"
   ],
   "a": 1,
   "why": "Obiter dicta are persuasive, not binding.",
   "video": "1.3"
  },
  {
   "type": "match",
   "q": "Match each term to its meaning.",
   "pairs": [
    [
     "Distinguishing",
     "The material facts are different"
    ],
    [
     "Overruling",
     "A higher court rejects an earlier precedent in a later case"
    ],
    [
     "Reversing",
     "An appeal court changes the decision in the same case"
    ],
    [
     "Persuasive precedent",
     "May be followed but need not be"
    ]
   ],
   "why": "Ways courts deal with earlier decisions.",
   "video": "1.3"
  },
  {
   "type": "match",
   "q": "Match each type of delegated legislation to who makes it.",
   "pairs": [
    [
     "Statutory instrument",
     "A government minister"
    ],
    [
     "Bylaw",
     "A local authority"
    ],
    [
     "Order in Council",
     "The Privy Council"
    ]
   ],
   "why": "All are made under powers in an Act of Parliament.",
   "video": "1.4"
  },
  {
   "type": "match",
   "q": "Match each approach to statutory interpretation.",
   "pairs": [
    [
     "Literal rule",
     "Ordinary and natural meaning of the words"
    ],
    [
     "Golden rule",
     "Departs from the literal meaning to avoid absurdity"
    ],
    [
     "Mischief rule",
     "Asks what problem the Act was passed to remedy"
    ],
    [
     "Purposive approach",
     "Gives effect to Parliament's overall aim"
    ]
   ],
   "why": "Courts today usually take a purposive approach.",
   "video": "1.5"
  },
  {
   "type": "mcq",
   "q": "Under the Human Rights Act 1998, which section requires public authorities to act compatibly with Convention rights?",
   "opts": [
    "Section 3",
    "Section 4",
    "Section 6",
    "Section 10"
   ],
   "a": 2,
   "why": "s3 is interpretation, s4 the declaration of incompatibility, s6 public authorities.",
   "video": "1.6"
  }
 ],
 "2": [
  {
   "type": "sort",
   "q": "Offer or invitation to treat?",
   "cats": [
    "Offer",
    "Invitation to treat"
   ],
   "items": [
    [
     "Goods on a supermarket shelf",
     1
    ],
    [
     "A reward poster for a lost dog",
     0
    ],
    [
     "A newspaper advert for birds at a stated price",
     1
    ],
    [
     "A written order sent to a supplier",
     0
    ],
    [
     "An auctioneer asking for bids",
     1
    ],
    [
     "A smoke ball maker promising £100 to anyone who catches flu",
     0
    ]
   ],
   "why": "Displays, adverts and auctions invite offers; unilateral reward promises are offers.",
   "video": "2.1"
  },
  {
   "type": "match",
   "q": "Match each case to its principle.",
   "pairs": [
    [
     "Hyde v Wrench",
     "A counter-offer ends the original offer"
    ],
    [
     "Stevenson v McLean",
     "A request for information does not end an offer"
    ],
    [
     "Byrne v Van Tienhoven",
     "Revocation must be communicated"
    ],
    [
     "Dickinson v Dodds",
     "Revocation can come from a reliable third party"
    ]
   ],
   "why": "How offers end.",
   "video": "2.2"
  },
  {
   "type": "mcq",
   "q": "A posted acceptance is lost in the post. Under the postal rule…",
   "opts": [
    "There is no contract",
    "The contract was formed when it was posted",
    "The contract is formed when the offeror finds out",
    "The offeror can choose"
   ],
   "a": 1,
   "why": "Household Fire v Grant: posting completes acceptance, even if the letter is lost.",
   "video": "2.3"
  },
  {
   "type": "mcq",
   "q": "Felthouse v Bindley established that…",
   "opts": [
    "Silence can be acceptance if the offeror says so",
    "Silence is not acceptance",
    "Acceptance by post is effective when posted",
    "A counter-offer can be accepted"
   ],
   "a": 1,
   "why": "An offeror can't impose a contract by saying silence will count as acceptance.",
   "video": "2.3"
  },
  {
   "type": "sort",
   "q": "Good consideration or not?",
   "cats": [
    "Good",
    "Not good"
   ],
   "items": [
    [
     "A peppercorn for a lease",
     0
    ],
    [
     "Work done before the promise was made",
     1
    ],
    [
     "Chocolate bar wrappers",
     0
    ],
    [
     "A police officer doing their normal duty",
     1
    ],
    [
     "A promise to pay on delivery",
     0
    ],
    [
     "Part payment of a debt on the due date",
     1
    ]
   ],
   "why": "Consideration must be sufficient and not past; existing duties and part payment don't count.",
   "video": "2.4"
  },
  {
   "type": "num",
   "q": "A supplier owed £10,000 agrees to take £7,000 on the due date in full settlement. Ignoring estoppel, how much more can it sue for?",
   "a": 3000,
   "unit": "£",
   "why": "Foakes v Beer: part payment does not discharge the balance.",
   "video": "2.5"
  },
  {
   "type": "match",
   "q": "Match each case to the principle.",
   "pairs": [
    [
     "Williams v Roffey",
     "A practical benefit can be consideration"
    ],
    [
     "Stilk v Myrick",
     "Performing an existing contractual duty is no consideration"
    ],
    [
     "High Trees",
     "Promissory estoppel"
    ],
    [
     "Chappell v Nestlé",
     "Consideration need not be adequate"
    ]
   ],
   "why": "Consideration cases.",
   "video": "2.5"
  },
  {
   "type": "mcq",
   "q": "Kestrel and Hartwell agree a contract that says Brew Brothers may enforce the warranty. Can Brew Brothers sue Hartwell?",
   "opts": [
    "No, privity prevents it",
    "Yes, under the Contracts (Rights of Third Parties) Act 1999",
    "Only if it paid consideration",
    "Only if it signed the contract"
   ],
   "a": 1,
   "why": "The 1999 Act lets a third party enforce a term that expressly gives it that right.",
   "video": "2.6"
  }
 ],
 "3": [
  {
   "type": "match",
   "q": "Match each case to its point about terms and representations.",
   "pairs": [
    [
     "Oscar Chess v Williams",
     "A non-expert's statement is a representation"
    ],
    [
     "Dick Bentley v Harold Smith",
     "An expert's statement is likely a term"
    ],
    [
     "Bannerman v White",
     "A statement shown to be vital is a term"
    ],
    [
     "Routledge v McKay",
     "A long gap before contracting suggests a representation"
    ]
   ],
   "why": "The courts look for the parties' intention.",
   "video": "3.1"
  },
  {
   "type": "sort",
   "q": "Condition or warranty?",
   "cats": [
    "Condition",
    "Warranty"
   ],
   "items": [
    [
     "Missing the opening night of an opera (Poussard v Spiers)",
     0
    ],
    [
     "Missing some rehearsals (Bettini v Gye)",
     1
    ],
    [
     "Goods match their description (SGA s13)",
     0
    ],
    [
     "A minor term whose breach gives damages only",
     1
    ]
   ],
   "why": "Conditions go to the root; warranties are subsidiary.",
   "video": "3.2"
  },
  {
   "type": "mcq",
   "q": "Hong Kong Fir established that some terms are…",
   "opts": [
    "Always conditions",
    "Always warranties",
    "Innominate: classified by the effect of the breach",
    "Implied by statute"
   ],
   "a": 2,
   "why": "The seriousness of the consequences decides the remedy.",
   "video": "3.2"
  },
  {
   "type": "match",
   "q": "Match the implied term to its source in a business-to-business contract.",
   "pairs": [
    [
     "Goods of satisfactory quality",
     "Sale of Goods Act 1979 s14"
    ],
    [
     "Services with reasonable care and skill",
     "Supply of Goods and Services Act 1982 s13"
    ],
    [
     "Goods match their description",
     "Sale of Goods Act 1979 s13"
    ],
    [
     "Term needed to make the deal work",
     "The courts: business efficacy"
    ]
   ],
   "why": "Statute and the courts both imply terms.",
   "video": "3.3"
  },
  {
   "type": "sort",
   "q": "Is the exclusion clause incorporated?",
   "cats": [
    "Incorporated",
    "Not incorporated"
   ],
   "items": [
    [
     "In a signed contract the buyer didn't read",
     0
    ],
    [
     "On a notice in a hotel bedroom, seen after booking",
     1
    ],
    [
     "Printed on a deckchair receipt",
     1
    ],
    [
     "On a sign at a car park entrance, before the barrier",
     0
    ]
   ],
   "why": "Signature or reasonable prior notice incorporates; late notice and receipts don't.",
   "video": "3.4"
  },
  {
   "type": "mcq",
   "q": "Under UCTA 1977, a clause in a business contract excluding liability for negligent damage to property is…",
   "opts": [
    "Void",
    "Valid only if reasonable",
    "Always valid",
    "Valid only if the contract is signed"
   ],
   "a": 1,
   "why": "s2(2): subject to the reasonableness test.",
   "video": "3.5"
  },
  {
   "type": "num",
   "q": "Under the Consumer Rights Act 2015, how many days does the short-term right to reject faulty goods normally last?",
   "a": 30,
   "unit": "days",
   "why": "30 days from purchase, delivery or installation, whichever is later.",
   "video": "3.6"
  },
  {
   "type": "mcq",
   "q": "Under the Consumer Rights Act 2015, a term is unfair if…",
   "opts": [
    "It is in small print",
    "Contrary to good faith, it causes a significant imbalance to the consumer's detriment",
    "The trader is a small business",
    "It wasn't negotiated by a lawyer"
   ],
   "a": 1,
   "why": "The s62 test.",
   "video": "3.6"
  }
 ],
 "4": [
  {
   "type": "order",
   "q": "Put the four ways a contract may be discharged in the order this lecture covers them.",
   "items": [
    "Performance",
    "Agreement",
    "Frustration",
    "Breach"
   ],
   "why": "Performance, agreement, frustration and breach.",
   "video": "4.1"
  },
  {
   "type": "match",
   "q": "Match each case to its principle.",
   "pairs": [
    [
     "Cutter v Powell",
     "Entire contracts must be completely performed"
    ],
    [
     "Hoenig v Isaacs",
     "Substantial performance: price less cost of defects"
    ],
    [
     "Taylor v Caldwell",
     "Destruction of the subject matter frustrates"
    ],
    [
     "Davis Contractors v Fareham",
     "More expensive isn't frustration"
    ]
   ],
   "why": "Discharge by performance and frustration.",
   "video": "4.2"
  },
  {
   "type": "sort",
   "q": "Frustrated or not?",
   "cats": [
    "Frustrated",
    "Not frustrated"
   ],
   "items": [
    [
     "The hall hired for a concert burns down",
     0
    ],
    [
     "The contract simply becomes more expensive",
     1
    ],
    [
     "The coronation the room was hired to view is cancelled",
     0
    ],
    [
     "The party's own decision causes the impossibility",
     1
    ],
    [
     "A new law makes the contract illegal",
     0
    ]
   ],
   "why": "Frustration needs a supervening event, not self-induced, making performance impossible, illegal or radically different.",
   "video": "4.2"
  },
  {
   "type": "mcq",
   "q": "Hochster v De La Tour shows that after an anticipatory breach the innocent party may…",
   "opts": [
    "Only sue after the performance date",
    "Sue immediately",
    "Never sue",
    "Only seek specific performance"
   ],
   "a": 1,
   "why": "It can accept the repudiation and sue at once.",
   "video": "4.3"
  },
  {
   "type": "num",
   "q": "A simple contract was breached on 1 May 2021. By what year must Kestrel start proceedings (the last year within the limitation period)?",
   "a": 2027,
   "unit": "",
   "why": "Six years from breach: 1 May 2027.",
   "video": "4.3"
  },
  {
   "type": "mcq",
   "q": "Under the second limb of Hadley v Baxendale, a loss is recoverable if…",
   "opts": [
    "It arises naturally",
    "It was in both parties' contemplation at the time of contracting",
    "The claimant suffered it",
    "It was caused by the breach"
   ],
   "a": 1,
   "why": "Special knowledge brings unusual losses into contemplation.",
   "video": "4.4"
  },
  {
   "type": "num",
   "q": "A contract has a valid liquidated damages clause of £200 per day late. Delivery is 42 days late. How much can Kestrel claim under it?",
   "a": 8400,
   "unit": "£",
   "why": "42 × 200 = £8,400.",
   "video": "4.5"
  },
  {
   "type": "sort",
   "q": "Is specific performance likely?",
   "cats": [
    "Likely",
    "Unlikely"
   ],
   "items": [
    [
     "Sale of a house",
     0
    ],
    [
     "Sale of a unique painting",
     0
    ],
    [
     "A contract to sing at a concert",
     1
    ],
    [
     "Sale of ordinary goods available elsewhere",
     1
    ],
    [
     "Where the claimant delayed for years",
     1
    ]
   ],
   "why": "Only where damages are inadequate, and the claimant has acted fairly.",
   "video": "4.6"
  }
 ],
 "5": [
  {
   "type": "match",
   "q": "Match each element of passing off to its meaning.",
   "pairs": [
    [
     "Goodwill",
     "The attractive force that brings in custom"
    ],
    [
     "Misrepresentation",
     "Leading the public to think goods are the claimant's"
    ],
    [
     "Damage",
     "Loss of sales or reputation, or likely loss"
    ]
   ],
   "why": "The classic trinity from Reckitt & Colman v Borden.",
   "video": "5.1"
  },
  {
   "type": "order",
   "q": "Put the Caparo stages in order.",
   "items": [
    "Reasonable foreseeability of harm",
    "Proximity between the parties",
    "Fair, just and reasonable to impose a duty"
   ],
   "why": "Foreseeability, proximity, then fairness.",
   "video": "5.2"
  },
  {
   "type": "match",
   "q": "Match each case to its point on breach.",
   "pairs": [
    [
     "Bolton v Stone",
     "A very small risk may be reasonable to run"
    ],
    [
     "Paris v Stepney BC",
     "More care where the harm would be very serious"
    ],
    [
     "Latimer v AEC",
     "Precautions must be proportionate to the risk"
    ],
    [
     "Bolam v Friern HMC",
     "Professionals are judged by their profession's standards"
    ]
   ],
   "why": "Factors in the standard of care.",
   "video": "5.3"
  },
  {
   "type": "mcq",
   "q": "In The Wagon Mound (No 1), the fire damage was not recoverable because…",
   "opts": [
    "There was no duty of care",
    "Fire was not a reasonably foreseeable type of damage",
    "The claimant consented",
    "There was no breach"
   ],
   "a": 1,
   "why": "Remoteness in tort: the type of damage must be reasonably foreseeable.",
   "video": "5.4"
  },
  {
   "type": "num",
   "q": "Damages are assessed at £40,000 and the claimant is held 30% to blame. How much will they receive?",
   "a": 28000,
   "unit": "£",
   "why": "40,000 × 70% = £28,000.",
   "video": "5.5"
  },
  {
   "type": "sort",
   "q": "Is the employer likely to be vicariously liable?",
   "cats": [
    "Liable",
    "Not liable"
   ],
   "items": [
    [
     "An employee driver speeds on a delivery against orders",
     0
    ],
    [
     "An employee goes on a personal trip miles off route",
     1
    ],
    [
     "A warehouse worker smokes and starts a fire while working",
     0
    ],
    [
     "An independent contractor is careless on a job",
     1
    ]
   ],
   "why": "Close connection with the job is the test; independent contractors are generally not covered.",
   "video": "5.5"
  },
  {
   "type": "mcq",
   "q": "In Caparo v Dickman, why did the auditors owe no duty to the investor?",
   "opts": [
    "They weren't negligent",
    "The audit was for shareholders as a body, not to guide individual investment decisions",
    "There was a disclaimer",
    "The investor was a company"
   ],
   "a": 1,
   "why": "No proximity for the purpose of investment decisions.",
   "video": "5.6"
  },
  {
   "type": "mcq",
   "q": "In ADT v BDO Binder Hamlyn, the auditors were liable because…",
   "opts": [
    "They audited a public company",
    "A partner gave a direct assurance to a known bidder for a known transaction",
    "They were negligent in the audit only",
    "All investors are owed a duty"
   ],
   "a": 1,
   "why": "Direct assurance created the special relationship.",
   "video": "5.6"
  }
 ],
 "6": [
  {
   "type": "sort",
   "q": "Points towards employee or self-employed?",
   "cats": [
    "Employee",
    "Self-employed"
   ],
   "items": [
    [
     "Employer controls how and when work is done",
     0
    ],
    [
     "Owns and maintains own van",
     1
    ],
    [
     "Can freely send a substitute",
     1
    ],
    [
     "Part of the business's organisation",
     0
    ],
    [
     "Bears risk of profit and loss",
     1
    ],
    [
     "Must accept work that is offered",
     0
    ]
   ],
   "why": "Control, integration and mutuality suggest employment; own equipment, risk and substitution suggest self-employment.",
   "video": "6.1"
  },
  {
   "type": "sort",
   "q": "Whose common law duty?",
   "cats": [
    "Employer",
    "Employee"
   ],
   "items": [
    [
     "Provide a safe system of work",
     0
    ],
    [
     "Obey reasonable lawful orders",
     1
    ],
    [
     "Maintain mutual trust and confidence",
     0
    ],
    [
     "Act with fidelity and good faith",
     1
    ],
    [
     "Exercise reasonable care and skill",
     1
    ],
    [
     "Pay agreed wages",
     0
    ]
   ],
   "why": "Mutual trust and confidence binds both, but is usually framed as the employer's duty.",
   "video": "6.2"
  },
  {
   "type": "num",
   "q": "Ellie has 7 complete years' service. What is the statutory minimum notice Kestrel must give her, in weeks?",
   "a": 7,
   "unit": "weeks",
   "why": "One week per complete year after 2 years, up to 12.",
   "video": "6.3"
  },
  {
   "type": "mcq",
   "q": "Western Excavating v Sharp decided that constructive dismissal requires…",
   "opts": [
    "Unreasonable behaviour by the employer",
    "A repudiatory breach of contract by the employer",
    "Two years' service",
    "A written resignation"
   ],
   "a": 1,
   "why": "The contract test, not a reasonableness test.",
   "video": "6.3"
  },
  {
   "type": "num",
   "q": "A manager on £3,000 a month is dismissed without the 3 months' notice in her contract, and doesn't find work. What are her wrongful dismissal damages?",
   "a": 9000,
   "unit": "£",
   "why": "Three months' pay: 3 × £3,000.",
   "video": "6.4"
  },
  {
   "type": "order",
   "q": "Put the unfair dismissal questions in the order a tribunal asks them.",
   "items": [
    "Was the claimant an employee with qualifying service?",
    "Was the claimant dismissed?",
    "What was the reason, and is it potentially fair?",
    "Was dismissal reasonable and the procedure fair?",
    "What remedy?"
   ],
   "why": "Eligibility, dismissal, reason, reasonableness, remedy.",
   "video": "6.5"
  },
  {
   "type": "sort",
   "q": "Fair reason, or automatically unfair?",
   "cats": [
    "Potentially fair",
    "Automatically unfair"
   ],
   "items": [
    [
     "Gross misconduct (theft)",
     0
    ],
    [
     "Being pregnant",
     1
    ],
    [
     "Losing a driving licence needed for the job",
     0
    ],
    [
     "Blowing the whistle on fraud",
     1
    ],
    [
     "Genuine redundancy, fairly selected",
     0
    ],
    [
     "Joining a trade union",
     1
    ]
   ],
   "why": "Automatically unfair reasons need no qualifying service.",
   "video": "6.5"
  },
  {
   "type": "num",
   "q": "Ruth, aged 45, has 10 years' service: 4 years aged 41+ and 6 years aged 35–40. Her weekly pay is £400. What is her statutory redundancy pay?",
   "a": 4800,
   "unit": "£",
   "why": "(4 × 1.5 + 6 × 1) = 12 weeks × £400 = £4,800.",
   "video": "6.6"
  }
 ],
 "7": [
  {
   "type": "match",
   "q": "Match each way agency arises to its example.",
   "pairs": [
    [
     "Express agreement",
     "A written contract appointing a sales agent"
    ],
    [
     "Ratification",
     "The principal later adopts a deal made in its name"
    ],
    [
     "Necessity",
     "A carrier sells perishable goods in an emergency"
    ],
    [
     "Estoppel",
     "The principal's conduct suggests the agent has authority"
    ]
   ],
   "why": "Four ways to create agency.",
   "video": "7.1"
  },
  {
   "type": "mcq",
   "q": "Which is NOT a requirement for ratification?",
   "opts": [
    "The principal existed when the contract was made",
    "The agent named or identified the principal",
    "The third party agrees to ratification",
    "The principal ratifies within a reasonable time"
   ],
   "a": 2,
   "why": "The principal ratifies; the third party's consent isn't needed.",
   "video": "7.1"
  },
  {
   "type": "mcq",
   "q": "Freeman & Lockyer v Buckhurst Park Properties concerned…",
   "opts": [
    "A partner's authority",
    "Apparent authority of a director acting as managing director",
    "An agent of necessity",
    "Breach of warranty of authority"
   ],
   "a": 1,
   "why": "The board allowed him to act as MD, so the company was bound.",
   "video": "7.2"
  },
  {
   "type": "sort",
   "q": "Agent's duty or agent's right?",
   "cats": [
    "Duty",
    "Right"
   ],
   "items": [
    [
     "Act with reasonable care and skill",
     0
    ],
    [
     "Be paid agreed commission",
     1
    ],
    [
     "Not to make a secret profit",
     0
    ],
    [
     "Be indemnified for proper expenses",
     1
    ],
    [
     "Account for money received",
     0
    ],
    [
     "Lien over the principal's goods",
     1
    ]
   ],
   "why": "Duties of performance and loyalty; rights to payment and indemnity.",
   "video": "7.3"
  },
  {
   "type": "match",
   "q": "Match each partnership type to its law.",
   "pairs": [
    [
     "General partnership",
     "Partnership Act 1890"
    ],
    [
     "Limited partnership",
     "Limited Partnerships Act 1907"
    ],
    [
     "Limited liability partnership",
     "Limited Liability Partnerships Act 2000"
    ]
   ],
   "why": "Three forms of partnership.",
   "video": "7.4"
  },
  {
   "type": "mcq",
   "q": "Under s17 Partnership Act 1890, a new partner is…",
   "opts": [
    "Liable for all the firm's debts",
    "Not liable for debts incurred before joining",
    "Liable only for torts",
    "Liable only if a deed is signed"
   ],
   "a": 1,
   "why": "Incoming partners aren't liable for earlier debts unless they agree.",
   "video": "7.5"
  },
  {
   "type": "order",
   "q": "Put the order of distribution on dissolution (s44) in order.",
   "items": [
    "Outside creditors",
    "Partners' loans to the firm",
    "Partners' capital",
    "Surplus in profit-sharing ratio"
   ],
   "why": "Outsiders first, then partners' advances, capital, and surplus.",
   "video": "7.6"
  },
  {
   "type": "num",
   "q": "Assets £90,000; creditors £50,000; Maya's loan £10,000; capital Maya £30,000, Sam £10,000; profits shared equally. How much does Sam receive?",
   "a": 5000,
   "unit": "£",
   "why": "£30,000 left for £40,000 capital: £10,000 capital loss shared equally; Sam gets 10,000 − 5,000 = £5,000.",
   "video": "7.6"
  }
 ],
 "8": [
  {
   "type": "sort",
   "q": "Sole trader or company?",
   "cats": [
    "Sole trader",
    "Company"
   ],
   "items": [
    [
     "Owner has unlimited liability",
     0
    ],
    [
     "Separate legal person",
     1
    ],
    [
     "Can grant a floating charge",
     1
    ],
    [
     "Accounts need not be published",
     0
    ],
    [
     "Perpetual succession",
     1
    ]
   ],
   "why": "Incorporation brings separate personality, limited liability and floating charges, at the cost of publicity.",
   "video": "8.1"
  },
  {
   "type": "num",
   "q": "Sam holds 3,000 £1 shares paid up to 50p each. If the company is wound up insolvent, how much must he pay?",
   "a": 1500,
   "unit": "£",
   "why": "3,000 × 50p unpaid = £1,500.",
   "video": "8.2"
  },
  {
   "type": "sort",
   "q": "Private or public company?",
   "cats": [
    "Private",
    "Public"
   ],
   "items": [
    [
     "Minimum allotted share capital of £50,000",
     1
    ],
    [
     "Can have just one director",
     0
    ],
    [
     "Must have a qualified company secretary",
     1
    ],
    [
     "Can't offer shares to the public",
     0
    ],
    [
     "Needs a trading certificate before trading, if newly formed",
     1
    ]
   ],
   "why": "Public companies carry extra requirements.",
   "video": "8.3"
  },
  {
   "type": "num",
   "q": "What is the minimum allotted share capital, in pounds, for a public limited company?",
   "a": 50000,
   "unit": "£",
   "why": "£50,000, at least a quarter paid up (s763, s586).",
   "video": "8.3"
  },
  {
   "type": "match",
   "q": "Match each case to its point.",
   "pairs": [
    [
     "Salomon v Salomon",
     "A company is separate even if one person owns it"
    ],
    [
     "Lee v Lee's Air Farming",
     "A controlling shareholder can be an employee"
    ],
    [
     "Macaura v Northern Assurance",
     "A shareholder has no insurable interest in company property"
    ],
    [
     "Adams v Cape Industries",
     "A group isn't a single economic unit"
    ]
   ],
   "why": "Separate personality cases.",
   "video": "8.4"
  },
  {
   "type": "match",
   "q": "Match each statutory provision to its effect.",
   "pairs": [
    [
     "IA 1986 s214",
     "Wrongful trading: director may have to contribute"
    ],
    [
     "IA 1986 s216",
     "Restriction on re-using an insolvent company's name"
    ],
    [
     "CA 2006 s767",
     "Directors liable if a plc trades without a trading certificate"
    ],
    [
     "IA 1986 s213",
     "Fraudulent trading: anyone party to it may contribute"
    ]
   ],
   "why": "Statutory lifting of the veil.",
   "video": "8.5"
  },
  {
   "type": "mcq",
   "q": "In Gilford Motor Co v Horne, the court…",
   "opts": [
    "Refused to lift the veil",
    "Granted an injunction against the ex-employee and his company",
    "Held the company was a separate person with no liability",
    "Ordered the company to be wound up"
   ],
   "a": 1,
   "why": "The company was a sham to evade his restraint.",
   "video": "8.6"
  },
  {
   "type": "mcq",
   "q": "Prest v Petrodel Resources (2013) limits piercing the veil to cases where…",
   "opts": [
    "A company is in a group",
    "Justice requires it",
    "A person uses a company to evade an existing legal obligation",
    "Directors act negligently"
   ],
   "a": 2,
   "why": "The evasion principle, as a last resort.",
   "video": "8.6"
  }
 ],
 "9": [
  {
   "type": "mcq",
   "q": "A promoter sells property to the company at a profit without disclosure. The company can…",
   "opts": [
    "Do nothing: promoters owe no duties",
    "Rescind or recover the secret profit",
    "Only sue for damages if it made a loss",
    "Expel the promoter as a member"
   ],
   "a": 1,
   "why": "Erlanger v New Sombrero Phosphate.",
   "video": "9.1"
  },
  {
   "type": "mcq",
   "q": "Under s51 Companies Act 2006, a pre-incorporation contract…",
   "opts": [
    "Binds the company once formed",
    "Takes effect as a contract with the person who made it",
    "Is void",
    "Binds the subscribers jointly"
   ],
   "a": 1,
   "why": "The company can't ratify; the person is personally liable.",
   "video": "9.2"
  },
  {
   "type": "order",
   "q": "Put these incorporation steps in order.",
   "items": [
    "Choose and check the name",
    "Prepare the memorandum and articles (or use model articles)",
    "File the application and statements with Companies House",
    "Receive the certificate of incorporation",
    "Start trading as the company"
   ],
   "why": "Name, documents, filing, certificate, then trade.",
   "video": "9.3"
  },
  {
   "type": "sort",
   "q": "Must Kestrel Coffee Ltd file it with the application to register?",
   "cats": [
    "Filed with the application",
    "Not filed with the application"
   ],
   "items": [
    [
     "Memorandum of association",
     0
    ],
    [
     "Statement of capital",
     0
    ],
    [
     "Statement of proposed officers",
     0
    ],
    [
     "First year's accounts",
     1
    ],
    [
     "Confirmation statement",
     1
    ]
   ],
   "why": "Accounts and confirmation statements come later.",
   "video": "9.3"
  },
  {
   "type": "num",
   "q": "Within how many months of its year end must a private company file its accounts?",
   "a": 9,
   "unit": "months",
   "why": "Nine months for private companies; six for public.",
   "video": "9.4"
  },
  {
   "type": "num",
   "q": "A person with significant control holds more than what percentage of the shares or votes?",
   "a": 25,
   "unit": "%",
   "why": "More than 25%, or can appoint or remove a majority of the board, or has significant influence.",
   "video": "9.4"
  },
  {
   "type": "match",
   "q": "Match each case to its point on s33.",
   "pairs": [
    [
     "Hickman v Kent Sheep Breeders",
     "Members are bound by the articles, e.g. an arbitration clause"
    ],
    [
     "Eley v Positive Government Life",
     "Outsider rights in the articles can't be enforced"
    ],
    [
     "Rayfield v Hands",
     "Members can enforce the articles against each other"
    ]
   ],
   "why": "The articles as a statutory contract.",
   "video": "9.5"
  },
  {
   "type": "sort",
   "q": "Valid alteration of articles?",
   "cats": [
    "Likely valid",
    "Likely invalid"
   ],
   "items": [
    [
     "Compulsory purchase of a member who competes (Sidebottom)",
     0
    ],
    [
     "Compulsory purchase of any minority at the majority's choice (Brown)",
     1
    ],
    [
     "Change passed by ordinary resolution",
     1
    ],
    [
     "Change in good faith that removes a lien right equally for all (Allen v Gold Reefs)",
     0
    ]
   ],
   "why": "Special resolution plus bona fide for the company as a whole.",
   "video": "9.6"
  }
 ],
 "10": [
  {
   "type": "sort",
   "q": "Ordinary or preference shares (typically)?",
   "cats": [
    "Ordinary",
    "Preference"
   ],
   "items": [
    [
     "Fixed dividend paid first",
     1
    ],
    [
     "Usually carry votes",
     0
    ],
    [
     "Cumulative dividend by default",
     1
    ],
    [
     "Entitled to the surplus on winding up",
     0
    ],
    [
     "Bear the most risk",
     0
    ]
   ],
   "why": "Preference shares trade votes and upside for priority.",
   "video": "10.1"
  },
  {
   "type": "num",
   "q": "Holders of what percentage of a class who didn't consent can apply to court to cancel a variation under s633?",
   "a": 15,
   "unit": "%",
   "why": "At least 15% of the class, within 21 days.",
   "video": "10.2"
  },
  {
   "type": "mcq",
   "q": "White v Bristol Aeroplane held that issuing new shares that reduced an existing class's voting influence was…",
   "opts": [
    "A variation of class rights",
    "Not a variation: only the enjoyment of the rights was affected",
    "Void",
    "A reduction of capital"
   ],
   "a": 1,
   "why": "Rights versus their enjoyment.",
   "video": "10.2"
  },
  {
   "type": "mcq",
   "q": "Under s561, pre-emption rights apply when a company allots…",
   "opts": [
    "Any shares",
    "Ordinary shares for cash",
    "Preference shares for an asset",
    "Bonus shares"
   ],
   "a": 1,
   "why": "Equity securities for cash; bonus and non-cash issues are outside it.",
   "video": "10.3"
  },
  {
   "type": "num",
   "q": "Dev pays £4 each for 2,000 £1 ordinary shares. How much is credited to the share premium account?",
   "a": 6000,
   "unit": "£",
   "why": "2,000 × (£4 − £1) = £6,000.",
   "video": "10.4"
  },
  {
   "type": "sort",
   "q": "Share or debenture?",
   "cats": [
    "Share",
    "Debenture"
   ],
   "items": [
    [
     "Holder is a member of the company",
     0
    ],
    [
     "Return is interest, payable even with no profits",
     1
    ],
    [
     "Usually secured on the company's assets",
     1
    ],
    [
     "Return paid only from distributable profits",
     0
    ],
    [
     "Repaid before members on winding up",
     1
    ]
   ],
   "why": "Members versus creditors.",
   "video": "10.5"
  },
  {
   "type": "sort",
   "q": "Fixed or floating charge?",
   "cats": [
    "Fixed",
    "Floating"
   ],
   "items": [
    [
     "Over the company's freehold roastery",
     0
    ],
    [
     "Over stock that's constantly bought and sold",
     1
    ],
    [
     "Company can't sell the asset without consent",
     0
    ],
    [
     "Crystallises on liquidation",
     1
    ],
    [
     "Ranks after preferential creditors",
     1
    ]
   ],
   "why": "Fixed charges attach; floating charges float until crystallisation.",
   "video": "10.6"
  },
  {
   "type": "num",
   "q": "A charge is created on 1 March. By how many days after creation must it be delivered for registration?",
   "a": 21,
   "unit": "days",
   "why": "21 days beginning with the day after creation (s859A).",
   "video": "10.6"
  }
 ],
 "11": [
  {
   "type": "sort",
   "q": "Allowed or a breach of capital maintenance?",
   "cats": [
    "Allowed",
    "Breach"
   ],
   "items": [
    [
     "Paying a dividend out of distributable profits",
     0
    ],
    [
     "Paying a dividend out of the share premium account",
     1
    ],
    [
     "Issuing £1 shares at 90p",
     1
    ],
    [
     "Buying back shares out of distributable profits",
     0
    ],
    [
     "Reducing capital with a special resolution and solvency statement (private)",
     0
    ]
   ],
   "why": "Capital can only leave the company through lawful routes.",
   "video": "11.1"
  },
  {
   "type": "mcq",
   "q": "A plc's net assets fall to half its called-up share capital. The directors must…",
   "opts": [
    "Wind the company up",
    "Call a general meeting within 28 days of becoming aware",
    "Reduce capital",
    "Do nothing"
   ],
   "a": 1,
   "why": "s656: serious loss of capital.",
   "video": "11.1"
  },
  {
   "type": "order",
   "q": "Put the private company solvency statement reduction in order.",
   "items": [
    "Directors make a solvency statement",
    "Members pass a special resolution",
    "File the statement, resolution and statement of capital within 15 days",
    "Registrar registers: reduction takes effect"
   ],
   "why": "The reduction takes effect on registration.",
   "video": "11.2"
  },
  {
   "type": "num",
   "q": "Kestrel buys back 10,000 £1 shares for £25,000, wholly out of distributable profits. How much must it transfer to the capital redemption reserve?",
   "a": 10000,
   "unit": "£",
   "why": "The nominal value of the shares bought back.",
   "video": "11.3"
  },
  {
   "type": "num",
   "q": "Kestrel (private) buys shares for £40,000. It has £15,000 of distributable profits and no fresh issue. What is the permissible capital payment?",
   "a": 25000,
   "unit": "£",
   "why": "40,000 − 15,000 = £25,000.",
   "video": "11.4"
  },
  {
   "type": "num",
   "q": "Realised profits £60,000, realised losses £25,000, unrealised revaluation gain £50,000. What is the maximum dividend for a private company?",
   "a": 35000,
   "unit": "£",
   "why": "Only realised profits count: 60,000 − 25,000.",
   "video": "11.5"
  },
  {
   "type": "num",
   "q": "A plc has net assets £140,000, called-up share capital £100,000 and share premium £20,000, with no other undistributable reserves. What is the maximum distribution?",
   "a": 20000,
   "unit": "£",
   "why": "140,000 − (100,000 + 20,000) = £20,000.",
   "video": "11.6"
  },
  {
   "type": "mcq",
   "q": "Under s847, a member who receives an unlawful dividend must repay it if they…",
   "opts": [
    "Received it at all",
    "Knew or had reasonable grounds to believe it was unlawful",
    "Are a director",
    "Hold over 25% of the shares"
   ],
   "a": 1,
   "why": "Innocent recipients aren't liable under s847.",
   "video": "11.6"
  }
 ],
 "12": [
  {
   "type": "match",
   "q": "Match each type of director to its description.",
   "pairs": [
    [
     "De jure director",
     "Validly appointed"
    ],
    [
     "De facto director",
     "Acts as a director without valid appointment"
    ],
    [
     "Shadow director",
     "The board is accustomed to act on their directions"
    ],
    [
     "Non-executive director",
     "Board member without a management role"
    ]
   ],
   "why": "Function, not title, decides.",
   "video": "12.1"
  },
  {
   "type": "num",
   "q": "How many days' special notice must be given to the company of a resolution to remove a director under s168?",
   "a": 28,
   "unit": "days",
   "why": "Special notice of 28 days (s312).",
   "video": "12.2"
  },
  {
   "type": "mcq",
   "q": "In Bushell v Faith, the House of Lords held that…",
   "opts": [
    "Directors can't be removed by ordinary resolution",
    "Weighted voting rights on a removal resolution are valid",
    "Directors must be given 3 months' notice",
    "Removal requires a special resolution"
   ],
   "a": 1,
   "why": "Articles can give a director extra votes on their own removal.",
   "video": "12.2"
  },
  {
   "type": "num",
   "q": "What is the maximum period of disqualification, in years, for unfitness under s6 CDDA 1986?",
   "a": 15,
   "unit": "years",
   "why": "2 to 15 years under s6.",
   "video": "12.3"
  },
  {
   "type": "mcq",
   "q": "Under s40 Companies Act 2006, a person dealing with a company in good faith…",
   "opts": [
    "Must check the articles",
    "Can treat the directors' power to bind the company as free of constitutional limits",
    "Is bound by all internal limits",
    "Must get members' approval"
   ],
   "a": 1,
   "why": "Good faith is presumed; the company is bound.",
   "video": "12.4"
  },
  {
   "type": "match",
   "q": "Match each duty to its section.",
   "pairs": [
    [
     "Act within powers",
     "s171"
    ],
    [
     "Promote the success of the company",
     "s172"
    ],
    [
     "Reasonable care, skill and diligence",
     "s174"
    ],
    [
     "Avoid conflicts of interest",
     "s175"
    ],
    [
     "Declare interest in a proposed transaction",
     "s177"
    ]
   ],
   "why": "The general duties are in ss171–177.",
   "video": "12.5"
  },
  {
   "type": "sort",
   "q": "Which duty is breached?",
   "cats": [
    "s174 care and skill",
    "s175 conflicts"
   ],
   "items": [
    [
     "An accountant director ignores obvious signs of fraud",
     0
    ],
    [
     "A director takes a contract the company wanted for himself",
     1
    ],
    [
     "A director signs cheques in blank and goes on holiday",
     0
    ],
    [
     "A director uses confidential company information for his own deal",
     1
    ]
   ],
   "why": "Care and skill versus loyalty.",
   "video": "12.5"
  },
  {
   "type": "num",
   "q": "Kestrel's net assets are £500,000. Above what value, in pounds, does an asset deal with a director become a substantial property transaction? (Take the 10% limit and the £100,000 limit and give the lower.)",
   "a": 50000,
   "unit": "£",
   "why": "10% of £500,000 = £50,000, lower than £100,000; deals over £50,000 need approval.",
   "video": "12.6"
  }
 ],
 "13": [
  {
   "type": "mcq",
   "q": "Which company must have a company secretary?",
   "opts": [
    "Every company",
    "A public company only",
    "A private company only",
    "Only companies with over 50 employees"
   ],
   "a": 1,
   "why": "Private companies need not (s270); a plc must (s271).",
   "video": "13.1"
  },
  {
   "type": "mcq",
   "q": "In Panorama v Fidelis, the company was bound by its secretary's car-hire contracts because…",
   "opts": [
    "The board ratified them",
    "A secretary has apparent authority for administrative contracts",
    "The secretary was a director",
    "The hire firm checked the articles"
   ],
   "a": 1,
   "why": "Secretaries are officers with authority for administrative matters.",
   "video": "13.1"
  },
  {
   "type": "num",
   "q": "How many days' special notice must be given to the company of a resolution to remove an auditor?",
   "a": 28,
   "unit": "days",
   "why": "Special notice of 28 days (s511, s312).",
   "video": "13.2"
  },
  {
   "type": "sort",
   "q": "Right or duty of the auditor?",
   "cats": [
    "Right",
    "Duty"
   ],
   "items": [
    [
     "Access to the books at all times",
     0
    ],
    [
     "Report whether the accounts give a true and fair view",
     1
    ],
    [
     "Attend and be heard at general meetings",
     0
    ],
    [
     "Deposit a statement of circumstances on leaving office",
     1
    ],
    [
     "Require explanations from officers",
     0
    ]
   ],
   "why": "Rights help auditors do the job; duties are what they owe.",
   "video": "13.3"
  },
  {
   "type": "mcq",
   "q": "A public company must hold its AGM…",
   "opts": [
    "Within 3 months of its year end",
    "Within 6 months of its year end",
    "Within 9 months of its year end",
    "Only if the articles require"
   ],
   "a": 1,
   "why": "s336: within six months of the financial year end.",
   "video": "13.4"
  },
  {
   "type": "order",
   "q": "Put the steps in order when members force a general meeting.",
   "items": [
    "Members with 5% request a meeting",
    "Directors must call it within 21 days",
    "Meeting to be held within 28 days of the notice",
    "If not, the members call it themselves",
    "The company pays their reasonable costs"
   ],
   "why": "ss303–305.",
   "video": "13.4"
  },
  {
   "type": "match",
   "q": "Match each decision to the resolution needed.",
   "pairs": [
    [
     "Remove a director",
     "Ordinary, with special notice"
    ],
    [
     "Change the articles",
     "Special"
    ],
    [
     "Appoint a director",
     "Ordinary"
    ],
    [
     "Wind up voluntarily (solvent)",
     "Special"
    ]
   ],
   "why": "Special resolutions for constitutional and capital changes.",
   "video": "13.5"
  },
  {
   "type": "num",
   "q": "How many clear days' notice is needed for a plc's AGM?",
   "a": 21,
   "unit": "days",
   "why": "21 clear days for a plc AGM; 14 for other general meetings (s307).",
   "video": "13.6"
  }
 ],
 "14": [
  {
   "type": "num",
   "q": "What is the minimum debt, in pounds, for a statutory demand that can show a company is unable to pay its debts?",
   "a": 750,
   "unit": "£",
   "why": "s123 IA 1986: £750 unpaid for 3 weeks after a statutory demand.",
   "video": "14.1"
  },
  {
   "type": "mcq",
   "q": "A members' voluntary liquidation requires…",
   "opts": [
    "A court order",
    "A statutory declaration of solvency by the directors",
    "Creditors to appoint the liquidator",
    "An ordinary resolution only"
   ],
   "a": 1,
   "why": "Directors declare debts will be paid in full within 12 months; otherwise it's a CVL.",
   "video": "14.1"
  },
  {
   "type": "order",
   "q": "Put these in the order a liquidator pays them.",
   "items": [
    "Fixed charge holders (from their assets)",
    "Liquidation expenses",
    "Preferential creditors",
    "Floating charge holders",
    "Unsecured creditors",
    "Members"
   ],
   "why": "The prescribed part comes out of floating charge assets for unsecured creditors.",
   "video": "14.2"
  },
  {
   "type": "mcq",
   "q": "The administrator's first objective is to…",
   "opts": [
    "Realise property for secured creditors",
    "Rescue the company as a going concern",
    "Get a better result than a winding up",
    "Pay preferential creditors"
   ],
   "a": 1,
   "why": "The objectives are in strict order (Sch B1 para 3).",
   "video": "14.3"
  },
  {
   "type": "mcq",
   "q": "The defence to wrongful trading is that the director…",
   "opts": [
    "Was not dishonest",
    "Took every step to minimise potential loss to creditors",
    "Was a non-executive",
    "Relied on the auditors"
   ],
   "a": 1,
   "why": "s214(3) IA 1986.",
   "video": "14.4"
  },
  {
   "type": "match",
   "q": "Match each insider dealing offence to its description.",
   "pairs": [
    [
     "Dealing",
     "Buying or selling price-affected securities"
    ],
    [
     "Encouraging",
     "Urging another to deal"
    ],
    [
     "Disclosing",
     "Passing on inside information improperly"
    ],
    [
     "Market abuse",
     "Civil regime enforced by the FCA"
    ]
   ],
   "why": "CJA 1993 s52; UK MAR.",
   "video": "14.5"
  },
  {
   "type": "order",
   "q": "Put the three stages of money laundering in order.",
   "items": [
    "Placement",
    "Layering",
    "Integration"
   ],
   "why": "Cash in, hide the trail, bring it back clean.",
   "video": "14.6"
  },
  {
   "type": "mcq",
   "q": "A company accused under s7 Bribery Act 2010 has a defence if it shows it had…",
   "opts": [
    "No knowledge of the bribe",
    "Adequate procedures designed to prevent bribery",
    "A whistleblowing line only",
    "Board approval of the payment"
   ],
   "a": 1,
   "why": "Strict liability, subject to the adequate procedures defence.",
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
