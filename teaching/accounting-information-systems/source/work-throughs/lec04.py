from wt_kit import *

deck('4A', 'One scan, five updates', '4.1, 4.3', 'Follow one delivery through an ERP and see which records and journal entries it creates by itself.')
cover('One scan. *Five updates.*', 'What an ERP does with a delivery.', [('DELIVERED', '200 locks'), ('KEYED IN', 'Once')], '''Welcome to lecture four. This is work-through 4A.

A truck pulls up at Kestrel Cycles with 200 bike locks. Sam scans them in. That's the only thing anybody does. A second later, five different parts of the company have been updated, and a journal entry has been posted.

Today we follow that one scan. This goes with microteaches 4.1 and 4.3.''')
plan('Before, during, *after*', [('Before', 'Who used to key it in?', 'Microteach 4.1'), ('During', 'What does one scan update?', 'Microteach 4.3'), ('After', 'Clear GR/IR to zero.', 'Microteach 4.3')], '''Three moves.

First, before. How did this work without an ERP?

Second, during. What does the scan update, and what does it post to the ledger?

Third, after. The supplier's invoice arrives, we pay it, and a strange little account called GR/IR goes back to zero.''')
vs('Before', 'Same delivery, *two worlds*', ('SEPARATE SYSTEMS', '4 times', 'Warehouse sheet, purchasing file, stock system, ledger. Four chances to type 200 as 2000.'), ('ONE ERP', '1 time', 'Sam scans it. Every department reads the *same record*.'), '''Before Kestrel had an ERP, every department had its own system. Sam wrote the delivery on a sheet. Purchasing typed it into their file, so they'd know the order had arrived. Someone else updated the stock system. And at the end of the month, accounting keyed it into the ledger.

That's the same number, typed four times. Four chances to type 200 as 2,000. And for a few weeks at a time, the four systems disagreed.

With an ERP there's one shared database. Sam scans the delivery once, and everybody reads the same record.''')
sort('During', 'What does *each module* learn?', [('1', '450 locks on hand, up from 250', 'INVENTORY', 'Stock is right straight away.'), ('2', 'The purchase order is now complete', 'PURCHASING', 'No need to chase the supplier.'), ('3', '200 more locks can be promised', 'SALES', 'Dana can take the order.'), ('4', 'Expect an invoice for $3,600', 'PAYABLES', '200 locks at $18.'), ('5', 'A journal entry, posted by itself', 'GENERAL LEDGER', 'Nobody typed a debit.')], '''Here's what the scan did. Kestrel had 250 locks and has just received 200 more, at $18 each. Which module, or part of the ERP, cares about each of these? Pause and try.

[Pause, then click to reveal each answer.]

Stock going from 250 to 450 is the inventory module.

The purchase order being complete is purchasing. Priya doesn't have to ring the supplier.

Being able to promise 200 more locks is sales.

Expecting an invoice for $3,600 is accounts payable. 200 times $18.

And the journal entry is the general ledger. That's the one we care about most, so let's look at it.''')
tab('During', 'The entry *nobody typed*', 'llrr', '''Event|Account|Debit|Credit
Goods receipt|?Inventory|?3,600|
^|>?GR/IR clearing||?3,600''', '''What should that entry be? Inventory has gone up by $3,600, so that's the debit. But what's the credit? We haven't had the supplier's invoice yet, so we can't put it in accounts payable. Pause and have a guess.

[Pause, then click to reveal the entry.]

Debit inventory $3,600. Credit an account called GR/IR clearing.

GR/IR stands for goods receipt, invoice receipt. It's a waiting room. The goods have arrived and the invoice hasn't, so the amount waits there. It's a liability, because we do owe somebody for these locks. We just don't have the bill yet.''', 'GR/IR = goods receipt / invoice receipt. *A waiting room.*', pause=True)
tab('After', 'Now *clear* the waiting room', 'llrrr', '''Event|Account|Debit|Credit|GR/IR balance
Goods receipt|Inventory|3,600||
^|>GR/IR clearing||3,600|3,600 Cr
Invoice arrives|?GR/IR clearing|?3,600||?0
^|>?Accounts payable||?3,600|
We pay it|?Accounts payable|?3,600||
|>?Cash||?3,600|?0''', '''Two more events. The invoice arrives, and then we pay it. Write both entries. Pause and try.

[Pause, then click to reveal the entries.]

When the invoice arrives, the amount can leave the waiting room. Debit GR/IR $3,600, credit accounts payable $3,600. GR/IR is back to zero.

When we pay, debit accounts payable and credit cash.

So look at what an accountant can do with this. If GR/IR isn't zero at the end of the month, something's waiting. A credit balance means that goods have arrived and we haven't been billed. A debit balance means that we've been billed for something that hasn't arrived. That one deserves a phone call.''', pause=True)
quiz([('At month end, GR/IR has a $5,040 credit balance. What does that mean?', 'Goods worth $5,040 have arrived, but the invoice hasn’t.'), ('Sam scans 200, but only 180 were on the truck. What’s wrong now?', 'Everything: stock, purchasing, sales, payables and the ledger.'), ('Which module would record hiring a new driver?', 'HR, sometimes called human capital management.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. A credit balance means the goods are here and the bill isn't.

Question two. This is the other side of integration. If Sam scans the wrong number, it's wrong everywhere, instantly. An ERP spreads good data quickly, and it spreads bad data just as quickly. That's why we count before we scan.

Question three. Human resources, or HCM.

If you missed one, rewatch microteach 4.3. And if you want to post one of these yourself, open the Ledgerline simulator and try Mission 3.''')
recap('That’s 4A', ['Enter it once.', 'It posts itself.', 'Check GR/IR.'], '4B · The email from the freight company', '''That's 4A.

One scan, five updates, and an entry that nobody typed. It's wonderful when the data's right.

Which brings us to next time. What happens when one record, just one, is changed by the wrong person? An email has arrived from the freight company, and they say they've changed banks.

See you then.''')

deck('4B', 'The email from the freight company', '4.4', 'Decide what to do with an email asking you to change a supplier’s bank account.')
cover('“We’ve *changed banks*”', 'Protecting master data.', [('NEXT PAYMENT', '$2,350'), ('AT RISK', '$28,200')], '''Welcome back. This is work-through 4B.

It's Tuesday morning. An email arrives in accounts payable. The freight company has changed banks, and they'd like you to update their details before this week's payment.

It looks completely ordinary. It might be. Today you decide. This goes with microteach 4.4, on master data and transaction data.''')
plan('Sort, inspect, *decide*', [('Sort', 'Master data or transaction data?', 'Microteach 4.4'), ('Inspect', 'Read the email like an auditor.', 'Microteach 4.4'), ('Decide', 'Follow the safe path.', 'Microteach 4.4')], '''Three moves.

First, we sort data into two kinds, because the kind that's under attack here is special.

Second, we inspect the email.

Third, we decide what to do, in the right order.''')
sort('Step 1 · Sort', 'Master or *transaction*?', [('1', 'Midwest Freight Lines’ bank account', 'MASTER', 'Set up once, used every time.'), ('2', 'October’s freight invoice, $2,350', 'TRANSACTION', 'One event, on one date.'), ('3', 'The selling price of a helmet', 'MASTER', 'Every helmet sale uses it.'), ('4', 'Summit Cycles’ credit limit', 'MASTER', 'Checked on every order.'), ('5', 'Payment 151, made October 26', 'TRANSACTION', 'It happened once.')], '''Step one. Master data is the stuff that stays put: customers, suppliers, products, prices. Transaction data is what happens: orders, invoices, payments. Pause and sort these five.

[Pause, then click to reveal each answer.]

The bank account is master data. It's set up once, and every payment uses it.

October's invoice is a transaction. The price of a helmet is master data. So is a credit limit. And a payment is a transaction.

Here's why it matters. If you get one invoice wrong, one invoice is wrong. If you get one bank account wrong, every payment from now on goes to the wrong place.''')
memo('Step 2 · Inspect', 'What’s *wrong* with this?', ['#From: accounts@midwest-freightlines-pay.com', '#Subject: URGENT: updated remittance details', 'Hello team, we have moved to a new bank. Please update our account before Thursday’s payment run so that your deliveries are not held up.', 'Our phones are down today, so please confirm by replying to this email. The new account details are attached.', 'Regards, Midwest Freight Accounts'], '''Step two. Here's the email. Let me read it.

"Hello team, we have moved to a new bank. Please update our account before Thursday's payment run so that your deliveries are not held up. Our phones are down today, so please confirm by replying to this email. The new account details are attached."

Find at least three things that bother you. Pause and try.

[Pause.]

One, the address. It's midwest-freightlines-pay.com. Is that the domain they've always used? Anybody can register a web address that looks close.

Two, the pressure. "Urgent", "before Thursday", "deliveries held up". It's trying to get you to act before you think.

Three, and this is the big one: "our phones are down, so reply to this email". They're steering you away from the one check that would catch them.

This has a name: business email compromise.''', pause=True)
tab('What’s at stake', 'One record. *How much money?*', 'lrr', '''If we change the account and nobody notices for…|Payments|Lost
One month|1|$2,350
Three months|?3|?$7,050
A year|?12|?$28,200''', '''So what's at stake? Kestrel pays this company about $2,350 a month. If we change the account and it's a fraud, how much do we lose in three months? In a year? Pause and work it out.

[Pause, then click to reveal each answer.]

Three months is $7,050. A year is $28,200.

You might think somebody would notice sooner. And they would, because the real freight company will start asking why it hasn't been paid. But that usually takes a month or two. By then the first payments have been moved on, and they're very hard to get back.

And of course we'd still owe the real company its money. We'd pay twice.''', 'And we’d *still owe* the real company.', pause=True)
chain('Step 3 · Decide', 'The *safe path*', [('1', 'Stop', 'Don’t reply, click or open the attachment.'), ('2', 'Call', 'Use the number *already in the system*, not one from the email.'), ('3', 'Second person', 'One asks for the change. Another approves it.'), ('4', 'Log', 'Record who, when and how it was checked.')], '''Step three. What do we do? Pause and put your own steps in order.

[Pause, then click to reveal each step.]

First, stop. Don't reply to it, don't click anything, don't open the attachment.

Second, call. Look up the phone number that's already in the vendor's record, and ring that. Never use a number from the email itself, because the person who answers it will happily confirm everything.

Third, if it's real, a second person approves the change. The clerk who asked for it can't also approve it.

Fourth, log it. Who asked, who called, who approved, and when.

If the real company says "we haven't changed anything", you've just saved $28,200 with a two-minute phone call. Then tell your IT team and your bank.''', reveal=True, pause=True)
quiz([('The email has the company’s real logo and the right contact name. Safe?', 'No. Both are easy to copy. Call the number on file.'), ('Grace asks for the change and also approves it. What’s broken?', 'Segregation of duties. A second person must approve.'), ('The change turns out to be real. Was the phone call a waste?', 'No. That’s what a control looks like when nothing’s wrong.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Logos and names prove nothing. They're on the company's website. Call the number on file.

Question two. Segregation of duties. One person can't both ask for the change and approve it.

Question three. It wasn't a waste. Most of the time a control finds nothing wrong, and that's fine. You're paying for the one time that it does.

There's another email like this in the Ledgerline simulator. It's Mission 5. Go and see what you decide.''')
recap('That’s 4B', ['Stop.', 'Call the old number.', 'Two people.'], '4C · Ready to go live?', '''That's 4B.

Stop, call the number that you already had, and get a second person to approve it.

Next time, we go back to the week Kestrel switched its ERP on. All the old balances had to be moved across. Two of them didn't match, and it was Alex's job to work out why before Monday.

See you then.''')

deck('4C', 'Ready to go live?', '4.2, 4.5, 4.6', 'Reconcile balances moved from the old system, then decide whether the company should go live.')
cover('Ready to *go live?*', 'Moving to a new ERP without losing anything.', [('OLD SYSTEM', '$62,900'), ('NEW SYSTEM', '$56,500')], '''Welcome to work-through 4C, the last one for lecture four.

It's the weekend before Kestrel Cycles goes live on its new ERP. All the balances have been copied over. In the old system, customers owe $62,900. In the new one, they owe $56,500. On Monday, everybody starts using the new one.

Do we go live or not? This goes with microteaches 4.2, 4.5 and 4.6.''')
plan('Tie out, track down, *decide*', [('Tie out', 'Compare old and new.', 'Microteach 4.6'), ('Track down', 'Explain every difference.', 'Microteach 4.6'), ('Decide', 'Go, wait, or go in stages?', 'Microteaches 4.5, 4.6')], '''Three moves.

First, tie out. We compare the old balances with the new ones, line by line.

Second, track down. For anything that doesn't match, we find out exactly why.

Third, decide. Go live, wait, or go in stages.

This is a job accountants really do on ERP projects. No one else can sign off that the numbers are right.''')
tab('Step 1 · Tie out', 'Does it *match?*', 'lrrr', '''Balance|Old system|New ERP|Difference
Cash|$185,000|$185,000|?0
Accounts receivable|$62,900|$56,500|?− $6,400
Inventory|$64,750|$64,750|?0
Equipment, net|$72,000|$72,000|?0
Accounts payable|$26,830|$47,830|?+ $21,000''', '''Step one. Here are five balances. Old system on the left, new one on the right. Work out the differences. Pause and try.

[Pause, then click to reveal each answer.]

Cash matches. Receivables are $6,400 too low. Inventory matches. Equipment matches. And payables are $21,000 too high.

Three out of five match. That's not good enough. You can't say "it's mostly right" about a balance sheet.

But don't panic either. Two differences, and both of them are round, whole amounts. That's a clue. A round difference is usually one or two whole documents, and not hundreds of small errors.''', pause=True)
two('Step 2 · Track down', 'Find the *documents*', ('Receivables, old system', 'llr', '''Invoice|Customer|Amount
281|Northfield Outdoors|$6,400
294|River City Bikes|$11,400
298|Northfield Outdoors|$12,000
301|Summit Cycles|$12,500
306|River City Bikes|$12,400
309|Lakeside Sports|$8,200'''), ('Payables, new ERP', 'llr', '''Invoice|Supplier|Amount
AFW-5531|Apex Frame Works|$21,000
AFW-5531|Apex Frame Works|$21,000
MFL-30984|Midwest Freight|$2,350
VC-44120|Velo Components|$3,480
=Total||$47,830'''), '''Step two. Here's the detail. On the left, the open customer invoices in the old system. On the right, the open supplier invoices in the new one. Find what caused each difference. Pause and look.

[Pause.]

Receivables first. We're missing $6,400, and there's an invoice for exactly $6,400: number 281, Northfield Outdoors. It's the oldest one on the list, from August. The conversion only picked up invoices from September onward. So the program had a date filter in it that nobody mentioned.

Now payables. We've got $21,000 too much. AFW-5531, from Apex, is there twice. The file was loaded, something failed, and somebody loaded it again.

Think about what those would have done on Monday. We'd never have collected $6,400 from Northfield, and we might have paid Apex $21,000 twice.''', '281 was *left behind*. AFW-5531 was *loaded twice*.', pause=True)
tab('Step 2 · Track down', 'Counts first, *then dollars*', 'lrrl', '''Check|Old|New|What it proves
Number of open customer invoices|6|?5|?One is missing
Total owed by customers|$62,900|$56,500|?It’s worth $6,400
Number of open supplier invoices|3|?4|?One is extra
Total owed to suppliers|$26,830|$47,830|?It’s worth $21,000''', '''There's a quicker way to find that. Before you compare dollars, compare counts. Pause and count the invoices on the last slide. How many should be in the new system?

[Pause, then click to reveal each answer.]

Six customer invoices in the old system, five in the new. One's missing. Three supplier invoices in the old system, four in the new. One's extra.

A count tells you what kind of problem you've got before you start looking. If the counts match and the dollars don't, you know that an amount was changed. If the counts don't match, you're looking for a whole document.

We'll meet this idea again in lecture twelve, where it's called a record count.''', pause=True)
grid('Step 3 · Decide', 'Go or *wait?*', [('DATA', 'Not ready', 'Two differences. We know why, and they’re *two hours* to fix.'), ('PEOPLE', 'Ready', 'All seven users have finished their training.'), ('TESTING', 'Ready', 'Order to cash and procure to pay have both been run start to finish.'), ('FALLBACK', 'Ready', 'The old system stays available to look things up for 90 days.')], '''Step three. Do we go live on Monday? Here's the checklist: data, people, testing and a fallback. Pause and make your decision before I give you mine.

[Pause.]

My answer is a conditional yes. Fix the two differences today. Then run the whole tie-out again, all five balances, and not only the two that were wrong, because a fix can break something else. If everything's zero, go. If it isn't, wait a week.

A week's delay costs money and it's embarrassing. Going live with wrong data costs more. In 1999, Hershey went live with three new systems at once, just before Halloween, and couldn't ship candy it had sitting in its warehouses. The famous failures are rarely about bad software. They're about data, training and timing.''')
vs('Step 3 · Decide', 'All at once, or *in stages?*', ('BIG BANG', '1 weekend', 'Everything switches together. Quick, but if it goes wrong, it *all* goes wrong.'), ('PHASED', '6 months', 'Finance, then purchasing, then sales. Safer, but you need *temporary links* between old and new.'), '''One more decision, which is usually made much earlier. Do you switch everything over in one weekend, or go in stages?

One weekend is called a big bang. It's quick, and you only do it once. But there's nowhere to hide.

In stages is called phased. You might start with finance, then purchasing, then sales. It's safer, and you learn as you go. But for six months, half the company is on the old system and half's on the new one, and somebody has to build and check the links between them.

Kestrel has one site and seven users, so a big bang is reasonable. For a manufacturer with 30 plants, it would be a brave choice.''')
quiz([('The counts match, but the dollars are $90 out. What do you look for?', 'An amount that was changed or mistyped. No document is missing.'), ('A hospital with 12 sites is replacing its ERP. Big bang or phased?', 'Phased. Too much is at stake to risk it all in one weekend.'), ('With a cloud ERP, who looks after the servers?', 'The vendor. But you’re still responsible for your own data and who can use it.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Same number of documents, different total. So one of the amounts is wrong. And 90 divides by 9, which often means that two digits have been swapped. We'll come back to that in lecture twelve.

Question two. Phased. A hospital can't have everything stop at once.

Question three. In the cloud, the vendor runs the servers. But your data and your users are still your responsibility.

If you missed one, rewatch microteach 4.6.''')
recap('That’s lecture four', ['Count it.', 'Total it.', 'Then go live.'], 'Lecture 5 · The ERP landscape', '''And that's lecture four done.

Count the records, compare the totals, explain every difference, and only then go live.

But how did Kestrel choose that system in the first place? There are dozens of ERPs, and every salesperson says theirs is perfect. Next time, we go shopping.

See you then.''')
