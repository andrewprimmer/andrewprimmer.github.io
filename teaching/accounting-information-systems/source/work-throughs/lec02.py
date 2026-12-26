from wt_kit import *

deck('2A', 'Draw it on one page', '2.1, 2.6', 'Turn a written description of the order process into a context diagram, then a level 0 diagram, and fix three mistakes.')
cover('Words in. *Picture out.*', 'Drawing a data flow diagram.', [('OUTSIDERS', '3'), ('DATA FLOWS', '6')], '''Welcome to lecture two's work-throughs. This is 2A.

Somebody at Kestrel Cycles has described the order process in a paragraph. It's accurate, and it's almost impossible to check. Today we turn it into a picture, one page, that anybody can read.

We're drawing a data flow diagram. It goes with microteaches 2.1 and 2.6. You really will need a pencil for this one.''')
plan('Outsiders, flows, *detail*', [('Outsiders', 'Who sends or gets data?', 'Microteach 2.1'), ('Flows', 'Draw the context diagram.', 'Microteach 2.1'), ('Detail', 'Open it up to level 0, and check it.', 'Microteach 2.6')], '''Three moves.

First, find the outsiders: the people and organizations outside the process that send it data or get data from it.

Second, draw the flows between them and one single process. That's the context diagram.

Third, open that process up to see the detail inside, and check for the classic mistakes.''')
memo('The description', 'Read it once. *Underline the nouns.*', ['A *customer* sends us an order. We send back an order confirmation. When the goods are ready we send shipping instructions to the *carrier*, who collects them. We send the customer an invoice. The customer sends us a payment, and we send the deposit to the *bank*.'], '''Here's the description. Let me read it to you.

"A customer sends us an order. We send back an order confirmation. When the goods are ready, we send shipping instructions to the carrier, who collects them. We send the customer an invoice. The customer sends us a payment, and we send the deposit to the bank."

The trick is to underline the nouns that aren't us. There are three: customer, carrier and bank. Those are the external entities. "We" is the process.

Then look for the things that are sent. Order, confirmation, shipping instructions, invoice, payment, deposit. That's six data flows.''', 'Three outsiders. *Six data flows.*')
dia('Step 1 · Outsiders and flows', 'The *context diagram*', 390, [box(170, 195, 230, 130, 'Customer'), box(1420, 95, 230, 110, 'Carrier'), box(1420, 305, 230, 110, 'Bank'), box(800, 195, 270, 270, '0/Order/process', 'circ', 30),
    show(arr((290, 150), (672, 150), t='order', at=(480, 130)) + arr((290, 185), (662, 185), t='payment', at=(480, 205)) + arr((672, 240), (290, 240), t='confirmation, invoice', at=(480, 262))),
    show(arr((928, 150), (1300, 95), t='shipping instructions', at=(1080, 96)) + arr((928, 240), (1300, 305), t='deposit', at=(1090, 305)))], 'Context diagram: the customer sends an order and payment; the process sends a confirmation and an invoice to the customer, shipping instructions to the carrier and a deposit to the bank.', '''Step one. Draw the context diagram. One circle in the middle, numbered zero, for the whole process. Three squares around the outside. Now you add the arrows, and put a label on every one. Pause and draw it.

[Pause, then click to reveal the arrows.]

Between us and the customer: the order and the payment come in. The confirmation and the invoice go out.

And on the right, shipping instructions go to the carrier, and the deposit goes to the bank.

Count your arrows. You should have six data flows. I've put two of them on one arrow to save space, but you can draw them separately.

Check the labels too. Each one is a noun, a piece of data. "Send invoice" would be wrong, because that's an action, and actions belong inside a process.''', pause=True)
dia('Step 2 · Detail', 'Open it up: *level 0*', 455, [box(260, 110, 200, 150, '1.0/Take order', 'circ', 25), box(640, 110, 200, 150, '2.0/Ship goods', 'circ', 25), box(1010, 110, 200, 150, '3.0/Bill/customer', 'circ', 25), box(1370, 110, 200, 150, '4.0/Collect/cash', 'circ', 25),
    box(450, 385, 280, 66, 'Sales orders', 'store'), box(1190, 385, 280, 66, 'Receivables', 'store'),
    arr((20, 110), (156, 110), t='order', at=(80, 88)), arr((250, 212), (380, 350)), arr((500, 350), (600, 206)), arr((742, 110), (906, 110), t='shipped/items', at=(824, 72)), arr((1040, 208), (1120, 350), t='amount owed', at=(985, 290)), arr((1240, 350), (1335, 206), t='open invoice', at=(1390, 290)), arr((1472, 110), (1572, 110), t='deposit', at=(1523, 88))], 'Level 0 diagram with four processes: take order, ship goods, bill customer and collect cash, and two data stores: sales orders and receivables.', '''Step two. Now we open up that one circle. Inside it are four processes, numbered 1.0 to 4.0. Take the order, ship the goods, bill the customer, collect the cash.

We've also got something new: data stores, drawn as an open-ended box. Process 1.0 writes the order into the sales orders store, and process 2.0 reads it from there. Process 3.0 writes the amount owed into receivables, and process 4.0 reads it when the cash arrives.

I've drawn just the order coming in and the deposit going out, to keep it readable. In your own version, all six flows from the context diagram have to appear here too. That's called balancing. If a flow is on one level and not the other, something's missing.''', 'All six flows from the context diagram must be here too. That’s *balancing*.')
dia('Step 3 · Check', 'Three mistakes. *Find them.*', 380, [
    lab(285, 32, 'A', 40), box(150, 150, 190, 80, 'Orders', 'store'), box(430, 150, 190, 80, 'Invoices', 'store'), arr((248, 150), (332, 150)),
    lab(820, 32, 'B', 40), box(820, 150, 200, 180, 'Check/credit', 'circ'), arr((580, 115), (720, 130), t='order', at=(640, 88)), arr((580, 200), (722, 176), t='credit limit', at=(640, 226)),
    lab(1240, 32, 'C', 40), box(1240, 150, 200, 180, 'Print/report', 'circ'), arr((1344, 150), (1550, 150), t='report', at=(1445, 124)),
    show(lab(285, 300, 'Store to store', 30, '#2F5C5B') + lab(285, 345, 'Data can’t move itself', 24, '#2A211D')),
    show(lab(820, 300, 'Black hole', 30, '#2F5C5B') + lab(820, 345, 'Data goes in, nothing comes out', 24, '#2A211D')),
    show(lab(1240, 300, 'Miracle', 30, '#2F5C5B') + lab(1240, 345, 'Data comes out of nothing', 24, '#2A211D'))],
    'Three faulty diagrams: a flow between two data stores, a process with inputs and no output, and a process with an output and no input.', '''Step three, check. Here are three small diagrams, and each one has a mistake. Pause, and work out what's wrong with each.

[Pause, then click to reveal each answer.]

A: data goes straight from one store to another. It can't. Data doesn't move itself. There has to be a process in between.

B: a credit check with an order and a credit limit going in, and nothing coming out. That's called a black hole. A credit check should produce something: approved or not approved.

C: a report comes out, but nothing goes in. That's a miracle. A process can't create data from nothing.

These three are the ones I see most often in students' work, and they take ten seconds each to check.''', pause=True)
quiz([('Is Kestrel’s own warehouse an external entity?', 'No. It’s inside the process we’re describing.'), ('Which is a good label for a flow: “invoice” or “send invoice”?', '“Invoice”. Flows are nouns, and processes are verbs.'), ('Level 0 shows a credit report coming in. The context diagram doesn’t. What’s wrong?', 'They don’t balance. Add the flow, and the credit agency, to the context diagram.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. The warehouse isn't an external entity, because it's part of the process we're describing. External means outside the system, not in another room.

Question two. "Invoice". Flows are nouns, processes are verbs.

Question three. The two levels don't balance. The credit report has to come from somewhere, so the context diagram needs another outsider, the credit agency, and another flow.

If you missed one, rewatch microteach 2.6.''')
recap('That’s 2A', ['Find the outsiders.', 'Label every arrow.', 'Balance the levels.'], '2B · Read it, find the gap', '''That's 2A.

Find the outsiders, label every arrow with a noun, and make sure that the detailed diagram carries the same flows as the simple one.

A data flow diagram tells you what data moves. It doesn't tell you who does the work or in what order. For that we need a flowchart, and next time we'll use one to find a gap that lost Kestrel nearly $6,000.

See you then.''')

deck('2B', 'Read it, find the gap', '2.2, 2.3, 2.5', 'Read a document flowchart, find where shipments go unbilled, and work out what it cost.')
cover('Find the *gap*', 'Reading a document flowchart.', [('SHIPPED', '20 orders'), ('INVOICED', '18 orders')], '''Welcome back. This is work-through 2B.

Last week Kestrel shipped 20 orders and sent 18 invoices. Two customers got their goods and never got a bill. Nobody stole anything. The process has a gap in it.

Today we read a document flowchart, find the gap, and work out what it cost. This goes with microteaches 2.2, 2.3 and 2.5.''')
plan('Symbols, story, *gap*', [('Symbols', 'Know the shapes.', 'Microteach 2.2'), ('Story', 'Follow each document.', 'Microteach 2.3'), ('Gap', 'Where could it go wrong?', 'Microteaches 2.3, 2.5')], '''Three moves.

First, the symbols. A flowchart uses a standard set of shapes, so anybody can read it.

Second, the story. We follow each document from the place it's born to the place it ends up.

Third, the gap. We look for the point where something could get lost, and then we fix it.''')
dia('Step 1 · Symbols', 'Name the *shape*', 380, [box(150, 110, 220, 130, '', 'doc'), box(480, 110, 220, 130, '', 'manual'), box(800, 110, 220, 130, '', 'proc'), box(1110, 110, 200, 150, '', 'dec'), box(1420, 110, 200, 140, '', 'file')] +
    [lab(x, 215, n, 34) for x, n in ((150, '1'), (480, '2'), (800, '3'), (1110, '4'), (1420, '5'))] +
    [show(lab(x, 275, a, 28, '#2F5C5B') + lab(x, 335, b, 23, '#2A211D')) for x, a, b in ((150, 'Document', 'order, invoice'), (480, 'Manual operation', 'done by hand'), (800, 'Computer process', 'done by the system'), (1110, 'Decision', 'yes or no'), (1420, 'Paper file', 'stored by number,/date or name'))],
    'Five flowchart shapes: document, manual operation, computer process, decision and paper file.', '''Step one. Here are five shapes. Pause, and name each one.

[Pause, then click to reveal each answer.]

One, the page with a wavy bottom edge, is a document. An order, an invoice, a packing slip.

Two, the shape that's wider at the top, is a manual operation. A person does it by hand.

Three, the computer process. Textbooks draw it as a plain rectangle. I've rounded the corners here so it stands out.

Four, the diamond, is a decision. Yes or no.

Five, the triangle pointing down, is a paper file, where documents are stored.

The one to watch is number two. Every time you see a manual operation, ask what happens on the day that person is busy, or away.''', pause=True)
dia('Step 2 · Story', 'Follow the *packing slip*', 470, [lane(2, 150, 'Sales'), lane(152, 170, 'Warehouse'), lane(322, 146, 'Billing'),
    box(280, 76, 170, 96, 'Sales/order', 'doc', 24), box(540, 76, 200, 92, 'Enter/order', 'proc', 24), arr((367, 70), (438, 70)),
    box(540, 238, 200, 96, 'Pick and/pack', 'manual', 24), arr((540, 124), (540, 186)),
    box(810, 238, 180, 100, 'Packing/slip', 'doc', 24), arr((628, 238), (716, 238)),
    box(1090, 238, 180, 100, 'File', 'file', 24), arr((902, 238), (1010, 238)),
    box(810, 396, 260, 92, 'Copies walked/over on Friday', 'manual', 23), arr((810, 294), (810, 346)),
    box(1150, 396, 180, 92, 'Prepare/invoice', 'proc', 24), arr((928, 396), (1056, 396)), box(1430, 396, 170, 96, 'Invoice', 'doc', 24), arr((1242, 396), (1341, 396))],
    'Flowchart with three lanes. Sales enters the order. The warehouse picks, packs and fills in a packing slip, files it, and walks copies to billing on Friday. Billing prepares the invoice.', '''Step two. Here's the process. Three lanes, one for each department. Read it with me.

Sales receives an order and enters it in the system. The warehouse picks and packs the goods by hand, and fills in a packing slip. The slip gets filed in the warehouse. Then on Friday afternoon, somebody gathers up copies of the week's slips and walks them over to billing. Billing uses those copies to prepare the invoices.

Pause here and ask yourself one question at every step. What if this didn't happen? Where would that go unnoticed?

[Pause.]

It's the Friday walk. If a slip is stuck to another one, or left in a truck, or handed in after somebody's gone home, billing never finds out. And billing can't miss a slip it's never heard of.''', pause=True)
tab('Step 3 · Gap', 'What did the gap *cost*?', 'llr', '''Packing slip|What we find|Value
812 to 831|20 slips used last week|
18 of them|Matched to an invoice|
817|No invoice: 4 Aero Road Bikes at $1,149|?$4,596
826|No invoice: 20 Summit Helmets at $59|?$1,180
=Shipped, never billed||?$5,776''', '''Step three. The slips are numbered, so we can count them. Last week used numbers 812 to 831. That's 20 slips. Be careful with that: 831 minus 812 is 19, but you have to count both ends.

18 of them have an invoice. Two don't: numbers 817 and 826. Work out what they're worth. Pause and try.

[Pause, then click to reveal each answer.]

Slip 817 was 4 road bikes at $1,149, which is $4,596. Slip 826 was 20 helmets at $59, which is $1,180.

Together, $5,776 of goods went out of the door and nobody asked for the money. And that's one week.

Notice we only found it because the slips were numbered. Prenumbered documents, and somebody checking the sequence, are one of the oldest controls there is.''', 'We only found it because the slips were *prenumbered*.', pause=True)
grid('Step 3 · Gap', 'Four ways to *close the gap*', [('FIX 1', 'Check the sequence', 'Billing looks for missing slip numbers every day, not every week.'), ('FIX 2', 'Let the shipment bill itself', 'The warehouse scans the order out, and the system creates the invoice.'), ('FIX 3', 'Use a turnaround document', 'Print the packing slip from the order with a barcode, so it comes back ready to scan.'), ('FIX 4', 'Report the exceptions', 'A daily list of anything shipped but not billed.')], '''So how do we close it? Here are four options.

Fix one is cheap: billing checks the number sequence every day.

Fix two is better. When the warehouse scans an order out, the system creates the invoice by itself. There's no Friday walk to forget.

Fix three helps fix two. Print the packing slip from the sales order with a barcode on it. That's a turnaround document: it's produced by the system, it goes out, and it comes back in as input. Nobody has to key anything in twice.

And fix four is the safety net. A daily report of everything that's been shipped but not billed. On a good day it's empty.

If I could only have two, I'd take two and four: stop it happening, and find out quickly if it happens anyway.''')
quiz([('Slips 101 to 125 were used. How many invoices should there be?', '25. Count both ends.'), ('Your electricity bill has a payment stub that you tear off and send back. What kind of document is the stub?', 'A turnaround document.'), ('Which is safer: the driver phones billing, or the scanner creates the invoice?', 'The scanner. Nobody has to remember.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 101 to 125 is 25 slips, so 25 invoices.

Question two. The stub is a turnaround document. The company printed it, you send it back, and they read it straight into their system.

Question three. The scanner. Any control that depends on somebody remembering will fail on a busy day.

If you missed one, rewatch microteach 2.5.''')
recap('That’s 2B', ['Follow the paper.', 'Ask “what if?”', 'Number everything.'], '2C · Who approves this?', '''That's 2B.

Follow each document, ask what happens if this step doesn't, and number your documents so that you can see when one goes missing.

Next time, we model a decision. When does a purchase need the controller's approval, and can somebody get around it? We'll draw it in BPMN.

See you then.''')

deck('2C', 'Who approves this?', '2.4, 2.6', 'Model a purchase approval in BPMN, run four orders through it, and find the way around it.')
cover('Who *approves* this?', 'Modeling a decision in BPMN.', [('RULE', 'Over $10,000'), ('ORDERS', '4 to test')], '''Welcome to work-through 2C, the last one for lecture two.

At Kestrel Cycles, any purchase order over $10,000 has to be approved by Alex, the controller. It's a simple rule. Today we draw it in BPMN, business process model and notation, and then we do something most people skip. We run real orders through the picture to see if it works.

This goes with microteach 2.4.''')
plan('Shapes, model, *test*', [('Shapes', 'Events, tasks, gateways, lanes.', 'Microteach 2.4'), ('Model', 'Draw the approval.', 'Microteach 2.4'), ('Test', 'Run four orders through it.', 'Microteach 2.6')], '''Three moves.

First, the shapes. BPMN needs only four to get started.

Second, the model. We draw the approval process, with a lane for each person.

Third, test. We run four orders through it and see where each one ends up. One of them is going to surprise you.''')
sort('Step 1 · Shapes', 'Which *BPMN shape*?', [('1', 'Priya needs 30 trail bikes', 'START EVENT', 'A thin circle. Something sets it off.'), ('2', 'Create the purchase order', 'TASK', 'A rounded box. Somebody does it.'), ('3', 'Is it over $10,000?', 'GATEWAY', 'A diamond. The path splits here.'), ('4', 'Everything Alex does', 'LANE', 'One row for each person or role.'), ('5', 'The order has been sent', 'END EVENT', 'A thick circle. It’s finished.')], '''Step one. For each of these, which BPMN shape would you draw? Pause and try.

[Pause, then click to reveal each answer.]

Priya needing bikes sets the process off. It's a start event, a thin circle.

Creating the order is something somebody does. It's a task, a box with rounded corners.

"Is it over $10,000?" is a gateway, a diamond, where the path splits.

Everything that Alex does goes in Alex's lane. One row for each person or role.

And the order being sent is the end event, a thick circle.

The lanes are what make BPMN so useful to accountants. You can see at a glance if one person is doing two things that ought to be separate.''')
dia('Step 2 · Model', 'The *approval process*', 440, [lane(2, 218, 'Priya/Buyer'), lane(220, 218, 'Alex/Controller'),
    box(215, 110, 60, 60, '', 'start'), box(390, 110, 210, 110, 'Create/purchase order', 'proc', 23), arr((247, 110), (281, 110)),
    box(700, 110, 170, 150, 'Over/$10,000?', 'dec', 22), arr((497, 110), (611, 110)),
    box(1240, 110, 210, 100, 'Send to/supplier', 'proc', 23), arr((788, 110), (1131, 110), t='no', at=(950, 85)), box(1490, 110, 62, 62, '', 'end'), arr((1347, 110), (1452, 110)),
    box(700, 330, 220, 100, 'Review the/order', 'proc', 23), arr((700, 188), (700, 276), t='yes', at=(745, 250)),
    box(990, 330, 170, 150, 'Approve?', 'dec', 22), arr((812, 330), (901, 330)), arr((1077, 330), (1240, 330), (1240, 166), t='yes', at=(1150, 305)),
    arr((990, 407), (990, 425), (390, 425), (390, 170), t='no: change it', at=(535, 400))],
    'BPMN diagram with two lanes. The buyer creates a purchase order. If it is not over 10,000 dollars it is sent to the supplier. If it is, the controller reviews it and either approves it, or returns it to the buyer.', '''Step two. Here's the model. Priya, the buyer, has the top lane. Alex, the controller, has the bottom one.

Start on the left. Priya creates a purchase order. Then there's a gateway: is it over $10,000? If not, it goes straight to the supplier, and we're done.

If it is, it drops into Alex's lane. Alex reviews it, and there's a second gateway. Approved? Then it goes back up and gets sent. Not approved? It goes back to Priya to change.

Three things to check in any BPMN model. Does every gateway have a label on every way out? Does every path reach an end? And can you get to the end without passing the control? Yes, no, and yes. Keep that last one in mind.''', 'Every way out of a gateway needs a *label*.')
tab('Step 3 · Test', 'Run *four orders* through it', 'llrl', '''Order|What Priya buys|Total|Where does it go?
A|200 Fortress U-Locks at $18|$3,600|?Straight to the supplier
B|30 Ridgeline Trail Bikes at $420|$12,600|?To Alex, for approval
C|8 Volt E-Bikes at $1,250|$10,000|?Straight to the supplier: it isn’t *over* $10,000
D|15 Ridgeline Trail Bikes at $420, twice in one day|$6,300 + $6,300|?Both straight to the supplier. *Look again.*''', '''Step three, test. Four orders. Where does each one go? Follow the diagram with your finger. Pause and try.

[Pause, then click to reveal each answer.]

Order A, $3,600. Under the limit, straight to the supplier.

Order B, $12,600. Over the limit, so it goes to Alex.

Order C is exactly $10,000. The rule says over $10,000, so it doesn't need approval. If Kestrel wants it to, the rule should say "$10,000 or more". Always test the boundary.

And order D. 15 trail bikes, and then another 15 trail bikes on the same day. Each order is $6,300, so both sail through. But together they're the same $12,600 as order B, and Alex never saw either of them.''', pause=True)
vs('The way around', 'It’s called *splitting*', ('ONE ORDER', '$12,600', 'Over the limit. Alex reviews it before a dollar is committed.'), ('TWO ORDERS', '2 × $6,300', 'Same bikes, same supplier, same day. *Nobody* reviews it.'), '''That's called order splitting. It's the oldest way around an approval limit.

It isn't always dishonest. Priya might have found out in the afternoon that another customer wanted some. But the model can't tell the difference, and neither can anybody else.

So how do you fix it? Change the question at the gateway. Instead of "is this order over $10,000?", ask "is the total for this supplier over the last seven days more than $10,000?" A computer can check that without any effort. You also want a weekly report of orders that fall just under the limit.

You'd never have seen that by looking at the diagram. You see it by running cases through it.''')
quiz([('A gateway has two ways out, and only one has a label. Is that all right?', 'No. Label every path out of a gateway.'), ('With the new seven-day rule, does order D go to Alex?', 'Yes, the second one does: $6,300 + $6,300 = $12,600.'), ('Alex is on vacation for two weeks. What’s missing from the model?', 'A backup approver. Otherwise large orders stop.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. No. Every path out of a gateway needs a label, or the reader has to guess.

Question two. Yes. The first order goes through at $6,300. The second one takes the seven-day total to $12,600, so it stops and goes to Alex.

Question three. There's no backup. When Alex is away, either large orders stop or somebody borrows a password, and the second one is worse. Good models show what happens when the normal person isn't there.

If you missed one, rewatch microteach 2.4.''')
recap('That’s lecture two', ['Draw the rule.', 'Run cases through.', 'Test the edges.'], 'Lecture 3 · Data and databases', '''And that's lecture two done.

Draw the rule, run some cases through it, and pay attention to the ones on the edge.

You can now describe a process in three ways: a data flow diagram for the data, a flowchart for the documents, and BPMN for the decisions.

Next time, we look at where all that data gets kept. Kestrel once kept a customer's address in three places, and only updated one of them.

See you then.''')
