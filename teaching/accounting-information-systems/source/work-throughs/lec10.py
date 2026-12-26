from wt_kit import *

deck('10A', 'Design the account code', '10.1, 10.2', 'Replace a long list of accounts with a short segmented code, use it, and read a report from it.')
cover('144 accounts, or *16 codes?*', 'Designing a chart of accounts.', [('THE LONG WAY', '144'), ('THE SHORT WAY', '16')], '''Welcome to lecture ten. This is work-through 10A.

Kestrel has opened a second branch, in Duluth. The owner wants to see sales by branch, by department and by product. One way to do that is to open 144 separate accounts. The other way needs 16 short codes.

Today we design the short way. This goes with microteaches 10.1 and 10.2.''')
plan('Design, code, *ask*', [('Design', 'Choose the segments.', 'Microteach 10.2'), ('Code', 'Use them on five events.', 'Microteach 10.2'), ('Ask', 'Get answers back out.', 'Microteach 10.2')], '''Three moves.

First, design. We decide which questions the owner will ask, and give each one its own segment of the code.

Second, code. We use it on five ordinary events.

Third, ask. We see how easily the answers come back out.''')
tab('Step 1 · Design', 'One *segment* for each question', 'llll', '''Segment|Question it answers|Codes|How many
Account|What is it?|4000 Sales, 5000 Cost of goods, 6000 Wages…|8
Department|Who’s responsible?|10 Sales, 20 Warehouse, 30 Office|3
Branch|Where?|MSP Minneapolis, DUL Duluth|2
Product|Which line?|BK Bikes, AC Accessories, 00 None|3''', '''Step one, design. Don't start with numbers. Start with the questions that people will ask. What is it? Who's responsible? Where did it happen? Which product line? Each question gets one segment.

So a code looks like this: 4000, 10, DUL, BK. Sales, by the sales department, in Duluth, of bikes.

Now, how many separate accounts would you need if you didn't have segments? It's 8 times 3 times 2 times 3. That's 144. With segments, you only keep 8 plus 3 plus 2 plus 3. That's 16.

And if Kestrel opens a third branch, the long way needs 72 more accounts. The short way needs one more code.''', '8 × 3 × 2 × 3 = *144 accounts*. But 8 + 3 + 2 + 3 = *16 codes*.', size=29)
tab('Step 2 · Code', 'Code these *five events*', 'll', '''Event|Account - Department - Branch - Product
Bikes sold from the Duluth branch|?4000 - 10 - DUL - BK
Cost of helmets shipped from Minneapolis|?5000 - 20 - MSP - AC
Wages for the Duluth sales team|?6000 - 10 - DUL - 00
Rent on the Minneapolis office (6100)|?6100 - 30 - MSP - 00
Locks sold in Minneapolis|?4000 - 10 - MSP - AC''', '''Step two. Code these five. Rent is account 6100. If a segment doesn't apply, use zeros. Pause and try.

[Pause, then click to reveal each answer.]

Bikes sold from Duluth: 4000, 10, DUL, BK.

The cost of helmets shipped from Minneapolis: 5000, 20 for the warehouse, MSP, AC.

Wages for the Duluth sales team: 6000, 10, DUL. Which product? None. They sell everything, so 00. Don't force a segment to say something that isn't true.

Rent on the Minneapolis office: 6100, 30, MSP, 00.

And locks sold in Minneapolis: 4000, 10, MSP, AC.

A good system helps here. It'll only offer valid combinations. Nobody should be able to post rent to the bikes product line by accident.''', pause=True)
two('Step 3 · Ask', 'Now *ask it questions*', ('November, from the ledger', 'lr', '''Code|Amount
4000-10-MSP-BK|$57,500
4000-10-MSP-AC|$10,900
4000-10-DUL-BK|$24,000
4000-10-DUL-AC|$4,000'''), ('The owner asks', 'lr', '''Question|Answer
Total sales?|?$96,400
Sales in Duluth?|?$28,000
Sales of accessories?|?$14,900
Duluth’s share?|?29%'''), '''Step three. Here are November's four sales lines. The owner asks four questions. Pause and answer them.

[Pause, then click to reveal each answer.]

Total sales: add them all, $96,400.

Sales in Duluth: pick the DUL lines. $24,000 plus $4,000 is $28,000.

Accessories: pick the AC lines. $10,900 plus $4,000 is $14,900.

And Duluth's share is 28,000 over 96,400, which is 29 percent.

Nobody set up a special "Duluth accessories report". The data was recorded once, with four labels on it, and we can slice it along any of them.''', pause=True)
sort('Watch out', 'Good segment, or *bad idea?*', [('1', 'A segment for the branch', 'GOOD', 'It’s stable, and used on every report.'), ('2', 'A segment for each customer', 'BAD', 'That belongs in the receivables subledger.'), ('3', 'Leaving gaps: 4000, 4100, 4200', 'GOOD', 'Room for new accounts later.'), ('4', 'An account called “Miscellaneous”', 'BAD', 'It fills up with whatever people can’t be bothered to code.')], '''Before you go and design your own, a few warnings. Good idea, or bad? Pause and decide.

[Pause, then click to reveal each answer.]

A segment for the branch: good. It doesn't change often, and everybody uses it.

A segment for each customer: bad. The customer's already recorded in the receivables subledger. If you put it in the ledger as well, you'll have thousands of codes and two versions of the truth.

Leaving gaps in the numbers: good. You'll need them.

An account called Miscellaneous: bad. Within six months it'll be the fifth-largest expense in the company, and nobody will be able to say what's in it.''')
quiz([('Code this: wages for the Minneapolis warehouse team.', '6000 - 20 - MSP - 00'), ('Kestrel adds a product line, Clothing. What changes?', 'One new product code. No new accounts.'), ('Account 1200 is inventory. Asset, liability or expense?', 'Asset. In this chart, the 1000s are assets.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 6000 for wages, 20 for the warehouse, MSP, and 00 because they pack everything.

Question two. One new code in the product segment. That's all. Every existing account can use it straight away.

Question three. It's an asset. In most charts, the first digit tells you the type: 1 for assets, 2 for liabilities, 3 for equity, 4 for revenue, and 5 and up for expenses.

If you missed one, rewatch microteach 10.2.''')
recap('That’s 10A', ['Start with questions.', 'One segment each.', 'Leave some gaps.'], '10B · Which entries would you test?', '''That's 10A.

Start with the questions, give each one a segment, and leave some gaps for later.

A good chart of accounts gives every entry a home. But some entries don't belong anywhere. Next time, you're the auditor, and two entries in the journal have turned a loss into a profit.

See you then.''')

deck('10B', 'Which entries would you test?', '10.3', 'Score five journal entries for red flags, choose which to test, and see what they did to profit.')
cover('Which entries would *you test?*', 'Red flags in the journal.', [('REPORTED PROFIT', '$52,000'), ('WITHOUT TWO ENTRIES', '− $16,400')], '''Welcome back. This is work-through 10B.

We're leaving Kestrel for a few minutes. You've just joined an audit firm, and your client is a competitor, Blue Heron Bikes. It's reported a profit of $52,000. Take out two journal entries, and it's a loss.

The system posted thousands of entries this year. You can't test them all. Today we work out which ones deserve your time. This goes with microteach 10.3.''')
plan('Flag, choose, *follow*', [('Flag', 'What makes an entry risky?', 'Microteach 10.3'), ('Choose', 'Score five of them.', 'Microteach 10.3'), ('Follow', 'What did they do to profit?', 'Microteach 10.3')], '''Three moves.

First, flag. What makes a journal entry risky?

Second, choose. We score five entries and pick the ones to test.

Third, follow. We trace what they did to the profit.''')
grid('Step 1 · Flag', 'Six *red flags*', [('1', 'Manual', 'A person typed it, not the system.'), ('2', 'Odd time', 'Late at night, or on a weekend.'), ('3', 'Senior author', 'Somebody who doesn’t normally post.'), ('4', 'Period end', 'Right before the books close.'), ('5', 'Round amount', 'Exactly $50,000.00.'), ('6', 'No support', 'No document, or a vague description.')], '''Step one. Here are six red flags.

It's manual, so a person typed it. The system posted most of the others from real documents.

It's at an odd time. Late at night, or on a weekend.

The author's senior. Controllers and CFOs don't normally post entries. They review them.

It's right at the end of the period, when people know whether they've hit the target.

It's a round amount. Real invoices are rarely exactly $50,000.

And there's no support, or a vague description, like "per management".

None of these proves anything. Plenty of honest entries have one or two. We're looking for the ones with four or five.''')
tab('Step 2 · Choose', 'Five entries. *Count the flags.*', 'llllr', '''Entry|What it says|Who and when|Support|Flags
602|Reclassify postage, $312.50|Clerk, Thu Nov 12, 2:15 pm|Receipt|?1
611|Depreciation, $1,000|System, Mon Nov 30|Schedule|?2
614|Dr Receivables, Cr Sales, $50,000|Controller, Sat Nov 28, 11:40 pm|“Per mgmt”|?6
617|Accrue electricity, $1,850|Clerk, Mon Nov 30, 10:05 am|Meter reading|?2
620|Dr Accrued liabilities, Cr Sales, $18,400|CFO, Mon Nov 30, 9:50 pm|None|?5''', '''Step two. Here are five entries. Go through the six flags for each one and count how many it has. Pause and try. This one's worth a few minutes.

[Pause, then click to reveal each answer.]

602 is manual, and that's all. One.

611 was posted by the system. It's at period end and it's a round amount. Two. But depreciation is the same every month, so that's expected.

614. Manual, Saturday night at twenty to midnight, posted by the controller, two days before period end, exactly $50,000, and the only support is "per management". All six.

617 is manual and at period end. Two. But there's a meter reading.

620 is manual, at ten to ten at night, by the CFO, at period end, with no support. Five.

If you got a slightly different count, that's fine. The ranking's what matters.''', size=26, pause=True)
vs('Step 2 · Choose', 'Now look at the *accounts*', ('617 · THE ACCRUAL', 'Normal', 'Dr Utilities expense, Cr Accrued liabilities. It makes profit *lower*. You’d expect this pair every month.'), ('620 · THE STRANGE PAIR', 'Not normal', 'Dr Accrued liabilities, Cr *Sales*. A bill we owe has become revenue.'), '''Flags are one test. Here's a better one: do these two accounts belong together?

Entry 617 debits an expense and credits a liability. We used some electricity and haven't had the bill. That happens every month.

Entry 620 debits accrued liabilities and credits sales. Say it out loud. "We owed somebody $18,400. Now we don't, and it's revenue." When does that happen? A sale comes from a customer. It ought to be receivables or cash on the other side.

Auditors run a query for exactly this: show me every entry that credits revenue where the debit isn't cash, receivables or a contract liability. On a good day, it comes back empty.''')
tab('Step 3 · Follow', 'What did they do to *profit?*', 'lrr', '''Blue Heron Bikes|As reported|Without 614 and 620
Sales|$680,400|?$612,000
Costs and expenses|$628,400|$628,400
=Profit|$52,000|?*− $16,400*''', '''Step three. Take out entries 614 and 620. What's left? Pause and work it out.

[Pause, then click to reveal each answer.]

$50,000 plus $18,400 is $68,400. Sales drop from $680,400 to $612,000. Costs don't change. So a $52,000 profit becomes a $16,400 loss.

That's two entries, out of thousands.

Be careful with your next sentence, though. You haven't proved fraud. You've found two entries with no support that change a loss into a profit. You ask for the documents. You look at who approved them. And you check whether they were reversed in December, because entries like these often are.''', 'Two entries. *A loss became a profit.*', pause=True)
quiz([('A $10,000 entry is posted by the system on a Sunday. Is it a concern?', 'Not by itself. Systems run on Sundays. Check that it’s a scheduled job.'), ('Which is riskier: Dr Rent, Cr Cash, or Dr Inventory, Cr Sales?', 'Dr Inventory, Cr Sales. Buying stock doesn’t earn revenue.'), ('What’s the best preventive control over manual entries?', 'One person prepares it, another approves it, and the support is attached.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Not by itself. The system doesn't have weekends. Just check that it's a scheduled job.

Question two. Debit inventory, credit sales is a very strange pair. You don't earn revenue by having stock.

Question three. Two people and a document. The system can insist on it: no attachment, no approval, no posting. And nobody approves their own entry, including the CFO.

If you missed one, rewatch microteach 10.3.''')
recap('That’s 10B', ['Count the flags.', 'Check the pair.', 'Ask for support.'], '10C · Close it in five days', '''That's 10B.

Count the flags, check whether the two accounts belong together, and ask for the support. A flag's a reason to look. It isn't a verdict.

Next time we're back at Kestrel, where it's the first of December and Alex wants the books closed in five days. It used to take seven.

See you then.''')

deck('10C', 'Close it in five days', '10.4, 10.6', 'Reconcile receivables, post four closing entries, and find which tasks really control how long the close takes.')
cover('Close it in *five days*', 'The month-end close.', [('BEFORE', '$23,200'), ('AFTER', '$19,210')], '''Welcome to work-through 10C, the last one for lecture ten.

It's December 1. November's over, and the ledger says that Kestrel made $23,200. That number's wrong. It isn't fraud, and nobody's made a mistake. It's just that the month isn't finished until we've closed it.

Today we close November. We'll end up at $19,210, and we'll do it in five days when it used to take seven. This goes with microteaches 10.4 and 10.6.''')
plan('Agree, adjust, *speed up*', [('Agree', 'Subledger to ledger.', 'Microteach 10.4'), ('Adjust', 'Four entries.', 'Microteach 10.4'), ('Speed up', 'Find what’s holding us back.', 'Microteach 10.4')], '''Three moves.

First, agree. The detailed records have to match the ledger.

Second, adjust. We post what happened in November that nobody's recorded yet.

Third, speed up. We find out which tasks are really holding us back.''')
tab('Step 1 · Agree', 'Does the detail *match the total?*', 'lrl', '''Accounts receivable, November 30|Amount|
General ledger control account|$62,900|One number
Customer accounts, added up|$61,900|Every customer’s balance
=Difference|?$1,000|?The ledger is higher
What we found|?$1,000|?A payment posted to the customer, and not to the ledger'''.replace('2026|Amount|\n','2026|Amount|\n').replace('30|Amount|\n', '30|Amount|What it is\n'), '''Step one. The ledger has one number for everything that customers owe: $62,900. That's the control account. The receivables subledger has the detail, customer by customer, and it adds up to $61,900. They should be the same. What's the difference, and what could cause it? Pause and think.

[Pause, then click to reveal each answer.]

$1,000, and the ledger's higher. So something reduced a customer's balance and never reached the ledger.

We found it. A customer paid $1,000, and somebody posted it to the customer's account by hand and forgot the ledger. The fix is to debit cash and credit accounts receivable for $1,000.

In a proper ERP this can't normally happen, because one posting updates both. That's a good reason to block manual entries to control accounts.''', pause=True)
tab('Step 2 · Adjust', 'What *isn’t in there* yet?', 'llrr', '''What happened in November|Account|Debit|Credit
Freight used, no bill yet: $2,350|?Freight expense|?2,350|
^|>?Accrued liabilities||?2,350
Equipment wore out: $1,000|?Depreciation expense|?1,000|
^|>?Accumulated depreciation||?1,000
A month of insurance used up: $600|?Insurance expense|?600|
^|>?Prepaid insurance||?600
A bank fee on the statement: $40|?Bank fees|?40|
|>?Cash||?40''', '''Step two. Four things happened in November that aren't in the ledger. Write an entry for each. Pause and try.

[Pause, then click to reveal the entries.]

We used $2,350 of freight and haven't been billed. Debit freight, credit accrued liabilities.

Equipment depreciation, $1,000. Debit depreciation expense, credit accumulated depreciation.

A month of insurance that we'd already paid for, $600. Debit insurance expense, credit prepaid insurance.

And a $40 bank fee that we only found out about from the bank statement. Debit bank fees, credit cash.

Two of these are the same every month, depreciation and insurance. The system should post those by itself.''', pause=True)
tab('Step 2 · Adjust', 'So what did we *really make?*', 'lrr', '''November|Before the close|After
Sales|$96,400|$96,400
Cost of goods sold|− $51,200|− $51,200
Wages and rent|− $22,000|− $22,000
Freight, depreciation, insurance, bank fees|0|?− $3,990
=Profit|$23,200|?*$19,210*''', '''So what did Kestrel really make? Pause and work it out.

[Pause, then click to reveal each answer.]

$2,350 plus $1,000 plus $600 plus $40 is $3,990. $23,200 less $3,990 is $19,210.

The first number was 21 percent too high. If the owner had looked at the ledger on November 30 and paid out a bonus on it, that would've been a mistake.

Did you notice that the $1,000 from step one isn't in here? A customer paying a debt changes cash and receivables. It doesn't change profit.''', pause=True)
dia('Step 3 · Speed up', 'What’s *holding us back?*', 370, [box(180, 180, 250, 120, 'Close the/subledgers/1 day', 'proc', 24), box(610, 90, 260, 110, 'Bank rec/2 days', 'proc', 24), box(610, 280, 260, 110, 'Accruals/2 days', 'proc', 24), box(1010, 180, 220, 120, 'Review/1 day', 'proc', 24), box(1380, 180, 220, 120, 'Report/1 day', 'proc', 24),
    arr((308, 160), (474, 100)), arr((308, 200), (474, 270)), arr((742, 100), (894, 155)), arr((742, 270), (894, 205)), arr((1122, 180), (1264, 180)),
    show(lab(610, 185, 'side by side: 2 days, not 4', 26, '#2F5C5B')), show(lab(1190, 325, 'One after another: 7 days. Side by side: 5.', 28, '#9A4A12'))],
    'Close timetable: subledgers 1 day, then bank reconciliation and accruals 2 days each in parallel, then review 1 day and report 1 day.', '''Step three. Here are the five closing jobs and how long each one takes. Alex's team used to do them one after another. How long is that? And how long if the two in the middle are done at the same time? Pause and work it out.

[Pause, then click to reveal each answer.]

One after another: 1, 2, 2, 1 and 1. Seven days. But the bank reconciliation and the accruals don't depend on each other. Two people can do them side by side. So that's 1, 2, 1, 1. Five days.

Now here's the interesting question. Kestrel can buy software that does the bank rec in half a day. How much faster is the close?

It isn't. The accruals still take two days. You'd be waiting for them. To go faster, you have to speed up both.

Before you spend money on making something quicker, check that it's the thing that everybody's waiting for.''', pause=True)
quiz([('The bank rec and the accruals both drop to one day. How long is the close?', '4 days: 1 + 1 + 1 + 1'), ('We accrued $2,350 for freight. The bill arrives and says $2,400. What now?', 'Record the extra $50 in December. It’s too small to reopen November.'), ('Which is better for measuring the close: days taken, or errors found afterward?', 'Both. Fast and wrong isn’t an improvement.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 1, 1, 1 and 1. Four days.

Question two. An accrual is an estimate. A $50 difference goes into December. You don't reopen a closed month for $50.

Question three. Both. That's the thinking behind a balanced scorecard, microteach 10.6. If you only measure speed, you'll get speed. Pair it with a measure of quality.

If you missed one, rewatch microteach 10.4. And Mission 6 in the simulator lets you run a month-end close yourself.''')
recap('That’s lecture ten', ['Agree the detail.', 'Add what’s missing.', 'Find the bottleneck.'], 'Lecture 11 · Fraud and internal control', '''And that's lecture ten. That's all five cycles.

Agree the detail to the total, add what's missing, and find the job that everybody else is waiting for.

You now know how the whole machine works. In the last part of the course, we look at how it goes wrong, and who's supposed to stop it. We start with the person who had pressure, a chance and an excuse.

See you then.''')
