"""Five original teaching cases. Companies and people are fictional.
Only Case 1 has a published answer; the instructor guide for Cases 2 to 5 is kept off this public site."""
def tab(head, rows, total=()):
    h = '<div class="tablewrap"><table><thead><tr>' + ''.join(f'<th{" class=n" if i else ""}>{x}</th>' for i, x in enumerate(head)) + '</tr></thead><tbody>'
    for r in rows:
        h += f'<tr{" class=total" if r[0] in total else ""}>' + ''.join(f'<td{" class=n" if i else ""}>{x}</td>' for i, x in enumerate(r)) + '</tr>'
    return h + '</tbody></table></div>'

CASES = [
dict(n=1, title='The Fuel Swap', week=3, area='Nonmonetary exchanges, revenue and ethics',
 blurb='Two propane distributors trade gallons to save on trucking. The controller wants to book a sale.',
 facts='''
<p>Coteau Propane of Marshall, Minnesota, and Red River Gas of Fargo, North Dakota, both buy propane wholesale and sell it to farms and homes. Neither one owns the other.</p>
<p>In November 2026 Coteau has a customer to supply near Fargo, and Red River has one near Marshall. To avoid trucking fuel in both directions, they agree to swap. Coteau hands 100,000 gallons to Red River at Marshall. Red River hands 100,000 gallons of the same grade to Coteau at Fargo. No cash passes between them. Coteau pays a carrier $2,000 to move its new fuel from Red River's terminal to a tank it leases in Fargo.</p>
''' + tab(['Coteau\'s figures', 'Per gallon', '100,000 gallons'], [['Cost of the fuel given up', '$0.92', '$92,000'], ['Wholesale market price on the swap date', '$1.15', '$115,000'], ['Price agreed with the Fargo customer', '$1.85', '$185,000']]) + '''
<p>At December 31 the Fargo customer has not yet taken delivery. Coteau's controller, Dana Voss, drafts this entry: sales revenue of $115,000 for the fuel given up, cost of goods sold of $92,000, and inventory of $117,000 for the fuel received plus freight.</p>
<p>Coteau's bank loan requires net income of at least $200,000 for the year. Before the swap is recorded, net income is $189,000. Voss mentions the loan to you and says, "It's a fair-value trade between strangers. Fair value is what the standards want." Ignore income taxes.</p>''',
 q=['Is the swap a contract with a customer under ASC 606? Cite the scope paragraph.',
    'Which guidance applies instead, and at what amount should Coteau record the fuel it receives?',
    'Prepare the journal entries for the swap and the freight.',
    'How would Voss\'s entry change 2026 revenue, net income and inventory? What happens to the loan covenant?',
    'Fuel in Fargo is worth something different to Coteau than fuel in Marshall. Make the best argument for fair value, then answer it.',
    'What should you do about the conversation with Voss?'],
 trail=['<b>ASC 606-10-15</b>, scope. Read the list of contracts that are left out.', '<b>ASC 845-10-30</b>, initial measurement of nonmonetary exchanges. Start with the general rule, then the modifications to it.', '<b>ASC 330-10-30</b>, what goes into the cost of inventory.', 'The <b>AICPA Code of Professional Conduct</b> or the <b>IMA Statement of Ethical Professional Practice</b>, on integrity and objectivity.'],
 answer='''
<p><b>1. Scope.</b> No. ASC 606-10-15-2 excludes nonmonetary exchanges between entities in the same line of business that are made to facilitate sales to customers other than the parties to the exchange. Both companies sell propane, and both made the swap to reach their own customers. There is no revenue.</p>
<p><b>2. Measurement.</b> ASC 845 applies. The general rule is fair value, but ASC 845-10-30-3 uses the recorded amount of the asset given up in certain cases. One is an exchange of a product held for sale for a product to be sold in the same line of business, to facilitate sales to outside customers. That is this swap. The fuel received is recorded at the $92,000 carrying amount of the fuel given up. Freight to bring it to a saleable location is part of inventory cost under ASC 330.</p>
<p><b>3. Entries.</b></p>''' + tab(['Account', 'Debit', 'Credit'], [['Inventory, Fargo', '$92,000', ''], ['&emsp;Inventory, Marshall', '', '$92,000'], ['Inventory, Fargo (freight)', '$2,000', ''], ['&emsp;Cash', '', '$2,000']]) + '''
<p><b>4. Effect of the draft entry.</b> It overstates revenue by $115,000, and net income and inventory by $23,000. Net income would appear as $212,000, which passes the covenant. Recorded correctly it stays at $189,000, which is $11,000 short. When the Fargo customer takes the fuel, Coteau earns the whole gross profit then: $185,000 − $94,000 = $91,000.</p>
<p><b>5. The case for fair value.</b> The best argument is that location matters: the fuel in Fargo can be sold there without the cost of trucking it, so Coteau's cash flows change and the exchange may have commercial substance. But commercial substance is a separate test. This exchange meets the condition on facilitating sales, and meeting any one of the listed conditions is enough. The earnings process is not finished until an outside customer buys the fuel.</p>
<p><b>6. Ethics.</b> The accounting answer is clear, so the covenant cannot be a reason to change it. Explain the guidance to Voss, in writing, with the paragraphs. If Voss insists, take it to the CFO, owner or audit committee. The useful advice is practical: talk to the bank now, before the year-end report, and ask for a waiver or an amendment.</p>'''),

dict(n=2, title='The Online Farm Market', week=5, area='Revenue: principal or agent',
 blurb='A fast-growing food website reports $2.4 million of sales. How much of that is its own?',
 facts='''
<p>Lakeshore Local sells food from small Minnesota farms through its website. Customers pay Lakeshore by card for everything. It has three lines of business.</p>
<ul>
<li><b>Honey and jams.</b> Lakeshore buys these from farms, stores them in its own warehouse, sets the prices and ships them. Unsold jars are its loss.</li>
<li><b>Farm boxes.</b> Each farm lists its own vegetable box, sets the price, packs it and ships it straight to the customer. The website names the farm as the seller. The farm replaces bad boxes. Lakeshore keeps 15% of the price and sends the rest to the farm.</li>
<li><b>Lakeshore Suppers.</b> Lakeshore designs these meal kits and sells them under its own name. A kitchen in Willmar cooks and ships them directly to customers, so Lakeshore never touches them. Lakeshore sets the price, handles complaints and refunds, and must buy at least 1,500 kits a month from the kitchen whether or not they sell.</li>
</ul>''' + tab(['Year to December 31, 2026', 'Honey and jams', 'Farm boxes', 'Suppers', 'Total'], [['Billed to customers', '$420,000', '$1,600,000', '$380,000', '$2,400,000'], ['Paid or owed to farms and kitchen', '$273,000', '$1,360,000', '$266,000', '$1,899,000'], ['Difference', '$147,000', '$240,000', '$114,000', '$501,000']], ('Difference',)) + '''
<p>The founder, Ellis Moen, is raising money. The pitch deck says "$2.4 million in revenue". An investor has asked for statements that follow US GAAP. Moen's view is simple: "Every dollar goes through our account, so every dollar is our revenue."</p>''',
 q=['For each line of business, what is the specified good, and who controls it before it reaches the customer?',
    'Is Lakeshore a principal or an agent in each line? Use the indicators in the standard, and say which matter most.',
    'Prepare the revenue, cost of sales and gross profit section of the income statement. Compare the gross margin percentage with Moen\'s version.',
    'Suppers are never in Lakeshore\'s hands. Why might it still be a principal? What single change in the kitchen contract would most weaken that conclusion?',
    'Does reporting gross or net change net income or cash? Then why might investors care?',
    'Write three sentences Moen could put in the pitch deck that are both accurate and appealing.'],
 trail=['<b>ASC 606-10-55-36 to 55-40</b>, principal versus agent. Find the control principle first, then the indicators.', '<b>ASC 606-10-25-25</b>, what control of a good means.', 'The basis for conclusions in <b>ASU 2016-08</b>, for why the FASB rewrote this guidance.']),

dict(n=3, title='The Trail Mix Decision', week=7, area='Management accounting and ethics',
 blurb='One of three product lines shows a loss. The board is about to vote to drop it.',
 facts='''
<p>Prairie Smoke Foods makes granola, snack bars and trail mix in one plant in Worthington. The board has this report for the year.</p>''' + tab(['In thousands', 'Granola', 'Bars', 'Trail mix', 'Total'], [['Sales', '$1,800.0', '$1,200.0', '$600.0', '$3,600.0'], ['Variable costs', '990.0', '720.0', '408.0', '2,118.0'], ['Fixed costs of the line', '250.0', '180.0', '110.0', '540.0'], ['Plant and head-office costs', '382.5', '255.0', '127.5', '765.0'], ['Operating income (loss)', '$177.5', '$45.0', '($45.5)', '$177.0']], ('Operating income (loss)',)) + '''
<p>You find out the following.</p>
<ul>
<li>The fixed costs of each line would stop if that line were dropped.</li>
<li>Plant and head-office costs are allocated by sales. None of them would go away.</li>
<li>Dropping trail mix would free packing time. The sales manager thinks bars could grow by 10% with no new fixed costs.</li>
<li>Some stores take granola because they can order trail mix with it. The best estimate is that 5% of granola sales would be lost.</li>
</ul>
<p>The vice president for snack bars, Rory Lindahl, would gain the freed capacity. Lindahl asks you to leave the granola point out of your memo because "it's only a guess", and to describe the $127,500 as a cost the company would save.</p>''',
 q=['Restate the report to show each line\'s contribution margin and its contribution after its own fixed costs.',
    'What happens to company operating income if trail mix is dropped and nothing else changes?',
    'Now include the growth in bars and the lost granola sales. What is the total effect?',
    'By what percentage would bar sales have to grow for the company to break even on dropping trail mix, with and without the granola effect?',
    'Which facts outside these numbers should the board weigh? Name at least three, and say how you would find out about each one.',
    'Which IMA standards does Lindahl\'s request put at risk? Write the reply you would send.'],
 trail=['Your cost accounting text on relevant costs and product-line decisions. The <a href="../cost-accounting-ii/">Cost Accounting II course</a> covers both.', 'The <b>IMA Statement of Ethical Professional Practice</b>: principles, standards and how to resolve an issue.']),

dict(n=4, title='The Cloud Migration', week=9, area='Capitalize or expense, and a changing standard',
 blurb='A dealer spends $645,000 moving to a cloud ERP system. The CFO wants all of it on the balance sheet.',
 facts='''
<p>Buffalo Ridge Implement sells farm machinery from six Minnesota stores. In 2026 it replaced its old accounting system with a cloud ERP system. The vendor hosts the software. Buffalo Ridge pays for access and cannot take a copy to run itself.</p>
<p>The system went live, ready for use, on July 1, 2026, and the hosting term began that day. The contract runs for three years and cannot be canceled. Buffalo Ridge can renew once for two more years at the same price, and moving again would be so costly that renewal is reasonably certain. The hosting fee is $120,000 a year.</p>''' + tab(['Cost of the project, all before go-live', 'Amount'], [['Consultant to compare vendors and choose one', '$45,000'], ['Outside firm: configuring the system and building links to the parts system', '$310,000'], ['Payroll of own staff who worked directly on configuration', '$85,000'], ['Testing, including a parallel run', '$50,000'], ['Cleaning up and moving old data by hand', '$60,000'], ['Training store staff', '$40,000'], ['Redesigning how the stores handle parts orders', '$30,000'], ['Share of general head-office overhead', '$25,000'], ['Total', '$645,000']], ('Total',)) + '''
<p>The CFO, Sam Reyes, proposes to capitalize all $645,000 as an intangible asset, amortize it over ten years, and show it with depreciation and amortization, below EBITDA. The bank tests EBITDA every year. The company is private and follows US GAAP as in effect for 2026. It has not adopted any new standard early.</p>''',
 q=['Is this a software license or a service contract? Which facts decide it?',
    'Sort each cost into capitalize or expense, with a reason and a citation.',
    'Over what period is the capitalized amount amortized? Calculate the expense for 2026, including the hosting fee.',
    'Where do these amounts belong on the income statement, balance sheet and cash flow statement? What does that do to EBITDA compared with Reyes\'s plan?',
    'ASU 2025-06 changes the internal-use software guidance for annual periods beginning after December 15, 2027. What does it change, and would it alter your answer for any of these costs?',
    'Take a position: does the new guidance give users better information about spending like this?'],
 trail=['<b>ASC 350-40-15</b>, for when a hosting arrangement includes a license.', '<b>ASC 350-40-25</b>, on costs to expense or capitalize, including training and data conversion.', '<b>ASC 350-40-35</b> and <b>350-40-45</b>, for the amortization period and presentation of hosting arrangements.', '<b>ASU 2025-06</b>, including its basis for conclusions. Read a large firm\'s summary only after you have read the standard.']),

dict(n=5, title='The Broken Hitch', week=11, area='Contingencies, subsequent events, audit and tax',
 blurb='A trailer maker is sued, its insurer refuses to pay, and the facts keep changing until the statements go out.',
 facts='''
<p>Big Stone Trailers, a private company in Ortonville, has a December 31 year-end. In August 2026 a hitch it made broke and injured a driver, who sued. The statements for 2026 are due to be available to be issued on March 15, 2027.</p>''' + '''<div class="tablewrap"><table><thead><tr><th>Date</th><th>What happens</th></tr></thead><tbody>
<tr><td style="white-space:nowrap">January 20, 2027</td><td>The company's lawyer says a loss is probable, somewhere between $400,000 and $900,000. No amount in that range is more likely than another.</td></tr>
<tr><td style="white-space:nowrap">January 25</td><td>Big Stone's policy covers up to $1,000,000 above a $100,000 deductible. The insurer says the hitch was altered after it was sold and refuses to pay. Big Stone sues the insurer.</td></tr>
<tr><td style="white-space:nowrap">February 26</td><td>Big Stone settles with the driver for $620,000, to be paid in April 2027.</td></tr>
<tr><td style="white-space:nowrap">March 5</td><td>A fire destroys a storage building with a carrying amount of $250,000. It was not insured.</td></tr></tbody></table></div>
<p>The owner, Pat Engebretson, says the lawsuit is "a 2027 problem. We hadn't agreed to anything at year-end." Engebretson also wants to show only the $100,000 deductible as a loss, because "the insurance will come through in the end." The federal tax rate is 21%. Ignore state tax.</p>''',
 q=['If the statements had been finished on January 31, what would Big Stone have recorded and disclosed for the lawsuit?',
    'What should the statements issued on March 15 show for the lawsuit? Prepare the journal entry, before tax.',
    'Can Big Stone record an insurance recovery? What would change your answer, and how would you present it?',
    'How should the fire be treated, and why is it different from the settlement?',
    'For tax, a payment for an injury is generally deductible when it is paid. What deferred tax effect does the settlement have at December 31, 2026?',
    'You are the auditor. What evidence do you need about the lawsuit, from whom, and up to what date? What would you do if Engebretson refused to adjust?'],
 trail=['<b>ASC 450-20-25</b> and <b>450-20-30</b>, for when to accrue a loss and how much.', '<b>ASC 855-10-25</b> and <b>855-10-55</b>, for the two types of subsequent event, with examples.', '<b>ASC 410-30-35</b>, often applied by analogy to claims against insurers, and <b>ASC 210-20</b> on offsetting.', '<b>ASC 740-10-25</b>, for temporary differences.', 'AICPA auditing standards <b>AU-C 501</b> and <b>AU-C 560</b>, on litigation and subsequent events.']),
]
