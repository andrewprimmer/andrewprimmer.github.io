from wt_kit import *

deck('7A', 'Buy it properly', '7.1, 7.2, 7.3', 'Take a purchase from request to receipt: compare the bids, get it approved, and count what arrives.')
cover('Buy it *properly*', 'From “we need some” to “we’ve got them”.', [('WE NEED', '30 bikes'), ('WE KEPT', '28 bikes')], '''Welcome to lecture seven. This is work-through 7A.

Kestrel Cycles is running low on trail bikes, and it needs 30 more. It sounds simple. Ring somebody, order them, done.

But by the end of this video, 30 bikes will have been ordered, 29 will have arrived, and Kestrel will keep 28. Today we do it properly, step by step. This goes with microteaches 7.1, 7.2 and 7.3.''')
plan('Choose, approve, *count*', [('Choose', 'Compare three offers.', 'Microteach 7.2'), ('Approve', 'Who has to say yes?', 'Microteach 7.2'), ('Count', 'Check what’s really on the truck.', 'Microteach 7.3')], '''Three moves.

First, choose. We compare three offers, and we don't just pick the lowest price.

Second, approve. Who has to say yes before this order goes out?

Third, count. The truck arrives, and we find out what's really on it.''')
sort('The paper trail', 'Which *document* is it?', [('1', 'Sales asks for 30 trail bikes', 'REQUISITION', 'Inside only. “We need this.”'), ('2', 'Priya sends an order to the supplier', 'PURCHASE ORDER', 'Goes outside. A legal offer to buy.'), ('3', 'Sam writes down what arrived', 'RECEIVING REPORT', 'What we actually got.'), ('4', 'The supplier asks for money', 'INVOICE', 'What they say we owe.')], '''Before we start, four documents, and people mix them up. Name each one. Pause and try.

[Pause, then click to reveal each answer.]

Somebody inside Kestrel says "we need these". That's a purchase requisition. It never leaves the building.

Priya sends an order to the supplier. That's the purchase order. It goes outside, and it's a legal commitment.

Sam writes down what arrived. That's the receiving report, or in an ERP, the goods receipt.

And the supplier asks for money. That's the vendor invoice.

Think of it as: we want it, we ordered it, we got it, they want paying. Four different people should say those four things.''')
tab('Step 1 · Choose', 'Three offers for *30 bikes*', 'lrrrl', '''Supplier|Price each|Freight|Total for 30|What else we know
Apex Frame Works|$420|Included|?$12,600|Approved supplier, 3 weeks
Bargain Bikes Direct|$405|Included|?$12,150|*Not* on the approved list
Northern Cycle Supply|$418|$300|?$12,840|Approved supplier, 5 weeks''', '''Step one. Three offers. Work out the total for 30 bikes from each one, including freight, and then choose. Pause and try.

[Pause, then click to reveal the totals.]

Apex: 30 times $420 is $12,600. Bargain Bikes: 30 times $405 is $12,150. Northern: 30 times $418 is $12,540, plus $300 freight, is $12,840.

Northern had a lower price per bike than Apex and a higher total. Always compare the whole cost.

So is it Bargain Bikes? It's $450 cheaper. But it isn't on the approved list. Nobody's checked that it's a real company, or whether its bikes are safe. Priya can ask for it to be vetted. She can't just use it.

Apex it is.''', pause=True)
tab('Step 2 · Approve', 'Who has to *say yes?*', 'llll', '''Order value|Buyer|Controller|Owner
Up to $10,000|Can approve alone||
Over $10,000|Raises it|Must approve|
Over $50,000|Raises it|Must approve|Must approve too
*Our order: $12,600*|?Priya raises it|?*Alex approves it*|?Not needed''', '''Step two. This is Kestrel's approval matrix. The bigger the order, the more senior the person who has to agree. Ours is $12,600. Who has to say yes? Pause and find it.

[Pause, then click to reveal the answer.]

Priya raises it, and Alex, the controller, has to approve it. The owner doesn't need to see it.

What's Alex actually checking? Not the arithmetic. The system did that. Alex is asking: do we need these? Is there money in the budget? Why this supplier? And is this one order, or half of a bigger one?

If an approver never says no, you haven't really got a control. You've got a delay.''', pause=True)
tab('Step 3 · Count', 'What’s *on the truck?*', 'lrl', '''The delivery|Bikes|What Sam does
The driver’s paperwork says|30|Doesn’t rely on it
Sam counts|29|Writes 29, and the driver signs
One frame is bent|1|Refuses it, and it goes back
=Accepted|?28|?Posts a receipt for 28
Still to come|?2|?Stays open on the purchase order''', '''Step three. The truck arrives. The driver's paperwork says 30. Sam counts 29. And one of those has a bent frame. How many should Sam record as received, and how many are still to come? Pause and try.

[Pause, then click to reveal each answer.]

28 accepted. 29 arrived, less the one that's going back. And 2 stay open on the purchase order.

Notice that Sam's screen didn't tell him to expect 30. That's called a blind count. If the screen says 30, it's very easy to glance at the stack and type 30. If it's blank, you've got to count.

He also got the driver to sign for 29. Without that signature, it's Kestrel's word against the carrier's.''', pause=True)
tab('Step 3 · Count', 'And *in the ledger?*', 'llrr', '''Event|Account|Debit|Credit
Requisition|?No entry||
Purchase order|?No entry||
Goods receipt, 28 at $420|?Inventory|?11,760|
|>?GR/IR clearing||?11,760''', '''So what's hit the ledger so far? Three documents: the requisition, the purchase order and the goods receipt. Pause and write the entries.

[Pause, then click to reveal each answer.]

The requisition: nothing. It's a wish.

The purchase order: nothing either. It's a commitment, but we haven't received anything, so we don't owe anything yet.

The goods receipt: 28 bikes at $420 is $11,760. Debit inventory, credit GR/IR clearing, the waiting room from lecture four.

Not $12,600. The entry follows what arrived, and that's why Sam's count matters so much. He's the one who decides how much Kestrel will pay.''', pause=True)
quiz([('Sam’s screen shows “expected: 30”. What’s the risk?', 'He may type 30 without counting. Use a blind count.'), ('Priya can create orders and also post receipts. What could go wrong?', 'She could order goods that never come, and confirm that they did.'), ('The 2 missing bikes arrive next week. What’s the entry?', 'Dr Inventory 840, Cr GR/IR clearing 840.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. He might just agree with the screen. Hide the expected quantity.

Question two. She could order something, say it arrived, and the company would pay for nothing. Or it arrives at her house. Ordering and receiving have to be separate people.

Question three. 2 times $420 is $840. Debit inventory, credit GR/IR.

If you missed one, rewatch microteach 7.3.''')
recap('That’s 7A', ['Compare the total.', 'Get it approved.', 'Count it blind.'], '7B · Three documents, one payment', '''That's 7A.

Compare the whole cost, get the right person to agree, and count what arrives without being told what to expect.

We've got a purchase order and a receipt. Now the invoice arrives. Next time we line up all three, and we find out how often they disagree.

See you then.''')

deck('7B', 'Three documents, one payment', '7.4', 'Run four supplier invoices through the three-way match and decide what to pay on each.')
cover('Three documents. *One payment.*', 'The three-way match.', [('BILLED', '$20,968'), ('PAID', '$17,148')], '''Welcome back. This is work-through 7B.

Four supplier invoices are waiting in accounts payable. Together they ask for $20,968. By the end of this video, we'll have agreed to pay $17,148.

We aren't being difficult. We're just paying for what we ordered, what we got, at the price we agreed. That's the three-way match, and it goes with microteach 7.4.''')
plan('Line up, test, *decide*', [('Line up', 'Order, receipt, invoice.', 'Microteach 7.4'), ('Test', 'Quantity, then price.', 'Microteach 7.4'), ('Decide', 'Pay, part-pay or block.', 'Microteach 7.4')], '''Three moves.

First, line up the three documents: the purchase order, the goods receipt and the invoice.

Second, test. Does the quantity billed agree with what arrived? Does the price billed agree with what we ordered?

Third, decide. Pay it, pay part of it, or block it.

Kestrel has a tolerance on price of 2 percent. If the price is off by less than that, it's let through.''')
tab('Step 1 · Line up', 'Four *invoices*', 'lllll', '''Invoice|We ordered|We received|They billed|Total billed
Velo, U-Locks|300 at $18|290|300 at $18|$5,400
Apex, trail bikes|30 at $420|28|28 at $426|$11,928
Shield, helmets|100 at $28|100|100 at $30|$3,000
Midwest, freight|No order|Nothing on file|1 at $640|$640''', '''Step one. Here they are.

Velo: we ordered 300 locks at $18. We received 290. They've billed for 300.

Apex: that's the order from last time. We ordered 30 bikes at $420, and we accepted 28. They've billed for 28, but at $426.

Shield: 100 helmets ordered at $28, 100 received, and 100 billed, at $30.

And Midwest Freight: $640. There's no purchase order and nothing on file.

Before we go on, have a guess. Which of these would you just pay?''')
tab('Step 2 · Test', 'Quantity first, *then price*', 'llll', '''Invoice|Quantity billed = received?|Price within 2%?|Result
Velo|?No: 300 against 290|?Yes: $18 = $18|?Quantity exception
Apex|?Yes: 28 = 28|?Yes: $6 ÷ $420 = 1.4%|?Passes
Shield|?Yes: 100 = 100|?No: $2 ÷ $28 = 7.1%|?Price exception
Midwest|?Nothing to compare|?Nothing to compare|?No purchase order''', '''Step two, test. For each one, check the quantity first and then the price. For the price, work out the difference as a percentage of the purchase order price. Is it within 2 percent? Pause and try all four.

[Pause, then click to reveal each answer.]

Velo: the quantity's wrong. They've billed for 300 and we got 290. The price is fine.

Apex: the quantity's right. The price is $6 higher, and 6 divided by 420 is 1.4 percent. That's inside the tolerance, so it passes.

Shield: the quantity's right. The price is $2 higher, and 2 divided by 28 is 7.1 percent. That's outside.

Midwest: there's nothing to match it to.

So only one of the four goes straight through.''', pause=True)
tab('Step 3 · Decide', 'What do we *pay today?*', 'lrrl', '''Invoice|Billed|Pay now|What happens next
Velo|$5,400|?$5,220|?Pay for 290. Ask for a $180 credit.
Apex|$11,928|?$11,928|?Pay in full. Record the $168 difference.
Shield|$3,000|?0|?Block. Priya checks the price.
Midwest|$640|?0|?Send it to whoever ordered it.
=Total|$20,968|?$17,148|''', '''Step three. How much do we pay on each one today? Pause and work it out.

[Pause, then click to reveal each answer.]

Velo: we pay for what we got. 290 times $18 is $5,220. We ask them for a credit note for the other $180.

Apex: we pay it all, $11,928.

Shield: we pay nothing yet. Priya agreed the price, so she finds out why it's changed. Maybe we'll pay $2,800, or maybe there was a price rise that nobody recorded.

Midwest: nothing yet either. It goes to whoever ordered the freight, to confirm that it was real and to get it approved.

That's $17,148. The other $3,820 might be honest mistakes. Most of them are. But if you don't check, you never find out.''', pause=True)
tab('In the ledger', 'Where does the *$6* go?', 'llrr', '''Apex invoice|Account|Debit|Credit
28 bikes at the order price, $420|?GR/IR clearing|?11,760|
28 bikes × $6 extra|?Purchase price variance|?168|
What we’ll pay|>?Accounts payable||?11,928''', '''One small puzzle. The bikes went into inventory at $420, but we're paying $426. Where does the extra $6 a bike go? Pause and write the entry.

[Pause, then click to reveal the entry.]

Debit GR/IR for $11,760, which clears what Sam's receipt put there. Debit a purchase price variance account for $168, which is 28 times $6. Credit accounts payable for the full $11,928.

That variance account is worth watching. Each $168 is small enough to pass. But if Apex adds 1.4 percent to every invoice, it'll never fail the match, and it'll cost Kestrel thousands a year. A tolerance is a decision about how much you're happy to lose without looking.''', pause=True)
vs('Set the tolerance', 'How tight is *too tight?*', ('0%', 'Blocks Apex too', 'Every rounding difference stops. Staff start approving without reading.'), ('10%', 'Lets Shield through', 'Quick. But you’d pay 7% more for helmets and *never know*.'), '''So where should the tolerance be?

At zero, every tiny rounding difference gets blocked. Staff are swamped, and they start clicking "approve" without looking. That's worse than having no control, because everybody thinks you've got one.

At 10 percent, nothing gets blocked. It's lovely and quick. But the Shield invoice goes through, and nobody notices that helmets have gone up by 7 percent.

Most companies use a small percentage and a dollar cap together. For instance, 2 percent or $100, whichever is lower. With that rule, would Apex still pass? $168 is over $100, so no. It'd be blocked.''')
quiz([('Ordered 500 at $4. Received 480. Billed 500 at $4. What do you pay?', '480 × $4 = $1,920. Ask for an $80 credit.'), ('Ordered at $50. Billed at $50.75. Tolerance 2%. Pass or block?', 'Pass. $0.75 ÷ $50 = 1.5%.'), ('The clerk who enters invoices can also change the purchase order. What’s broken?', 'The match. They could change the order to agree with any invoice.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Pay for what arrived. 480 times $4 is $1,920, and you ask for an $80 credit.

Question two. 75 cents on $50 is 1.5 percent. It's inside 2 percent, so it passes.

Question three. This is the important one. The match only works if three different people create the three documents. If one person can change two of them, you're matching a document against itself.

If you missed one, rewatch microteach 7.4. Then try Mission 4 in the simulator. There are two awkward invoices waiting for you.''')
recap('That’s 7B', ['What we ordered.', 'What we got.', 'What they billed.'], '7C · Pay day', '''That's 7B.

What we ordered, what we got, what they billed. When all three agree, pay it. When they don't, find out why.

So now we've got a pile of approved invoices. Do we pay them all today? No. Next time, we choose what to pay and when, and we catch two bad checks at the bank.

See you then.''')

deck('7C', 'Pay day', '7.5, 7.6', 'Choose which invoices go in the payment run, value an early-payment discount, and use positive pay.')
cover('*Pay* day', 'The payment run, the discount and the bank.', [('PAY TODAY', '$17,519'), ('SAVED', '$239')], '''Welcome to work-through 7C, the last one for lecture seven.

It's Thursday, November 12, and it's pay day for Kestrel's suppliers. Six invoices are waiting. Pay too early and you've given away your cash. Pay too late and you've upset a supplier. Pay twice and you've got some explaining to do.

Today we choose. This goes with microteaches 7.5 and 7.6.''')
plan('Pick, price, *protect*', [('Pick', 'Which invoices go today?', 'Microteach 7.5'), ('Price', 'Is the discount worth it?', 'Microteach 7.5'), ('Protect', 'Let the bank check too.', 'Microteach 7.5')], '''Three moves.

First, pick. Kestrel does a payment run every Thursday. The question for each invoice is whether it can wait until next Thursday, the 19th.

Second, price. One supplier's offering a discount. We'll work out what it's really worth.

Third, protect. We give the bank a list, and the bank catches what we can't.''')
tab('Step 1 · Pick', 'Today is *November 12*', 'lrlll', '''Invoice|Amount|Dated|Terms|Can it wait until the 19th?
Apex, 28 bikes|$11,928|Nov 5|2/10, net 30|?No. The discount ends on Nov 15.
Velo, locks|$5,220|Nov 6|Net 30|?Yes. Due on Dec 6.
Midwest, October|$2,350|Oct 28|Net 15|?No. Due today.
Velo, October|$3,480|Oct 12|Net 30|?No. It was due yesterday.
Shield, 180 helmets|$5,040|Nov 3|Net 30|?Yes. Due on Dec 3.
Apex, AFW-5531|$21,000|Oct 15|Net 30|?Stop. It was paid last week.''', '''Step one. Here are six invoices. Today is November 12, and the next run is on the 19th. For each one, can it wait? Pause and try.

[Pause, then click to reveal each answer.]

Apex, 28 bikes. The terms are 2/10, net 30. That means 2 percent off if we pay within 10 days, otherwise the full amount in 30. Ten days from November 5 is the 15th. So pay it today.

Velo's new invoice isn't due until December 6. It can wait.

Midwest's is due today. Pay it.

Velo's October invoice was due yesterday. Pay it, and find out why it got missed.

Shield can wait until December.

And the last one. AFW-5531 for $21,000 was paid in last week's run. This is a second copy that somebody has entered again. Stop it, and find out how it got this far.''', pause=True)
tab('Step 2 · Price', 'Is 2% *worth it?*', 'lrl', '''The Apex discount|Amount|How
Discount|?$238.56|$11,928 × 2%
We’d pay today|?$11,689.44|$11,928 − $238.56
We’d get to keep the cash for|20 more days|Day 30 instead of day 10
Cost of waiting, per year|?*37.2%*|2 ÷ 98 × 365 ÷ 20''', '''Step two. Should we take the Apex discount? 2 percent doesn't sound like much. Work out the discount in dollars, and then have a go at the annual rate. Pause and try.

[Pause, then click to reveal each answer.]

2 percent of $11,928 is $238.56, so we'd pay $11,689.44.

Now the rate. If we don't take it, we keep $98 for another 20 days, and it costs us $2. 2 over 98 is just over 2 percent, for only 20 days. There are about 18 of those in a year. 2 divided by 98, times 365, divided by 20, is 37.2 percent.

Turning down that discount is like borrowing at 37 percent. Unless the bank charges Kestrel more than that, and it doesn't, take the discount. Even if you have to borrow to do it.''', pause=True)
tab('Step 2 · Price', 'The *payment run*', 'lrl', '''Supplier|Pay|Why
Apex Frame Works|$11,689.44|Discount taken
Midwest Freight Lines|$2,350.00|Due today
Velo Components|$3,480.00|One day late
=Total for approval|?$17,519.44|?Tom prepares it. Alex approves it.''', '''So here's the run. Three payments. What's the total, and who approves it? Pause and add it up.

[Pause, then click to reveal the answer.]

$17,519.44.

Tom, the treasurer, prepares the run, and Alex, the controller, approves it. Neither of them entered the invoices, and neither of them can change a supplier's bank account.

Before Alex approves, there's a quick check to do. How many payments are there, what's the total, and is there anybody on this list I've never heard of? If a new supplier appears with a round number and no purchase order, that's where to look first.''', pause=True)
tab('Step 3 · Protect', 'The bank *checks our list*', 'lrrl', '''Check no.|We issued|Presented to the bank|Pay or return?
2210|$2,350|$2,350|?Pay. It matches.
2211|$640|$6,400|?Return. Somebody’s changed the amount.
2212|Not issued|$1,875|?Return. We never wrote it.
2213|$3,480|$3,480|?Pay. It matches.''', '''Step three. Some suppliers still get paper checks. So every time Kestrel prints checks, it sends the bank a file: the check numbers, the amounts and the payees. That's called positive pay. When a check's presented, the bank compares it with the file.

Here are four checks that turned up. Pay or return? Pause and try.

[Pause, then click to reveal each answer.]

2210 matches. Pay it.

2211 was written for $640 and turned up as $6,400. Somebody's added a zero. Return it.

2212 isn't on our list at all. It's a counterfeit. Return it.

2213 matches.

That's $8,275 that positive pay kept in the account. The bank does the comparing, but only if we send the file every time.''', pause=True)
quiz([('Terms 1/10, net 30. What’s the annual cost of not taking it?', '1 ÷ 99 × 365 ÷ 20 = 18.4%'), ('A supplier you’ve never used has sent 9 invoices, all between $4,900 and $4,990. The limit is $5,000. What do you do?', 'Hold them. Check that the supplier’s real, then see who approved them.'), ('Which is safer for Kestrel: checks or direct deposit?', 'Direct deposit, as long as bank detail changes are verified by phone.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 1 over 99, times 365, over 20, is 18.4 percent. Still more than most companies pay to borrow.

Question two. Nine invoices just below the limit isn't a coincidence. Stop the payments, check that the supplier exists, compare its address with your employees' addresses, and find out who's been approving them.

Question three. Direct deposit can't be altered or stolen from the mail. But it moves the risk to the bank details. We saw that in work-through 4B.

If you missed one, rewatch microteach 7.6.''')
recap('That’s lecture seven', ['Pay on time.', 'Take the discount.', 'Never pay twice.'], 'Lecture 8 · The production cycle', '''And that's lecture seven done.

Pay when it's due, not before, unless there's a discount. Take the discount. And check that you haven't paid it already.

Up to now, Kestrel's only bought and sold. Next time, it starts building a bike of its own, and somebody has to work out what one costs.

See you then.''')
