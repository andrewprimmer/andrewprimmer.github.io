from wt_kit import *

deck('12A', 'Four accounts too many', '12.1, 12.3', 'Compare user accounts with the HR list, deal with joiners, movers and leavers, and check the sign-in.')
cover('Four accounts *too many*', 'An access review, step by step.', [('STAFF', '22'), ('USER ACCOUNTS', '26')], '''Welcome to lecture twelve. This is work-through 12A.

HR says that Kestrel has 22 employees. The network has 26 user accounts. That's four too many. It might be nothing. Or it might be four unlocked doors.

Today we do an access review. It's one of the most common jobs a junior auditor gets. This goes with microteaches 12.1 and 12.3.''')
plan('Match, fix, *lock*', [('Match', 'Accounts against people.', 'Microteach 12.3'), ('Fix', 'Joiners, movers, leavers.', 'Microteach 12.3'), ('Lock', 'Prove it’s really them.', 'Microteach 12.3')], '''Three moves.

First, match. We compare the accounts with the people.

Second, fix. We look at everybody who's joined, moved or left, and decide what should happen to their access.

Third, lock. We make sure that whoever's signing in is really that person.''')
tab('Step 1 · Match', 'Who are the *extra four?*', 'llll', '''Account|HR record|Last sign-in|What is it?
j.moore|Left on August 14|August 14|?A leaver. Never switched off.
k.adair|Left on September 30|*November 2*|?A leaver, *used after leaving*
warehouse1|No such person|Today|?A shared account
t.erp-setup|No such person|March 6|?The installer’s account, left behind''', '''Step one. We took both lists and matched them. 22 accounts belong to 22 people. These four don't. For each one, work out what it is, and which one worries you most. Pause and try.

[Pause, then click to reveal each answer.]

J. Moore left in August. The account should have been switched off that day. It hasn't been used since.

K. Adair left on September 30, and the account was used on November 2. That's the one. Somebody signed in five weeks after they'd left. Was it them? Was it somebody who knew their password? Either way, it's an incident, and you find out what was done.

Warehouse1 is a shared account. Three people use it, so if something goes wrong, the log can't tell you who did it.

And the last one was created by the company that installed the ERP. They finished in March. It probably has full access.''', pause=True)
sort('Step 2 · Fix', 'Joiner, mover, *leaver*', [('1', 'Leah starts in sales on Monday', 'JOINER', 'Give the sales role. Don’t copy a colleague’s access.'), ('2', 'Ravi moves from payables to purchasing', 'MOVER', 'Add the new role *and take away the old one*.'), ('3', 'Kim resigns and works two weeks’ notice', 'LEAVER', 'Switch off on the last day, not the last payday.'), ('4', 'Nora goes on leave for six months', 'MOVER', 'Suspend it. Switch it back on when Nora returns.')], '''Step two. Access goes wrong at three moments: when people join, when they move, and when they leave. Which is each of these, and what should happen? Pause and try.

[Pause, then click to reveal each answer.]

Leah's a joiner. Give her the sales role, and only that. People often say "just copy Dana's access". But then Leah gets everything that Dana has collected over the years.

Ravi's a mover, and movers are the ones who get missed. He gets the purchasing role, and nobody takes payables away. Now he can create an order and post the invoice. After ten years and four jobs, somebody like Ravi can do nearly everything.

Kim's a leaver. Switch it off on the last working day.

And Nora's on leave. Suspend the account, and bring it back later.

HR knows about all of these before IT does. So the control is really about HR telling IT, on the day.''')
sort('Step 3 · Lock', 'Know, have or *are?*', [('1', 'A password', 'KNOW', 'Something you know.'), ('2', 'A code from an app on your phone', 'HAVE', 'Something you have.'), ('3', 'A fingerprint', 'ARE', 'Something you are.'), ('4', 'Your mother’s maiden name', 'KNOW', 'And so do plenty of other people.')], '''Step three, lock. To prove who you are, you can use something you know, something you have, or something you are. Which is each of these? Pause and try.

[Pause, then click to reveal each answer.]

A password is something you know. A code from an app on your phone is something you have. A fingerprint is something you are. And your mother's maiden name is something you know, along with everybody in your family and probably the internet.

Multi-factor authentication means two different kinds. A password and a security question isn't multi-factor. That's know and know. A password and a phone is.

If Kestrel had that, knowing K. Adair's old password wouldn't have been enough. Whoever it was would have needed the phone as well.''')
vs('Why auditors start here', 'General controls *hold up* the rest', ('APPLICATION CONTROLS', 'One process', 'The three-way match. The credit block. The duplicate check.'), ('GENERAL CONTROLS', 'Everything', 'Who gets in, who can change programs, and whether it’s *backed up*.'), '''Why do auditors look at this before anything else?

An application control works on one process. The three-way match, the credit block. We've spent weeks on those.

A general control sits underneath all of them. Who can get in? Who can change the programs? Is it backed up?

If general controls are weak, you can't rely on anything above them. What's the use of a perfect three-way match if somebody can sign in as warehouse1 and switch it off? It's like fitting a very good lock to a tent.

So when an auditor finds an account that was used five weeks after somebody left, it isn't a small IT point. It raises a question about every control in the system.''')
quiz([('How often should Kestrel review user access?', 'At least every quarter, and more often for powerful roles.'), ('Password plus a PIN that you’ve memorized. Is that multi-factor?', 'No. Both are things you know.'), ('Three people need to use the warehouse computer. How do you get rid of warehouse1?', 'Give each their own account, and a badge to tap so it’s quick.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Every quarter is typical, with the managers confirming their own people. Do it more often for anybody who can change master data or programs.

Question two. No. Know and know.

Question three. People share accounts because signing in is slow, and they've got gloves on. So make it quick. Give everybody their own account and a badge to tap. If a control makes the job harder, people will find a way round it.

If you missed one, rewatch microteach 12.3.''')
recap('That’s 12A', ['One person.', 'One account.', 'Gone when they go.'], '12B · Catch the typo', '''That's 12A.

One person, one account, and it goes when they go.

So now the right people are signed in. They can still make mistakes. Next time, somebody types two digits the wrong way round, and three small totals catch it.

See you then.''')

deck('12B', 'Catch the typo', '12.5', 'Design input checks for a form, then use batch totals and a check digit to find a keying error.')
cover('Catch the *typo*', 'Input controls and batch totals.', [('SHOULD BE', '$23,438'), ('KEYED', '$23,618')], '''Welcome back. This is work-through 12B.

Grace had five invoices to enter. She added them up first: $23,438. She typed them in, and the system said $23,618. Something's wrong by $180.

By the end of this video you'll know which invoice it is, and what she did, and you'll get there in about ten seconds. This goes with microteach 12.5.''')
plan('Check, total, *trace*', [('Check', 'Stop bad data at the door.', 'Microteach 12.5'), ('Total', 'Did it all go in?', 'Microteach 12.5'), ('Trace', 'Find the mistake.', 'Microteach 12.5')], '''Three moves.

First, check. The screen can refuse a lot of mistakes before they get in.

Second, total. For the ones that slip through, we compare totals before and after.

Third, trace. We use the size of the difference to find the mistake.''')
sort('Step 1 · Check', 'Which check would *stop it?*', [('1', 'Amount typed as “2,35O”, with a letter O', 'FIELD CHECK', 'Numbers only.'), ('2', 'An invoice from vendor 2009, who doesn’t exist', 'VALIDITY CHECK', 'It must be in the vendor file.'), ('3', 'The invoice date left blank', 'COMPLETENESS', 'Every required box is filled.'), ('4', 'A freight bill for $235,000', 'LIMIT CHECK', 'Over $25,000? Stop and ask.'), ('5', '$2,350 typed as $2,530', 'NONE OF THEM', 'It’s a perfectly sensible number.')], '''Step one. Here are five mistakes. Which check on the screen would stop each one? Pause and try.

[Pause, then click to reveal each answer.]

A letter O in place of a zero: a field check. Numbers only.

A vendor that doesn't exist: a validity check. It compares what you type with the master file.

A blank date: a completeness check.

A freight bill for $235,000: a limit check. It isn't impossible, but it's worth asking "are you sure?"

And the last one. $2,350 typed as $2,530. Which check catches that? None of them. It's a number, it's not too big, and nothing's missing. It's just wrong.

So screen checks catch what's impossible. For what's possible but wrong, we need something else.''')
two('Step 2 · Total', 'Add them up *before and after*', ('On the invoices', 'lrr', '''Invoice|Vendor no.|Amount
1|2004|$2,350
2|2002|$3,480
3|2004|$640
4|2003|$5,040
5|2001|$11,928'''), ('Three totals', 'lrr', '''Control total|Grace, first|System, after
How many?|5|5
Dollars|?$23,438|$23,618
Vendor numbers, added up|?10,014|10,014'''), '''Step two. Before Grace types anything, she works out three totals from the paper. The system works out the same three from what she typed. Work out Grace's. Pause and try.

[Pause, then click to reveal the totals.]

The count: five invoices. That matches, so nothing's been missed or entered twice.

The dollars: $23,438. The system says $23,618. That doesn't match.

And the third one's odd. We add up the vendor numbers: 10,014. That total means nothing at all. Nobody needs to know it. It's called a hash total, and its only job is to match. It does, so every invoice went to the right vendor.

So we've learned a lot already. Nothing's missing, the vendors are right, and one of the amounts is wrong by $180.''', pause=True)
tab('Step 3 · Trace', 'What does *$180* tell you?', 'll', '''Ask|Answer
Which way is it out?|?The system is $180 *too high*
Does 180 divide by 9?|?Yes: 180 ÷ 9 = 20. Probably *two digits swapped*.
Which amount could give $180 by swapping?|?$2,350 → $2,530. That’s $180 more.
=So it’s…|?Invoice 1. Fix it, and total again.''', '''Step three. Now a trick that accountants have used for centuries. If you swap two digits that are next to each other, the difference always divides exactly by 9. Always. So does 180? Pause, and see if you can find the invoice.

[Pause, then click to reveal each answer.]

180 divided by 9 is 20. No remainder. So it's probably a swap.

Look for two digits next to each other that are 2 apart, in the hundreds and tens. $2,350: swap the 3 and the 5, and you get $2,530. $2,530 less $2,350 is $180. Got it. It's invoice 1.

If the difference doesn't divide by 9, look for something else. An amount equal to the difference means that something was left out. An amount that's half of the difference means that something went in on the wrong side.

Then fix it and run the totals again. Don't assume.''', pause=True)
tab('A smarter number', 'The *check digit*', 'lll', '''Vendor number 2004|Working|Result
Multiply the digits by 5, 4, 3, 2|2×5 + 0×4 + 0×3 + 4×2|18
Divide by 11 and keep the remainder|18 ÷ 11 = 1, remainder|7
Take it from 11|11 − 7|?*4*, so the full number is 2004-4
Now type it wrong: 2040-4|2×5 + 0 + 4×3 + 0 = 22, remainder 0|?Should end in 0, not 4. *Rejected.*''', '''One more idea. What if the number could check itself? That's a check digit: an extra digit on the end, worked out from the others. Credit card numbers have one. So do the bar codes on your groceries.

Here's one way to do it. Take vendor 2004. Multiply the digits by 5, 4, 3 and 2, and add them up. That's 10 plus 8: 18. Divide by 11, and the remainder is 7. Take it from 11, and what do you get? Pause and work it out.

[Pause, then click to reveal the answer.]

4. So the full vendor number is 2004-4.

Now suppose that Grace types 2040-4. The computer does the same sum: 10 plus 12 is 22, which divides by 11 exactly. The last digit ought to be 0. It's 4. Rejected, before she's reached the next box.''', 'The computer does this *every time* you type a card number.', size=29, pause=True)
quiz([('Batch total $9,150. System says $8,700. Does 450 divide by 9?', 'Yes, 50 times. Look for two swapped digits.'), ('The count is 40 on paper and 39 in the system. The dollars are $312 short. What happened?', 'One invoice was missed. Look for one for $312.'), ('An invoice went to vendor 2002 when it should have been 2003. Which total catches it?', 'The hash total. The dollars and the count would still match.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 450 divided by 9 is 50. So look for a swap.

Question two. One short on the count, and $312 short on the dollars. Somebody missed an invoice for $312.

Question three. The dollars match, and the count matches. Only the hash total notices, because 2002 and 2003 aren't the same. That's what it's for.

If you missed one, rewatch microteach 12.5.''')
recap('That’s 12B', ['Check the box.', 'Total the batch.', 'Divide by nine.'], '12C · Tuesday, 2 p.m.', '''That's 12B.

Check each box as it's filled in, total the batch before and after, and if there's a difference, try dividing it by nine.

Next time, nobody makes a mistake at all. It's Tuesday at two in the afternoon, and the server just stops.

See you then.''')

deck('12C', 'Tuesday, 2 p.m.', '12.4, 12.6', 'Work out what a server failure cost, test it against RPO and RTO, and choose a better backup.')
cover('Tuesday, *2 p.m.*', 'Backups, RPO and RTO.', [('LAST BACKUP', '1 a.m.'), ('SERVER DIED', '2 p.m.')], '''Welcome to work-through 12C, the last one for lecture twelve.

Let's go back to before Kestrel moved to the cloud, when it had its own server in a closet. It's Tuesday, two in the afternoon. The server stops, and it's not coming back.

There's a backup. It was made at one o'clock this morning. Everybody relaxes. Should they? This goes with microteaches 12.4 and 12.6.''')
plan('Look back, look forward, *choose*', [('Back', 'How much data did we lose?', 'Microteach 12.6'), ('Forward', 'How long were we down?', 'Microteach 12.6'), ('Choose', 'Is a better backup worth it?', 'Microteach 12.6')], '''Three moves.

First, we look back from the failure. How much data did we lose? That's measured against the recovery point objective, the RPO.

Second, we look forward from it. How long were we down? That's the recovery time objective, the RTO.

Third, we choose. Is a better backup worth paying for?''')
dia('Steps 1 and 2', 'Look *back*, then *forward*', 380, [f'<path d="M80 170H1500" stroke="#3A1807" stroke-width="8"/>'] + [f'<circle cx="{x}" cy="170" r="16" fill="#9A4A12"/>' for x in (180, 640, 1020, 1330)] +
    [lab(180, 105, '1 a.m./Backup', 26, '#3A1807'), lab(640, 105, '8 a.m./We open', 26, '#3A1807'), lab(1020, 105, '2 p.m./Server dies', 26, '#9A4A12'), lab(1330, 105, '6 p.m./Running again', 26, '#3A1807'),
    show(arr((1010, 230), (190, 230)) + lab(600, 265, 'Data lost: 13 hours, 6 of them working hours', 27, '#2F5C5B')),
    show(arr((1030, 230), (1320, 230)) + lab(1290, 265, 'Downtime: 4 hours', 27, '#2F5C5B')),
    show(lab(600, 325, 'Target (RPO): 1 hour. Missed.', 28, '#9A4A12') + lab(1290, 325, 'Target (RTO): 4 hours. Just met.', 28, '#2F5C5B'))],
    'Timeline: backup at 1 am, opening at 8 am, server failure at 2 pm, running again at 6 pm. Data lost 13 hours, downtime 4 hours.', '''Here's the day on a line. Backup at 1 a.m. We open at 8. The server dies at 2 p.m. We're running again at 6.

How many hours of data did we lose? How long were we down? Pause and work out both.

[Pause, then click to reveal each answer.]

Looking back: from 2 p.m. to 1 a.m. is 13 hours. Everything since then has gone. Nobody was working overnight, so it's 6 working hours, from 8 until 2.

Looking forward: 2 until 6. Four hours.

Kestrel had set targets. An RPO of 1 hour: we can stand to lose an hour of data. An RTO of 4 hours: we must be running again within four. We met the second one, just. We missed the first by a mile.

And nobody had noticed that a backup once a night could never meet a one-hour target. Those two things were decided by different people.''', pause=True)
tab('What it cost', 'Six hours of *lost orders*', 'lrl', '''The damage|Amount|How
Orders lost|?72|12 an hour × 6 hours
Time to type them in again|?12 hours|72 × 10 minutes
Cost of that time|?$360|12 hours × $30
Orders nobody could recreate|7|Phone orders, with no paper
Sales lost for good|?$8,050|7 × $1,150''', '''So what did it cost? Kestrel takes 12 orders an hour, and the average order is $1,150. It takes 10 minutes to key one in again, at $30 an hour. Pause and work it out.

[Pause, then click to reveal each answer.]

12 orders an hour for 6 hours is 72 orders. At 10 minutes each, that's 12 hours of typing: $360.

That's annoying, but it's not the real cost. Seven of those orders came in by phone, and nobody wrote them down anywhere else. We don't know who they were. That's $8,050 of sales that have simply disappeared, and seven customers who think that their bikes are on the way.

The data you can recreate costs you time. The data you can't recreate costs you customers.''', pause=True)
tab('Step 3 · Choose', 'Which *backup* would you buy?', 'lrrl', '''Option|Cost a month|Most we could lose|Meets the 1-hour target?
Every night|$200|24 hours|?No
Every hour|$450|1 hour, or 12 orders|?Yes
Continuous copy|$1,900|Seconds|?Yes, but it’s $1,450 more''', '''Step three. Here are three options. Which one would you buy? Pause and choose, and be ready to say why.

[Pause, then click to reveal each answer.]

Every night is the cheapest, and it can't meet the target.

Every hour costs $250 more a month. The most that we could lose is an hour, about 12 orders. That meets it.

A continuous copy to a second site loses almost nothing. It's $1,450 a month more than hourly.

For Kestrel, I'd go for hourly. It meets the target. For a stock exchange, or a hospital, or an online store taking a hundred orders a minute, I'd pay for continuous.

Choose the target first, and then buy the backup that meets it. Kestrel had done it the other way round.''', pause=True)
sort('Before you relax', 'Would this backup *save you?*', [('1', 'It’s on a drive next to the server', 'NO', 'A fire takes both. Keep a copy somewhere else.'), ('2', 'Nobody’s ever tried to restore it', 'MAYBE', 'It isn’t a backup until you’ve tested it.'), ('3', 'It’s always connected to the network', 'NO', 'Ransomware will lock it too. Keep one offline.'), ('4', 'It’s in a courier’s van, and not encrypted', 'NO', 'Lose the van and you’ve lost everybody’s data.')], '''One more thing. Having a backup doesn't mean you're safe. For each of these, would it save you? Pause and decide.

[Pause, then click to reveal each answer.]

It's on a drive next to the server. No. A fire or a flood takes both.

Nobody's ever tried to restore it. Maybe. Plenty of companies have found out on the worst possible day that their backups were empty. Test it, at least twice a year.

It's always connected. No. Ransomware looks for backups and locks those too. Keep a copy that's offline, or that can't be changed.

It's in a van and it isn't encrypted. No. If the van's stolen, you've handed over every customer's details. Encrypt it, and the thief has a box of nonsense. Just don't send the key in the same van.''')
quiz([('Backups run every 4 hours. What’s the most data you could lose?', '4 hours of it. So the RPO can’t be better than 4 hours.'), ('The monthly sales report system is down for two days. Is a 1-hour RTO needed?', 'No. Two or three days is fine. The data’s still in the ledger.'), ('Kestrel’s ERP is now in the cloud. Does it still need an RTO?', 'Yes. Check what the vendor promises, and plan for working without it.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Four hours. If it fails one minute before the next backup, you've lost nearly the whole four.

Question two. No. It's a report. You can run it on Thursday. Don't pay for speed that you don't need.

Question three. Yes. The cloud can go down too. Read the contract, see what's promised, and make sure that people know how to take an order on paper for an afternoon.

If you missed one, rewatch microteach 12.6.''')
recap('That’s lecture twelve', ['RPO looks back.', 'RTO looks forward.', 'Test the restore.'], 'Lecture 13 · Auditing information systems', '''And that's lecture twelve done.

RPO looks back, RTO looks forward, and a backup that you've never restored is only a hope.

We've built the controls. Next time, we send in the auditors to see whether they work. There are thousands of transactions and only so many hours, so where do you look first?

See you then.''')
