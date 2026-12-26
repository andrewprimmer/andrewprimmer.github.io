from wt_kit import *

deck('6A', 'Sell it, ship it, get paid', '6.1, 6.2, 6.3', 'Take two orders through the credit check, then follow one all the way to cash with every journal entry.')
cover('Order *to cash*', 'Two orders. One gets through.', [('LAKESIDE SPORTS', '$9,192'), ('NORTHFIELD', '$11,995')], '''Welcome to lecture six. This is work-through 6A.

Two orders have just come in. Lakeside Sports wants 8 road bikes, for $9,192. Northfield Outdoors wants 5 e-bikes, for $11,995. Any salesperson would be delighted with both.

Today we find out which one Kestrel should ship, and then we follow it all the way to cash in the bank. This goes with microteaches 6.1, 6.2 and 6.3.''')
plan('Check, ship, *collect*', [('Check', 'Can they pay us?', 'Microteach 6.2'), ('Ship', 'Move the goods, post the cost.', 'Microteach 6.3'), ('Collect', 'Bill it, then bank it.', 'Microteach 6.1')], '''Three moves.

First, check. Before anything leaves the building, is this customer good for the money?

Second, ship. The goods go out, and the cost gets posted.

Third, collect. We bill the customer, and then the cash arrives.

At each step I want you to ask two questions. What document is created? And what's the journal entry, if there is one?''')
tab('Step 1 · Check', 'Work out the *exposure*', 'lrr', '''November 3|Lakeside Sports|Northfield Outdoors
Already owes us|$8,200|$18,400
This order|$9,192|$11,995
=Exposure|?$17,392|?$30,395
Credit limit|$60,000|$30,000
Overdue|None|$6,400, due September 24
Decision|?Release|?Hold''', '''Step one, check. Credit exposure is what the customer already owes us, plus this new order. We compare that with their credit limit. Work out both, and decide: release or hold? Pause and try.

[Pause, then click to reveal each answer.]

Lakeside: $8,200 plus $9,192 is $17,392. The limit is $60,000, and nothing's overdue. Release it.

Northfield: $18,400 plus $11,995 is $30,395. The limit is $30,000. They're $395 over. The system blocks it automatically.

Now, $395 isn't much, and a sales rep would say so. But look at the next line. $6,400 of what they owe was due on September 24. Today is November 3. It's 40 days late. That's the real reason to hold.''', 'Exposure = what they owe + *this order*.', pause=True)
vs('Step 1 · Check', 'Who gets to *say yes?*', ('DANA, IN SALES', 'Can’t', 'She’s rewarded for selling. She shouldn’t also decide who’s a safe risk.'), ('MARCUS, IN CREDIT', 'Can', 'He calls Northfield: pay the $6,400 and the order goes *today*.'), '''So Northfield's order is on hold. Who can release it?

Not Dana. She took the order, and she's judged on her sales. That doesn't make her dishonest. It just makes her the wrong person to ask.

It's Marcus, the credit manager. And his job isn't to say no. It's to find a way to say yes safely. He rings Northfield and says: pay the $6,400 that's overdue, and we'll ship today. That brings their exposure down to $23,995, comfortably inside the limit.

The control protected the company, and it probably got an old debt paid too.''')
chain('Steps 2 and 3', 'Which steps hit the *ledger?*', [('Sales order', 'No entry', 'A promise. Nothing has changed hands.'), ('Shipment', 'Entry', 'The goods leave. Cost moves out of inventory.'), ('Invoice', 'Entry', 'They owe us. Revenue is recorded.'), ('Payment', 'Entry', 'Cash in. The debt is cleared.')], '''Lakeside's order is released, so let's follow it. There are four documents. Which of them create a journal entry? Pause and decide, yes or no, for each one.

[Pause, then click to reveal each answer.]

The sales order: no entry. It's a promise. Nothing's moved.

The shipment: yes. The goods have left, so inventory goes down.

The invoice: yes. The customer now owes us, and we've earned the revenue.

And the payment: yes. Cash comes in, and the debt's cleared.

People often forget the shipment. They remember the sale and forget the cost of the sale. In an ERP you can't forget, because the scan posts it for you.''', reveal=True, pause=True)
tab('Steps 2 and 3', 'Lakeside, *entry by entry*', 'llrr', '''Event|Account|Debit|Credit
Ship 8 bikes (cost $610)|?Cost of goods sold|?4,880|
^|>?Inventory||?4,880
Invoice at $1,149|?Accounts receivable|?9,192|
^|>?Sales revenue||?9,192
Lakeside pays|?Cash|?9,192|
|>?Accounts receivable||?9,192''', '''Now the entries. 8 road bikes. They cost Kestrel $610 each and they sell for $1,149. Write all three entries. Pause and try.

[Pause, then click to reveal the entries.]

When they ship: 8 times $610 is $4,880. Debit cost of goods sold, credit inventory.

When we invoice: 8 times $1,149 is $9,192. Debit accounts receivable, credit sales revenue.

When they pay: debit cash, credit accounts receivable, $9,192.

Receivables is back to zero, and the gross profit is $9,192 less $4,880, which is $4,312.

Four people were involved: sales, credit, the warehouse and the treasurer. No single person could sell to a friend, ship it and hide the debt.''', pause=True)
quiz([('Sam can only find 7 bikes. How much do we invoice?', '7 × $1,149 = $8,043. Bill what was shipped, not what was ordered.'), ('What’s the cost entry for those 7 bikes?', 'Dr Cost of goods sold 4,270, Cr Inventory 4,270.'), ('Goods were shipped and no invoice was sent. Which report finds it?', 'The shipped-but-not-billed report.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. We invoice what we shipped. 7 times $1,149 is $8,043. The eighth goes on back order.

Question two. 7 times $610 is $4,270. Debit cost of goods sold, credit inventory.

Question three. The shipped-but-not-billed report. We met it in work-through 2B.

If you missed one, rewatch microteach 6.3. Then open the Ledgerline simulator. Mission 1 lets you do this for real, as each of the four people. Mission 2 gives you a credit block to deal with.''')
recap('That’s 6A', ['Check them first.', 'Bill what shipped.', 'Four people, one sale.'], '6B · One price, two promises', '''That's 6A.

Check the customer before you ship, bill what you shipped, and keep the four jobs apart.

That was an easy sale: goods go out, revenue comes in. Next time we sell something harder. One price, for bikes and a year of servicing. How much of it can we count in December?

See you then.''')

deck('6B', 'One price, two promises', '6.4, 6.6', 'Split a bundle under ASC 606, then test whether year-end sales landed in the right year.')
cover('One price. *Two promises.*', 'Revenue recognition and cutoff.', [('CONTRACT', '$27,000'), ('EARNED IN DEC', '?')], '''Welcome back. This is work-through 6B.

On December 1, a hotel chain buys a fleet of e-bikes from Kestrel, with a year of servicing included. One contract, one price, $27,000. They want the invoice today.

It's a good way to end the year. But how much of that $27,000 belongs in December? This goes with microteaches 6.4 and 6.6.''')
plan('Split, time, *cut off*', [('Split', 'Two promises, two prices.', 'Microteach 6.4'), ('Time', 'When is each one earned?', 'Microteach 6.4'), ('Cut off', 'Is it in the right year?', 'Microteach 6.6')], '''Three moves.

First, split. We've made two promises, so we divide the price between them.

Second, time. Each promise is earned in its own time.

Third, cut off. We look at some other sales around December 31 and check that they're in the right year.''')
tab('Step 1 · Split', 'Five steps, *one contract*', 'll', '''ASC 606 step|For this contract
1 · Identify the contract|Signed December 1, with an agreed price
2 · Identify the promises|?The bikes, and 12 months of servicing
3 · Set the price|$27,000
4 · Allocate it|?By what each would cost on its own
5 · Recognize it|?Bikes on delivery. Servicing month by month.''', '''The rule is ASC 606, and it has five steps. I've filled in one and three. The contract's signed, and the price is $27,000. You do the others. What has Kestrel promised? How should we divide the price? And when is each part earned? Pause and try.

[Pause, then click to reveal each answer.]

Step two: there are two promises. The bikes, and a year of servicing. The hotel could buy either one without the other, so they're separate.

Step four: we divide the price in proportion to what each one would cost on its own.

Step five: the bikes are earned when they're delivered. The servicing is earned month by month as we provide it.''', pause=True)
tab('Step 1 · Split', 'Now *allocate* the $27,000', 'lrrr', '''Promise|Price on its own|Share|Allocated
E-bike fleet|$24,000|?80%|?$21,600
12 months of servicing|$6,000|?20%|?$5,400
=Total|$30,000|100%|?$27,000''', '''Bought separately, the bikes would be $24,000 and the servicing $6,000. That's $30,000. The hotel's paying $27,000, so it's getting a $3,000 discount. Allocate it. Pause and try.

[Pause, then click to reveal each answer.]

The bikes are 24 out of 30, which is 80 percent. 80 percent of $27,000 is $21,600.

The servicing is 20 percent: $5,400.

Check that they add back to $27,000. They do.

The tempting mistake is to put the whole discount on the servicing, and book $24,000 of bikes in December. That makes this year look better at the expense of next year. ASC 606 makes you share the discount out.''', 'The discount is *shared*. It isn’t all hung on the servicing.', pause=True)
tab('Step 2 · Time', 'December, *in the ledger*', 'llrr', '''Date|Account|Debit|Credit
Dec 1, bikes delivered|?Accounts receivable|?27,000|
|>?Sales revenue||?21,600
^|>?Contract liability||?5,400
Dec 31, one month served|?Contract liability|?450|
|>?Service revenue||?450''', '''Step two, time. The bikes are delivered on December 1 and we send the invoice. What are the entries on December 1, and on December 31 after one month of servicing? Pause and try.

[Pause, then click to reveal the entries.]

December 1: debit accounts receivable for the full $27,000. Credit sales revenue $21,600 for the bikes. And credit contract liability $5,400. That's the servicing we've been promised money for and haven't done yet. You may know it as deferred or unearned revenue.

December 31: one month's done. $5,400 divided by 12 is $450. Debit contract liability, credit service revenue.

So December's revenue is $21,600 plus $450: $22,050. The other $4,950 belongs to next year.''', 'December: *$22,050*. Still to earn: *$4,950*.', pause=True)
tab('Step 3 · Cut off', 'Is it in the *right year?*', 'lllrl', '''Sale|Left the dock|Terms|Amount|Booked in|
A|Dec 30|FOB shipping point|$9,192|Dec
B|Jan 2|FOB shipping point|$7,990|Dec
C|Dec 31, arrives Jan 3|FOB destination|$5,745|Dec
D|Dec 31|FOB shipping point|$2,360|Jan'''.replace('Booked in|\n', 'Booked in\n'), '''Step three, cutoff. Here are four more sales from the last few days of the year. For each one, look at when it left, look at the shipping terms, and decide whether it's in the right year.

A reminder. FOB shipping point means the goods belong to the customer as soon as they leave our dock. FOB destination means they're ours until they arrive.

Pause, and mark each one right or wrong. I'll go through them on the next slide.''', 'Shipping point: theirs when it *leaves*. Destination: theirs when it *arrives*.')
sort('Step 3 · Cut off', 'Right year, or *wrong year?*', [('A', 'Left Dec 30, booked December', 'RIGHT', 'Theirs on December 30.'), ('B', 'Left Jan 2, booked December: $7,990', 'WRONG', 'Too early. Take $7,990 *out* of December.'), ('C', 'Arrives Jan 3, booked December: $5,745', 'WRONG', 'FOB destination. Take $5,745 *out*.'), ('D', 'Left Dec 31, booked January: $2,360', 'WRONG', 'Too late. Put $2,360 *in*.')], '''Got your answers? Let's check.

[Click to reveal each answer.]

A left on December 30, shipping point. It's right.

B didn't leave until January 2, but it's booked in December. Wrong. Take out $7,990.

C left on December 31, but it's FOB destination, and it arrived on January 3. Wrong. Take out $5,745.

D left on December 31, shipping point, but it's booked in January. Wrong the other way. Put in $2,360.

So December's sales are overstated by $7,990 plus $5,745, less $2,360. That's $11,375.

Three of the four are wrong. When you see that many errors, ask whether somebody had a sales target to hit.''')
quiz([('At what date is the contract liability down to zero?', 'November 30 next year, after 12 months of servicing.'), ('What’s the balance after three months?', '$5,400 − (3 × $450) = $4,050'), ('Which document proves when the goods left?', 'The bill of lading, signed and dated by the carrier.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. The servicing runs for 12 months from December 1, so it's finished on November 30.

Question two. Three months at $450 is $1,350. $5,400 less $1,350 is $4,050.

Question three. The bill of lading. It's signed by the carrier, who's outside the company and has no reason to help anybody hit a sales target. That makes it good evidence.

If you missed one, rewatch microteach 6.4.''')
recap('That’s 6B', ['Split the price.', 'Earn it in time.', 'Check the dates.'], '6C · The payment that arrived twice', '''That's 6B.

Split the price between the promises, record each one when it's earned, and check the dates around year end.

So far, everybody who handled the money was honest. Next time, somebody isn't. $3,000 has gone missing, and every customer's account looks perfectly fine.

See you then.''')

deck('6C', 'Every account looks fine', '6.5, 6.6', 'Follow a lapping fraud payment by payment, prove it from the dates, and design it out.')
cover('Every account *looks fine*', 'How lapping works, and how to catch it.', [('STOLEN', '$3,000'), ('ACCOUNTS OVERDUE', '0')], '''Welcome to work-through 6C, the last one for lecture six.

$3,000 has been stolen from Kestrel Cycles. But if you look at the customers' accounts, there's nothing wrong. No one's overdue, or not by much. No one's complaining.

The person who did it is a temporary cashier, and the trick is called lapping. Today we follow the money, catch it, and make sure that it can't happen again. This goes with microteaches 6.5 and 6.6.''')
plan('Follow, prove, *prevent*', [('Follow', 'Who paid, and who got credit?', 'Microteach 6.5'), ('Prove', 'Two dates that don’t match.', 'Microteach 6.6'), ('Prevent', 'Take away the opportunity.', 'Microteach 6.5')], '''Three moves.

First, follow the money, payment by payment.

Second, prove it. It leaves one piece of evidence behind, and once you know where to look it's hard to miss.

Third, prevent it. We redesign the job so that it can't be done.''')
tab('Step 1 · Follow', 'Three customers *pay their bills*', 'llrl', '''Date|Check arrives from|Amount|What the cashier does
Nov 2|Summit Cycles|$3,000|*Steals it.* Posts nothing.
Nov 9|River City Bikes|$4,500|Posts $3,000 to Summit, $1,500 to River City
Nov 16|Lakeside Sports|$5,000|Posts $3,000 to River City, $2,000 to Lakeside''', '''Step one. The cashier opens the mail and also posts payments to the customers' accounts.

On November 2, a check for $3,000 arrives from Summit Cycles. The cashier steals it and posts nothing. In a week or two, Summit's account will look overdue, and somebody will ring them.

So on November 9, when River City sends $4,500, the cashier posts $3,000 of it to Summit. Summit's account is now clear. But River City's is $3,000 short.

So a week later, when Lakeside pays $5,000, $3,000 of that goes to River City. And now Lakeside is short.

It's called lapping, because each payment laps over the one before. It never ends. The cashier can't take a vacation.''')
tab('Step 1 · Follow', 'Who’s *short*, week by week?', 'lrrrr', '''After the posting on…|Summit|River City|Lakeside|Total short
Nov 2|$3,000|0|0|$3,000
Nov 9|?0|?$3,000|?0|?$3,000
Nov 16|?0|?0|?$3,000|?$3,000''', '''Let's see who looks short after each posting. On November 2, it's Summit, by $3,000. Fill in the next two rows. Pause and try.

[Pause, then click to reveal each answer.]

After November 9, Summit's fine and River City is $3,000 short.

After November 16, River City's fine and Lakeside is $3,000 short.

Now look at the last column. $3,000, $3,000, $3,000. The hole never gets any bigger or smaller. It just moves. If you check any one customer, you'll probably miss it. You'd have to be looking at the right customer in the right week.''', 'The hole never closes. *It just moves.*', pause=True)
two('Step 2 · Prove', 'Put *two dates* side by side', ('The bank’s deposit slips', 'llr', '''Deposited|Check from|Amount
Nov 9|River City|$4,500
Nov 16|Lakeside|$5,000'''), ('Kestrel’s customer accounts', 'llr', '''Posted|Credited to|Amount
Nov 9|Summit|$3,000
Nov 9|River City|$1,500
Nov 16|River City|$3,000
Nov 16|Lakeside|$2,000'''), '''Step two, prove it. On the left, what the bank says it received. On the right, what Kestrel's records say. Compare them. What's the same, and what isn't? Pause and look.

[Pause.]

The totals agree. $4,500 on November 9, on both sides. $5,000 on November 16, on both sides. So if you only compare totals, everything's fine.

But the names don't agree. The bank received one check, from River City, for $4,500. Kestrel's records show two customers paying that day. Summit didn't pay on the 9th. There's no Summit check in the bank at all.

That's the proof. Don't compare totals. Compare who paid with who got the credit.''', 'The totals agree. *The names don’t.*', pause=True)
grid('Step 3 · Prevent', 'Four ways to *shut the door*', [('1 · LOCKBOX', 'Never touch the checks', 'Customers pay the bank directly. The best fix of all.'), ('2 · SEPARATE', 'Split the job', 'Whoever opens the mail *can’t* post to accounts.'), ('3 · STATEMENTS', 'Let customers check', 'Mailed monthly, by somebody else. Customers will spot a late credit.'), ('4 · VACATION', 'Make them take it', 'Two weeks off. Lapping falls apart without daily care.')], '''Step three, prevent it. The cashier had one opportunity: handling the checks and keeping the records. Take away either half and lapping's impossible. Here are four ways.

A lockbox. Customers send payments straight to the bank, and the bank sends us a list. Nobody at Kestrel ever touches a check. Electronic payments do the same job.

Separate duties. One person opens the mail and lists the checks. Another posts the accounts.

Monthly statements, sent by somebody who isn't the cashier. Summit would have rung up and said "we paid that a week ago".

And mandatory vacation. That sounds odd, but lapping needs attention every single day. Two weeks away, with somebody else doing the job, and it falls apart.''')
quiz([('A customer’s check is dated May 1 and posted on May 18. What do you do next?', 'Look at whose check was deposited on May 18, and who else was credited.'), ('Why won’t a bank reconciliation find lapping?', 'The totals agree. Money banked equals money posted.'), ('The cashier hasn’t had a day off in two years. Why does that matter?', 'It could be dedication. It’s also a classic warning sign. Cover the job for a week.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 17 days is a long time to post a check. Look at the deposit on May 18, and see whether the names on the checks match the names that got the credit.

Question two. The bank reconciliation compares totals, and the totals agree. After the first theft, every dollar banked is posted to somebody. The first check never reached the bank or the books, so there's nothing to reconcile.

Question three. It might be nothing. But it's one of the classic warning signs. You don't accuse anybody. You arrange for somebody to cover the job for a week, and you look.

If you missed one, rewatch microteach 6.5.''')
recap('That’s lecture six', ['Totals can agree.', 'Names can’t lie.', 'Split the job.'], 'Lecture 7 · The expenditure cycle', '''And that's lecture six done, and the revenue cycle.

Totals can agree while the names don't, so check who paid against who got the credit. And better still, never let one person hold both the checks and the records.

Next time we turn round and look at the other side: buying things and paying for them. It's where most of the money leaves, so it's where most of the thieves go.

See you then.''')
