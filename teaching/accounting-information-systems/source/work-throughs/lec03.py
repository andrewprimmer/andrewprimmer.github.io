from wt_kit import *

deck('3A', 'One address, three copies', '3.1, 3.2, 3.4', 'Split one messy spreadsheet into linked tables, so each fact is stored once.')
cover('One address. *Three copies.*', 'From a spreadsheet to a database.', [('ROW 1', 'Duluth'), ('ROW 4', 'Hermantown')], '''Welcome to lecture three. This is work-through 3A.

Before Kestrel Cycles had an ERP, it kept its sales in a spreadsheet. One row for every item sold, with everything on it: the invoice, the customer, the city, the product, the price. It worked fine, until a customer moved.

Today we take that spreadsheet apart and rebuild it as a proper database. That's called normalization. It goes with microteaches 3.1, 3.2 and 3.4.''')
plan('Break it, split it, *link it*', [('Break', 'See how the spreadsheet fails.', 'Microteach 3.1'), ('Split', 'One table for each kind of thing.', 'Microteach 3.4'), ('Link', 'Use keys to join them up again.', 'Microteach 3.2')], '''Three moves.

First, break it. We make one small change to the spreadsheet and watch it go wrong.

Second, split it. We give each kind of thing its own table.

Third, link it. We use keys to put the pieces back together whenever we need them.''')
tab('Step 1 · Break', 'The *spreadsheet*', 'llllrr', '''Invoice|Customer|City|Product|Qty|Price
312|Summit Cycles|Duluth|Ridgeline Trail Bike|10|$799
312|Summit Cycles|Duluth|Summit Helmet|20|$59
313|Lakeside Sports|Madison|Volt E-Bike|4|$2,399
314|Summit Cycles|Duluth|Fortress U-Lock|30|$39''', '''Here it is. Four rows, three invoices, two customers.

Now, Summit Cycles moves from Duluth to Hermantown. How many cells do you have to change? Three. Miss one, and the company is in two cities at once. That's an update anomaly.

Two more problems. Priya signs up a new customer who hasn't bought anything yet. Where do you put them? There's no invoice, so there's no row. That's an insert anomaly.

And suppose invoice 313 is canceled and you delete the row. You've just lost the only record that Lakeside Sports is in Madison. That's a delete anomaly.

One fact, stored in several places, or stored in the wrong place. That's the root of all three.''', 'Summit moves to Hermantown. *How many cells change?*')
sort('Step 1 · Break', 'Which *anomaly*?', [('1', 'One of Summit’s rows still says Duluth', 'UPDATE', 'The same fact in three places.'), ('2', 'We can’t add a product nobody’s bought', 'INSERT', 'No invoice, so no row.'), ('3', 'Deleting invoice 314 loses the U-Lock’s price', 'DELETE', 'The only copy went with it.')], '''Let's make sure you've got the three names. Which anomaly is each of these? Pause and try.

[Pause, then click to reveal each answer.]

One of Summit's rows still says Duluth. That's the update anomaly.

We can't add a new product until somebody buys it. Insert.

And deleting invoice 314 also deletes the only record of what a U-Lock costs. Delete.

You don't need to memorize the names for their own sake. They're a checklist. When you look at any spreadsheet, ask: what happens if I change something, add something, or delete something?''')
grid('Step 2 · Split', 'One table for each *kind of thing*', [('TABLE 1', 'Customers', 'Customer no., name, city. *Two* rows.'), ('TABLE 2', 'Products', 'Product no., name, price. *Four* rows.'), ('TABLE 3', 'Invoices', 'Invoice no., customer no. *Three* rows.'), ('TABLE 4', 'Invoice lines', 'Invoice no., product no., quantity. *Four* rows.')], '''Step two, split. The rule is simple. Every fact should live in one place, with the thing that it's about.

A city is a fact about a customer. So it goes in a customers table, once for each customer. Two rows.

A price is a fact about a product. Products table. Four rows.

Which customer an invoice belongs to is a fact about the invoice. Three rows.

And how many helmets were on invoice 312 is a fact about that line of that invoice. So it needs a table of its own, invoice lines, with four rows.

There's a saying that helps: every column should depend on the key, the whole key, and nothing but the key. When that's true, you've reached third normal form.''', 'Every column depends on *the key, the whole key, and nothing but the key*.')
two('Step 3 · Link', 'Keys *join them up* again', ('Customers', 'lll', '''Customer no.|Name|City
C-1001|Summit Cycles|Hermantown
C-1003|Lakeside Sports|Madison'''), ('Invoices', 'll', '''Invoice no.|Customer no.
312|C-1001
313|C-1003
314|C-1001'''), '''Step three, link. Each table has a primary key, a value that's different on every row. For customers it's the customer number. For invoices it's the invoice number.

Then the invoices table also carries the customer number. In that table it isn't the primary key. It's a foreign key: it points at a row in somebody else's table.

Now try this. Where should we send invoice 314? Pause and follow it.

[Pause.]

Invoice 314 has customer number C-1001. Look that up in customers: Summit Cycles, Hermantown. We changed the city once, and every invoice now shows the right one.

And here's the safety rule. The database won't let you create an invoice for customer C-9999, because there's no such customer to point at. That's referential integrity. For an accountant, it means no sales to customers who don't exist.''', 'Changed in *one* cell. Right on every invoice.', pause=True)
tab('Check it', 'Can we rebuild *invoice 312*?', 'llrrr', '''Invoice 312|Product (looked up)|Qty|Price (looked up)|Line total
Line 1|Ridgeline Trail Bike|10|$799|?$7,990
Line 2|Summit Helmet|20|$59|?$1,180
=Bill to|Summit Cycles, Hermantown|||?$9,170''', '''Last check. We've scattered one invoice over four tables. Can we still print it? Pause and work out the total for invoice 312.

[Pause, then click to reveal each answer.]

The lines table tells us 10 of one product and 20 of another. The products table gives us the names and prices. 10 at $799 is $7,990. 20 at $59 is $1,180. The invoice table points to the customer, and the customers table gives us the address. The total is $9,170.

Nothing was lost. The database does this joining in a fraction of a second, every time you open an invoice.

One practical point. Real systems also save the price on the invoice line at the moment of sale. If the helmet goes up to $65 next year, invoice 312 must still say $59. The price list says what it costs now. The line says what the customer agreed to pay.''', pause=True)
quiz([('What’s the primary key of the invoice lines table?', 'Invoice no. + product no. together. Neither is unique alone.'), ('Customer no. appears in the invoices table. What’s it called there?', 'A foreign key.'), ('Kestrel wants to store each customer’s credit limit. Which table?', 'Customers. It’s a fact about the customer.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Invoice 312 appears twice in the lines table, so the invoice number alone isn't unique. You need the invoice number and the product number together.

Question two. It's a foreign key.

Question three. A credit limit is a fact about a customer, so it goes in the customers table, once.

If you missed one, rewatch microteach 3.2 for keys, or 3.4 for normalization.''')
recap('That’s 3A', ['One fact.', 'One place.', 'Keys do the rest.'], '3B · From events to tables', '''That's 3A.

Store each fact once, in the table for the thing it's about, and let the keys put it all back together.

But how do you know which tables you need before you've got a messy spreadsheet to fix? There's a method for that, designed by an accountant. Next time: resources, events and agents.

See you then.''')

deck('3B', 'From events to tables', '3.2, 3.3', 'Use the REA model to design the tables for the purchasing process from scratch.')
cover('What *happened?*', 'Designing a database with the REA model.', [('RESOURCES', 'What?'), ('EVENTS', 'What happened?'), ('AGENTS', 'Who?')], '''Welcome back. This is work-through 3B.

Last time we fixed a bad table. Today we design good ones from nothing.

We use the REA model: resources, events, agents. It was created by an accountant, William McCarthy, in 1982, and its idea is simple. Don't start with debits and credits. Start with what happened.

We'll do Kestrel's purchasing process. This goes with microteach 3.3.''')
plan('Events first, *then the rest*', [('Events', 'What happened?', 'Microteach 3.3'), ('Around it', 'What was involved, and who?', 'Microteach 3.3'), ('Tables', 'Turn the picture into tables.', 'Microteach 3.2')], '''Three moves.

First, find the events. Not documents, and not journal entries. Events, things that happened.

Second, for each event, find the resource that was involved and the agents who took part.

Third, turn the picture into database tables.''')
sort('Step 1 · Events', 'Resource, event or *agent*?', [('1', 'Trail bikes arrive at the dock', 'EVENT', 'Something happened.'), ('2', 'The trail bikes', 'RESOURCE', 'A thing of value.'), ('3', 'Apex Frame Works', 'AGENT', 'Outside: the supplier.'), ('4', 'Sam, who counts them in', 'AGENT', 'Inside: an employee.'), ('5', 'Kestrel pays the invoice', 'EVENT', 'Something happened.'), ('6', 'The bank account', 'RESOURCE', 'Cash is a thing of value too.')], '''Step one. Here's what goes on when Kestrel buys bikes. Label each one: resource, event or agent. Pause and try.

[Pause, then click to reveal each answer.]

Bikes arriving is an event. The bikes themselves are a resource. Apex Frame Works, the supplier, is an agent from outside. Sam, who counts them in, is an agent from inside.

Paying the invoice is an event. And the bank account is a resource, because cash has value.

You'll notice what isn't here: accounts payable. In REA, accounts payable isn't a thing. It's a calculation: everything we've received, less everything we've paid for. We'll do that sum in a minute.''')
dia('Step 2 · Around it', 'Two events. *Give and take.*', 440, [lab(250, 22, 'RESOURCES', 24), lab(790, 22, 'EVENTS', 24), lab(1330, 22, 'AGENTS', 24),
    box(250, 130, 260, 100, 'Inventory'), box(790, 130, 280, 100, 'Receive goods', 'proc'), box(250, 330, 260, 100, 'Cash'), box(790, 330, 280, 100, 'Pay supplier', 'proc'),
    box(1330, 85, 260, 70, 'Sam (warehouse)', s=24), box(1330, 230, 260, 70, 'Supplier', s=24), box(1330, 375, 260, 70, 'Tom (treasurer)', s=24),
    show(arr((645, 130), (385, 130), t='comes in', at=(515, 105))), show(arr((385, 330), (645, 330), t='goes out', at=(515, 305))),
    show(arr((790, 184), (790, 276), t='pays for', at=(855, 230))), show(arr((934, 118), (1195, 88)) + arr((934, 145), (1195, 215)) + arr((934, 315), (1195, 245)) + arr((934, 342), (1195, 372)))],
    'REA diagram for purchasing. Receive goods increases inventory and involves the warehouse lead and the supplier. Pay supplier reduces cash and involves the supplier and the treasurer. The two events are linked.', '''Step two. Put the events in the middle, the resources on the left, and the agents on the right. Then connect them. Pause and draw the lines yourself.

[Pause, then click to reveal the arrows.]

Receiving goods makes inventory go up. Paying the supplier makes cash go down.

The two events are linked, because one is the reason for the other. In REA that's called duality: you give something to get something. Every time you find one half, look for the other. Goods received and never paid for is a debt. Money paid and nothing received is a problem.

And each event has two agents, one from outside and one from inside. Different inside agents, too: Sam receives the goods and Tom pays. You can see the segregation of duties right there in the picture.''', pause=True)
tab('Step 3 · Tables', 'One *table* for each box', 'lll', '''Table|Primary key|Foreign keys
Inventory|Product no.|None
Suppliers|Supplier no.|None
Employees|Employee no.|None
Goods receipts|?Receipt no.|?Supplier no., employee no.
Payments|?Payment no.|?Supplier no., employee no., bank account no.
Receipt lines|?Receipt no. + product no.|?The same two. Each one points to its own table.''', '''Step three. Every box becomes a table. The resources and agents are easy: inventory, suppliers, employees. Each has its own number.

The events are where the foreign keys go, because an event points at everything that took part in it. Pause, and fill in the keys for the last three.

[Pause, then click to reveal each answer.]

Goods receipts: the key is the receipt number, and it points to a supplier and an employee.

Payments: the key is the payment number, and it points to a supplier, an employee, and the bank account the money left. The bank accounts get a small table too.

And why is there a receipt lines table? Because one receipt can hold many products, and one product can come in on many receipts. That's a many-to-many relationship, and it always needs a table of its own in the middle.''', 'Many-to-many? It needs a *table in the middle*.', pause=True)
tab('Use it', 'Where’s *accounts payable*?', 'llrr', '''Event|Date|Goods in|Cash out
Receipt 409: 180 helmets at $28|Nov 2|$5,040|
Receipt 410: 200 U-locks at $18|Nov 4|$3,600|
Payment 151: Velo Components|Nov 11||$3,600
=Totals||?$8,640|?$3,600''', '''Now let's use it. I said that accounts payable is a calculation. Here are two receipts and one payment. What does Kestrel owe? Pause and work it out.

[Pause, then click to reveal the totals.]

Goods in, $8,640. Cash out, $3,600. The difference is $5,040, and that's accounts payable. It's exactly receipt 409, the helmets, which nobody's paid for yet.

Nobody posted a journal entry to get that number. The events were recorded once, and the balance fell out of them. Many modern ERPs, SAP S/4HANA for one, have moved toward this idea: keep the detailed events, and work out the totals when somebody asks.''', 'Owed: $8,640 − $3,600 = *$5,040*. No journal entry needed.', pause=True)
quiz([('Kestrel hires a cleaner. Is the cleaner a resource, event or agent?', 'An agent. An inside one.'), ('One payment can cover many receipts, and one receipt can be paid in installments. What do you need?', 'A table in the middle, linking payments to receipts.'), ('You find a payment with no goods receipt. What does duality tell you?', 'Half is missing. A deposit, a service, or possibly fraud. Look into it.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. People are agents, so the cleaner is an agent, inside the company.

Question two. That's many-to-many again. You need a table in the middle that says which payment paid for which receipt, and how much of it.

Question three. We gave something and there's no sign that we got anything. It might be a deposit, or a service like cleaning that nobody counts in at the dock. Or it might be a payment to a supplier who doesn't exist. REA has just handed you an audit test.

If you missed one, rewatch microteach 3.3.''')
recap('That’s 3B', ['Start with events.', 'Then what and who.', 'Balances fall out.'], '3C · Ask the database', '''That's 3B.

Start with what happened, then add what was involved and who took part. Get that right and the balances fall out by themselves.

Next time we ask the database some questions. In about ten lines of SQL, we'll find a supplier who got paid twice.

See you then.''')

deck('3C', 'Ask the database', '3.5, 3.6', 'Write three SQL queries, predict what each one returns, and find a double payment.')
cover('Ask the *database*', 'SQL for accountants.', [('PAYMENTS', '8 rows'), ('PAID TWICE', '1')], '''Welcome to work-through 3C, the last one for lecture three.

You've got a table of payments, and a question: did we pay anybody twice? With 8 rows you can just look. With 80,000, you can't. You need to ask the database, and the language for asking is SQL.

You don't have to be a programmer. You need to read a query and know what will come back. This goes with microteaches 3.5 and 3.6.''')
plan('Read, total, *catch*', [('Read', 'Pick rows with WHERE.', 'Microteach 3.5'), ('Total', 'Add up with GROUP BY.', 'Microteach 3.5'), ('Catch', 'Find duplicates with HAVING.', 'Microteach 3.5')], '''Three moves, and three queries.

First, we read. We ask for the rows that match a condition.

Second, we total. We ask for one line for each supplier.

Third, we catch. We ask for anything that appears more than once.

For each one, I'd like you to predict the answer before I show it. That's how you learn SQL.''')
tab('The table', 'Table: *payments*', 'lllrl', '''pay_no|vendor|invoice_no|amount|pay_date
144|Apex|AFW-5480|9800|2026-10-05
145|Velo|VC-44090|2150|2026-10-05
146|Shield|SSG-88102|4200|2026-10-12
147|Midwest|MFL-30911|2350|2026-10-12
148|Apex|AFW-5502|15400|2026-10-19
149|Shield|SSG-88102|4200|2026-10-26
150|Velo|VC-44105|3480|2026-10-26
151|Midwest|MFL-30950|2350|2026-10-26''', '''Here's the data. The table's called payments. It has 8 rows and five columns: the payment number, the vendor, the vendor's invoice number, the amount and the date.

Get a rough feel for it. Four vendors, two payments each. Jot down the table, or keep a finger on the back arrow, because we'll need it for all three queries.

You may already see the problem. Don't say anything yet.''')
two('Query 1 · Read', 'Which rows *come back*?', ('The question in SQL', 'l', '''Query
*SELECT* vendor, amount
*FROM* payments
*WHERE* amount > 4000
*ORDER BY* amount *DESC*'''), ('The answer', 'lr', '''vendor|amount
?Apex|?15400
?Apex|?9800
?Shield|?4200
?Shield|?4200'''), '''Query one. Read it with me, out loud if you like. Select the vendor and the amount, from the payments table, where the amount is over 4,000, ordered by the amount, descending.

It's nearly English. SELECT picks the columns. FROM picks the table. WHERE picks the rows. ORDER BY sorts them, and DESC means largest first.

So how many rows come back, and in what order? Pause and write them down.

[Pause, then click to reveal each row.]

Four rows. Apex 15,400, Apex 9,800, and then Shield, 4,200, twice.

Notice that the amounts have no dollar signs or commas. That's how a database stores a number. Also notice the two Shield rows. Hold that thought.''', pause=True)
two('Query 2 · Total', 'How much did each *vendor* get?', ('The question in SQL', 'l', '''Query
*SELECT* vendor, *SUM*(amount) *AS* total
*FROM* payments
*GROUP BY* vendor
*ORDER BY* total *DESC*'''), ('The answer', 'lr', '''vendor|total
?Apex|?25200
?Shield|?8400
?Velo|?5630
?Midwest|?4700'''), '''Query two. This time we want one line for each vendor.

GROUP BY vendor puts the rows in piles, one pile for each vendor. SUM adds up the amounts in each pile. And AS total just gives the new column a name.

Pause, and work out the four totals.

[Pause, then click to reveal each row.]

Apex, 9,800 plus 15,400, is 25,200. Shield, 8,400. Velo, 2,150 plus 3,480, is 5,630. Midwest, 4,700.

Add them up and you get 43,930, which should match the total of the whole table. Always do that check. If a query's total doesn't agree with the ledger, the query is probably wrong, and you want to find out before your boss does.''', 'Check: the four totals add up to *$43,930*, the same as the table.', pause=True)
code('Query 3 · Catch', 'Did we pay anybody *twice?*', '''SELECT   vendor, invoice_no, amount, COUNT(*) AS times
FROM     payments
GROUP BY vendor, invoice_no, amount
HAVING   COUNT(*) > 1''', '''Query three is the one that earns its keep.

This time we group by three things at once: the vendor, the invoice number, and the amount. Each pile holds payments that match on all three. COUNT tells us how many are in each pile. And HAVING keeps only the piles with more than one.

People mix up WHERE and HAVING. WHERE filters rows, before they go into piles. HAVING filters the piles, afterward.

So what comes back? Pause, look at the table again, and find it.

[Pause.]

One row. Shield, invoice SSG-88102, 4,200, times 2. Payments 146 and 149. Kestrel paid the same invoice on October 12 and again on October 26.

What about Midwest? Two payments of 2,350. But the invoice numbers are different, so those are two separate months of freight. That's why we group by the invoice number and don't rely on the amount.''', 'One row: *Shield, SSG-88102, $4,200, paid 2 times*.', pause=True)
vs('Where to run it', 'ERP or *data warehouse*?', ('LEDGERLINE, THE ERP', 'Today', 'Built to record one transaction at a time, quickly. Good for “has this invoice been paid?”'), ('DATA WAREHOUSE', '5 years', 'A copy, reorganized for analysis. Good for “which vendors do we pay twice most often?”'), '''One last thing. Where should you run a query like this?

The ERP is built for recording transactions, thousands of small ones, quickly. It's the right place to ask whether this invoice has been paid.

But if you want five years of payments, sliced by vendor and by month, a heavy query could slow down the people taking orders. So companies copy the data every night into a data warehouse, which is organized for analysis.

The trade-off is freshness. The warehouse knows about yesterday. The ERP knows about now. For catching a duplicate before it's paid, now is what you need.''')
quiz([('You only want October 26 payments. WHERE or HAVING?', 'WHERE. It filters rows: WHERE pay_date = \'2026-10-26\''), ('What does GROUP BY pay_date with COUNT(*) give you?', 'The number of payments on each date: 2, 2, 1 and 3.'), ('A vendor changes SSG-88102 to SSG-88102A and bills again. Does query 3 catch it?', 'No. The numbers don’t match. Also group by vendor and amount, then look by eye.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. You're filtering rows, so it's WHERE.

Question two. One line for each date, with the number of payments: 2 on October 5, 2 on the 12th, 1 on the 19th, and 3 on the 26th.

Question three. No, it doesn't, and that's a real trick. The invoice number has changed by one letter. A second query that groups by vendor and amount would bring it up, along with some false alarms such as Midwest's freight. Then a person has to look. The query finds candidates. You decide.

If you missed one, rewatch microteach 3.5.''')
recap('That’s lecture three', ['WHERE picks rows.', 'GROUP BY piles them.', 'HAVING picks piles.'], 'Lecture 4 · ERP fundamentals', '''And that's lecture three.

WHERE picks rows, GROUP BY puts them in piles, and HAVING picks the piles. With those three you can write most of the tests an auditor runs on payments.

Next time, we put everything into one system. A truck arrives, Sam scans it in, and five departments know about it before the driver's left. That's an ERP.

See you then.''')
