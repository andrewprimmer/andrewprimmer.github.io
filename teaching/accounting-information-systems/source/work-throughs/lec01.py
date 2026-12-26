from wt_kit import *

deck('1A', 'Three orders, one decision', '1.1, 1.2', 'Turn raw sales orders into information, and name the six parts of the system that did it.')
cover('Data in. *Decision* out.', 'What an accounting information system really does.', [('MONDAY', '3 orders'), ('TUESDAY', '1 decision')], '''Hi everyone, and welcome to the first work-through for ACCT 360, Accounting Information Systems. I'm Andrew Primmer.

These videos do one thing. We take one example, and we work it from start to finish, together. You'll need a pen and some paper.

Every example follows the same company: Kestrel Cycles, a made-up bike wholesaler in Minneapolis. It buys bikes, helmets and locks from suppliers and sells them to bike shops. You can also run Kestrel yourself, in the Ledgerline simulator on the course page.

Today we take three ordinary sales orders and turn them into a decision. This goes with microteaches 1.1 and 1.2.''')
plan('Three moves. *Raw to ready.*', [('Collect', 'Three orders, just as they arrive.', 'Microteach 1.1'), ('Process', 'Sort, price and add up.', 'Microteach 1.1'), ('Name it', 'Find the six components at work.', 'Microteach 1.2')], '''Here's the plan. Three moves.

First, collect. We look at the raw data, exactly as it lands on a desk.

Second, process. We price the orders and add them up, so that somebody can use them.

Third, name it. We look back and spot the six components of the information system that did the work.

And when you see "pause and try", please do stop the video and have a go. It's the most useful minute of the whole thing.''')
tab('Step 1 · Collect', 'The raw data: *true, but useless*', 'llr', '''Order|What the customer said|Units
1|Summit Cycles, Duluth: Ridgeline Trail Bike|10
2|River City Bikes, St. Paul: Summit Helmet|40
3|Lakeside Sports, Madison: Volt E-Bike|4''', '''Step one, collect. Three orders come in on Monday morning.

Summit Cycles wants 10 trail bikes. River City Bikes wants 40 helmets. Lakeside Sports wants 4 e-bikes.

This is data. Every line is a true fact. But look at it for a second and ask yourself: was it a good day? Which product matters most? Should we reorder anything? You can't tell. The facts are there, but they don't answer a question yet.

That's the difference between data and information. Information is data that has been processed so that it helps somebody decide something.''', 'Was it a good day? *You can’t tell yet.*')
tab('Step 2 · Process', 'Price it, then add it up', 'lrrr', '''Product|Units|Price|Sales
Ridgeline Trail Bike|10|$799|?$7,990
Summit Helmet|40|$59|?$2,360
Volt E-Bike|4|$2,399|?$9,596
=Total||| ?$19,946''', '''Step two, process. The system already knows the prices, because they sit in its price list. So multiply units by price for each line, and then add them up. Pause the video and try it now.

[Pause, then click to reveal each answer.]

10 trail bikes at $799 is $7,990. 40 helmets at $59 is $2,360. And 4 e-bikes at $2,399 is $9,596.

The total is $19,946.

Now look at what's changed. We sold 10 trail bikes and only 4 e-bikes, but the e-bikes brought in more money. You couldn't see that in the raw orders. 4 items out of 54 made nearly half of Monday's sales.''', 'Only 4 e-bikes, but *48% of the day’s sales*.', pause=True)
vs('What changed?', 'Now somebody can *decide*', ('DATA', '4 e-bikes', 'A fact. True, but it doesn’t answer a question.'), ('INFORMATION', '48% of sales', 'The purchasing manager checks e-bike stock *today*: 12 on hand, 4 just sold, 8 left.'), '''So here's the same fact twice.

On the left, 4 e-bikes. That's data.

On the right, e-bikes are 48 percent of Monday's sales. That's information, because now a particular person can do something with it. Priya, the buyer, checks the stock. There were 12 e-bikes on hand, 4 have just been sold, so 8 are left. At this rate they'll be gone in two more days like Monday. She can order more now.

Notice there's always a person and a decision. If you can't name both, you've probably still got data.''')
sort('Step 3 · Name it', 'Find the *six components*', [('1', 'Dana, who takes the orders', 'PEOPLE', 'Whoever uses the system.'), ('2', '“Check the price list, then total the order”', 'PROCEDURES', 'The steps people follow.'), ('3', 'Units, customers and prices', 'DATA', 'The facts being processed.'), ('4', 'Ledgerline, the ERP program', 'SOFTWARE', 'It does the multiplying.'), ('5', 'Laptops, servers and the network', 'IT', 'What the software runs on.'), ('6', 'Dana can’t change a price herself', 'CONTROLS', 'Keeps the result reliable.')], '''Step three. Every accounting information system has six components: people, procedures, data, software, IT infrastructure, and internal controls. All six were at work on Monday. For each line here, which component is it? Pause and try.

[Pause, then click to reveal each answer.]

Dana takes the orders. She's the people.

Checking the price list and then totaling the order: that's a procedure.

The units, customers and prices are the data.

Ledgerline is the software. It did the multiplying.

The laptops, the servers and the network are the IT infrastructure that the software runs on.

And the last one. Dana can't change a price herself. That's an internal control. It's the one people forget, and it's the reason we can trust the $19,946.''')
quiz([('“Helmet sales are down 15% on last month.” Data or information?', 'Information. It’s been processed, and a buyer can act on it.'), ('The internet goes down and no orders can be entered. Which component failed?', 'IT infrastructure.'), ('Two clerks price the same order differently. Which component is the likely problem?', 'Procedures. There’s no single set of steps. (Controls is a good answer too.)')], '''Your turn. Three quick questions. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Helmet sales are down 15 percent on last month. That's information. Somebody compared two months, and now the buyer knows to order fewer.

Question two. The internet goes down. That's the IT infrastructure.

Question three. Two clerks price the same order differently. The likely problem is procedures, because nobody has agreed the steps. If you said controls, that's a good answer too, because a price check would have caught it.

If you missed one, go back to microteach 1.2.''')
recap('That’s 1A', ['Data is a fact.', 'Information decides.', 'Six parts do it.'], '1B · Follow one bike', '''That's it for the first one.

Data is a fact. Information is data that somebody has processed so that somebody else can decide. And it takes six components to do it: people, procedures, data, software, IT and controls.

Next time, we follow one trail bike through the whole company, and find out which transaction cycle is looking after it at each step.

See you then.''')

deck('1B', 'Follow one bike', '1.3, 1.4', 'Track one bike through the value chain and the five transaction cycles, and work out what it earned.')
cover('Follow *one bike*', 'The value chain and the five transaction cycles.', [('BOUGHT FOR', '$420'), ('SOLD FOR', '$799')], '''Welcome back. This is work-through 1B.

Kestrel Cycles buys a trail bike for $420 and sells it to a shop for $799. That sounds like an easy $379. Today we follow that one bike through the whole company, and see who touched it, which part of the accounting system recorded it, and what was really left at the end.

This goes with microteaches 1.3 and 1.4.''')
plan('Follow it, sort it, *cost it*', [('Follow', 'The bike’s path through the value chain.', 'Microteach 1.3'), ('Sort', 'Each event into one of five cycles.', 'Microteach 1.4'), ('Cost', 'What did the bike really earn?', 'Microteach 1.3')], '''Three moves today.

First, we follow the bike through the primary activities of the value chain.

Second, we sort every event into one of the five transaction cycles.

Third, we cost it. We work out what the bike really earned once everybody who touched it has been paid.''')
chain('Step 1 · Follow', 'The bike’s *journey*', [('Inbound logistics', 'Arrives', 'Truck from Milwaukee. Counted and shelved.'), ('Operations', 'Prepared', 'Checked and boxed for the shop.'), ('Outbound logistics', 'Leaves', 'Picked, packed and shipped to Duluth.'), ('Marketing and sales', 'Sold', 'Summit Cycles ordered it from the rep.'), ('Service', 'Looked after', 'A warranty claim on the brakes.')], '''Step one. Here's the value chain. It splits a business into five primary activities, and each one should make the product worth more.

The bike arrives from the supplier in Milwaukee. That's inbound logistics. It gets checked and boxed: operations. It's shipped to a shop in Duluth: outbound logistics. It was sold by the sales rep: marketing and sales. And three months later there's a small warranty claim on the brakes. That's service.

Now, the accounting system isn't in this row, and that's the point. It supports all five. It's what lets the warehouse know a truck is coming and lets the sales rep promise a delivery date.''', 'The accounting system sits underneath, *supporting all five*.')
sort('Step 2 · Sort', 'Which *cycle* is it?', [('1', 'Buy the bike from Apex Frame Works', 'EXPENDITURE', 'Goods in, cash out.'), ('2', 'Pay Sam, who checks and boxes it', 'HR + PAYROLL', 'Labor in, cash out.'), ('3', 'Fit the pedals and the bell', 'PRODUCTION', 'Turns parts and labor into finished goods.'), ('4', 'Invoice Summit Cycles for $799', 'REVENUE', 'Goods out, cash in.'), ('5', 'Pull it all into the month’s results', 'GENERAL LEDGER', 'Where every other cycle ends up.')], '''Step two. There are five transaction cycles: revenue, expenditure, production, human resources and payroll, and the general ledger and reporting cycle. Here are five things that happened to our bike. Put each one in a cycle. Pause and try it.

[Pause, then click to reveal each answer.]

Buying the bike is the expenditure cycle. Goods come in and cash goes out.

Paying Sam in the warehouse is the HR and payroll cycle.

Fitting the pedals and the bell is production. Kestrel is a wholesaler, so its production cycle is tiny. For a manufacturer it would be huge.

Invoicing Summit Cycles is the revenue cycle. Goods go out and cash comes in.

And pulling it all into the month's results is the general ledger and reporting cycle. The other four all feed into this one.''')
tab('Step 3 · Cost', 'What did it *really* earn?', 'llr', '''Item|Cycle that recorded it|Amount
Sale to Summit Cycles|Revenue|$799
Cost of the bike|Expenditure|− $420
Pedals and bell|Expenditure|− $18
Warehouse time, 1 hour|HR and payroll|− $25
Freight to Duluth|Expenditure|− $46
=Left over||?$290''', '''Step three. What did the bike really earn? Start with $799, and take off everything it cost to get it to the shop. The bike itself, $420. Pedals and a bell, $18. An hour of warehouse time, $25. And freight to Duluth, $46. Pause and work out what's left.

[Pause, then click to reveal the answer.]

$799 less $509 of costs leaves $290.

So the $379 we started with was really $290. And look at the middle column. That one answer needed three different cycles to record their part correctly. If payroll never sends the warehouse hours, the profit looks too high, and nobody would know. The cycles only work if they share their data.''', 'One number. *Three cycles* had to get it right.', pause=True)
vs('Why it matters', 'When a cycle *forgets*', ('FREIGHT NOT RECORDED', '$336', 'The bike looks $46 better than it is. Do that on 1,000 bikes and profit is $46,000 too high.'), ('FREIGHT RECORDED', '$290', 'The manager sees freight eating 6% of the price, and starts shipping full trucks.'), '''Let's see what happens when one cycle forgets something.

On the left, nobody recorded the freight. The bike seems to earn $336. That's $46 too high. It's only one bike, but Kestrel sells thousands. Over 1,000 bikes, profit would be $46,000 too high.

On the right, freight is recorded. The manager can see that shipping takes about 6 percent of the selling price, and decides to fill the trucks before they leave.

That's how an information system adds value. It doesn't touch the bike. It helps somebody run the part of the business that does.''')
quiz([('Kestrel receives $7,990 from Summit Cycles. Which cycle?', 'Revenue. Collecting cash is its last step.'), ('Kestrel hires a second warehouse worker. Which cycle?', 'HR and payroll.'), ('Freight rises to $60 a bike. What’s left over now?', '$276. It was $290, and freight went up by $14.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Receiving cash from a customer is the revenue cycle. It isn't finished when we send the invoice. It's finished when we're paid.

Question two. Hiring is the HR and payroll cycle, which starts long before anybody gets a paycheck.

Question three. Freight goes from $46 to $60. That's $14 more, so what's left falls from $290 to $276.

If the cycles are still a bit of a blur, rewatch microteach 1.4. We'll be using them all semester.''')
recap('That’s 1B', ['One bike.', 'Five cycles.', 'One true profit.'], '1C · Same sale, five readers', '''That's 1B.

One bike went through five activities and five cycles, and it took all of them to work out that it earned $290.

Next time we take one sale and ask who's reading about it. It turns out that the credit manager, the warehouse and the tax authority all want something different from the same data.

See you then.''')

deck('1C', 'Same sale, five readers', '1.5, 1.6', 'Take one sale and build the report each user of the system needs from it.')
cover('Same sale. *Five readers.*', 'Who relies on the accounting information system?', [('ONE SALE', '$7,990'), ('READERS', '5')], '''Welcome to work-through 1C, the last one for lecture one.

Kestrel Cycles has sold 10 trail bikes to Summit Cycles in Duluth, for $7,990. That's one sale. But at least five different people need to know about it, and no two of them want to know the same thing.

Today we take that one sale and give each of them what they need. This goes with microteaches 1.5 and 1.6.''')
plan('Who, what, *how good?*', [('Who', 'Inside or outside the company?', 'Microteach 1.5'), ('What', 'Pick the facts each reader needs.', 'Microteach 1.5'), ('How good', 'Build one useful report.', 'Microteach 1.6')], '''Three moves.

First, who. We split the readers into people inside the company and people outside it.

Second, what. We pick the facts that each of them needs, and leave out the ones they don't.

Third, how good. We build one of those reports properly, and check that it's really useful. That's where your accounting skills come in.''')
tab('The data', 'Everything the system knows about *one sale*', 'llll', '''Field|Value|Field|Value
Customer|Summit Cycles|Order date|November 3
Item|10 Ridgeline Trail Bikes|Due date|December 3
Price|$799 each|Stock after the sale|30 bikes
Cost|$420 each|Customer owed before|$12,500
Sales tax|$0, for resale|Credit limit|$40,000''', '''Here's everything the system knows about this sale. The customer, the item, the price and the cost. When it's due. How many bikes are left in the warehouse. What the customer already owed us, and the most we'll let them owe.

It was entered once, by one person. Everybody else in this video is just reading it. That's one of the big ideas of this whole course: enter it once, use it many times.''', 'Entered *once*. Read many times.')
sort('Step 1 · Who', 'Inside or *outside*?', [('1', 'Marcus, the credit manager', 'INSIDE', 'Decides whether to let them buy on credit.'), ('2', 'Sam, in the warehouse', 'INSIDE', 'Needs to know what to pick, and when.'), ('3', 'The bank that lends to Kestrel', 'OUTSIDE', 'Wants to know if the loan is safe.'), ('4', 'The Minnesota Department of Revenue', 'OUTSIDE', 'Checks why no sales tax was charged.'), ('5', 'Priya, the buyer', 'INSIDE', 'Decides when to order more bikes.')], '''Step one. Is each reader inside the company or outside it? Pause and try.

[Pause, then click to reveal each answer.]

Marcus, the credit manager, is inside. So is Sam in the warehouse.

The bank is outside. It lends Kestrel money and wants to know whether it'll get it back.

The Department of Revenue is outside too. It wants to know why there's no sales tax on this sale. The answer is that Summit is buying the bikes to resell them, so Kestrel needs to keep Summit's exemption certificate on file.

And Priya, the buyer, is inside.

There's a difference that matters. Inside users can have whatever report helps them. Outside users mostly get reports that follow set rules, such as GAAP or the tax code.''')
tab('Step 2 · What', 'Give each reader *one line*', 'lll', '''Reader|The question they’re asking|What they need
Marcus, credit|Will this customer owe too much?|?Owes $12,500 + $7,990 = *$20,490*, against a $40,000 limit
Sam, warehouse|What do I pick?|?*10 trail bikes*, ship to Duluth
Priya, buyer|Do I need to reorder?|?*30 bikes left*, after this sale
Sales manager|Did we make money?|?Margin *$3,790*, or 47%''', '''Step two. Each of these four people has one question. Go back to the data in your head, or rewind for a second, and write one line that answers each one. Pause and try.

[Pause, then click to reveal each answer.]

Marcus wants to know whether the customer will owe too much. They owed $12,500, and this adds $7,990. That's $20,490, against a limit of $40,000. No problem.

Sam only needs to know what to pick: 10 trail bikes, for Duluth. He doesn't need the price, and he certainly doesn't need the cost.

Priya wants to know what's left. 30 bikes.

And the sales manager wants to know if we made money. Sales of $7,990 less a cost of $4,200 is a margin of $3,790. Divide by $7,990 and that's 47 percent.

One sale, four different reports, and not one of them needed the whole record.''', pause=True)
two('Step 3 · How good', 'Which report would you *send*?', ('Report A', 'lr', '''Item|Value
SO 1000043 / C-1001|7990.00
SO 1000044 / C-1003|9192.00
SO 1000045 / C-1004|2360.00
SO 1000046 / C-1002|5745.00
Printed|Nov 24'''), ('Report B', 'lrr', '''Customer|Sales|Margin
Lakeside Sports|$9,192|47%
Summit Cycles|$7,990|47%
River City Bikes|$5,745|47%
Prairie Pedal Co.|$2,360|53%
=Week to Nov 6|$25,287|48%'''), '''Step three. How good is it? Here are two reports on the same week of sales. Both are correct. Which one would you send to the sales manager, and why? Pause and think of three reasons.

[Pause.]

Report B. First, it's understandable. It uses customer names, not codes. Second, it's relevant. It shows the margin, which is what a sales manager is managing. Third, it's timely. Report A was printed on November 24, nearly three weeks after the week it describes. By then nobody can do anything about it.

And here's why this course matters for you. The computer will happily print report A. It takes somebody who understands both the system and the business to ask for report B. That's the job.''', 'Both are accurate. Only B is *relevant, timely and understandable*.', pause=True)
quiz([('A supplier wants to know whether Kestrel can pay its bills. Inside or outside?', 'Outside. It would look at Kestrel’s financial statements.'), ('Should Sam in the warehouse see the cost of each bike?', 'No. He doesn’t need it to pick the order, so don’t give him access.'), ('A report is accurate but arrives a month late. What’s it missing?', 'Timeliness. It’s too late to change the decision.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. A supplier is an outside user. It would normally look at the financial statements, or ask a credit agency.

Question two. Should Sam see the cost? No. He doesn't need it to do his job, so the system shouldn't show it. We'll come back to that idea, called least privilege, in lecture twelve.

Question three. It's missing timeliness. Accurate and late can be worse than roughly right and on time.

If you missed one, rewatch microteach 1.5.''')
recap('That’s lecture one', ['Enter it once.', 'Read it many ways.', 'You pick the report.'], 'Lecture 2 · Documenting processes', '''And that's lecture one done.

One sale was entered once, and read in five different ways. The system stores the facts. People like you decide what each reader should get.

Next time, we stop describing how a business works and start drawing it. We'll take Kestrel's order process and turn it into a diagram on one page.

See you then.''')
