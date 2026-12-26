from wt_kit import *

deck('11A', 'Pressure, chance, excuse', '11.1, 11.5', 'Use the fraud triangle on a real-looking case file, find the pattern in the numbers, and remove the opportunity.')
cover('Pressure. Chance. *Excuse.*', 'The fraud triangle, applied.', [('EACH MONTH', '$2,000'), ('MONTHS', '9')], '''Welcome to lecture eleven. This is work-through 11A.

The bookkeeper at Kestrel's Duluth branch had worked there for six years. Everybody liked them. They were always the first in and the last to leave. And for nine months they'd been taking about $2,000 a month.

This is a made-up case, but it's put together the way that real ones are. Today we use the fraud triangle to understand it, and then to stop the next one. This goes with microteaches 11.1 and 11.5.''')
plan('Why, how much, *what now*', [('Why', 'Sort the evidence.', 'Microteach 11.1'), ('How much', 'Find it in the numbers.', 'Microteach 11.5'), ('What now', 'Take away the chance.', 'Microteach 11.5')], '''Three moves.

First, why. We sort the evidence into the three sides of the triangle.

Second, how much. We look for the pattern in the numbers, and work out what was taken.

Third, what now. We ask which side of the triangle a company can really do something about.''')
sort('Step 1 · Why', 'Pressure, opportunity or *excuse?*', [('1', 'Medical bills that insurance wouldn’t cover', 'PRESSURE', 'A money problem they felt they couldn’t share.'), ('2', 'Issued refunds with nobody checking', 'OPPORTUNITY', 'One person did the whole job.'), ('3', '“I was going to pay it back”', 'RATIONALIZATION', 'The story they told themselves.'), ('4', 'Never took a vacation in six years', 'OPPORTUNITY', 'Nobody else ever saw the records.'), ('5', '“They haven’t given me a raise in three years”', 'RATIONALIZATION', 'They owe me.')], '''Step one. Here are five things that came out afterward. The fraud triangle has three sides: pressure, opportunity, and rationalization, which is the excuse. Which is each one? Pause and try.

[Pause, then click to reveal each answer.]

Medical bills are a pressure. It's usually something about money that the person feels they can't tell anybody.

Issuing refunds with nobody checking is an opportunity.

"I was going to pay it back" is a rationalization. Most people who do this don't think of themselves as thieves. They need a story.

Never taking a vacation. Everybody thought that was dedication. It meant that nobody else ever saw the records. Opportunity.

And "they haven't given me a raise" is another rationalization: they owe me.''')
tab('Step 2 · How much', 'Two branches. *One looks odd.*', 'lrr', '''A typical month|Minneapolis|Duluth
Sales|$68,400|$28,000
Refunds|$1,026|$2,420
Refunds as a share of sales|?1.5%|?*8.6%*
What Duluth’s refunds should be, at 1.5%||?$420
=Extra refunds each month||?$2,000''', '''Step two. The bookkeeper was issuing refunds for returns that never happened, and sending them to their own debit card. Can we see it in the numbers? Work out refunds as a share of sales at each branch, and then what Duluth's ought to be. Pause and try.

[Pause, then click to reveal each answer.]

Minneapolis: $1,026 over $68,400 is 1.5 percent. Duluth: $2,420 over $28,000 is 8.6 percent. That's nearly six times as high.

If Duluth were like Minneapolis, its refunds would be $420. So there's $2,000 a month that we can't explain. Over nine months, that's $18,000.

Nobody noticed, because nobody compared the two. $2,420 doesn't sound like a lot. 8.6 percent does.''', 'Over nine months: *$18,000*.', pause=True)
vs('Step 3 · What now', 'Which side can *you control?*', ('PRESSURE AND EXCUSES', 'Hard', 'You can offer help and set the tone. You can’t see inside somebody’s head.'), ('OPPORTUNITY', 'Yours', 'You decide who can do what, and *who checks*.'), '''Step three. Take away any one side of the triangle and the fraud probably doesn't happen. So which one can the company do something about?

Pressure and excuses are hard. You can help. A company can offer a confidential helpline or a salary advance, and pay people fairly. Leaders can behave well themselves, because if the boss cheats on expenses, everybody has an excuse. All of that's worth doing. But you can't see inside somebody's head.

Opportunity is yours. You decide who can do what, and who checks. That's what internal control is.

This isn't about distrusting people. Good controls protect honest people from temptation, and from being suspected.''')
grid('Step 3 · What now', 'Stop it, spot it, *fix it*', [('PREVENTIVE', 'A second approval', 'Any refund needs a manager’s OK, and a matching sale.'), ('PREVENTIVE', 'Same card only', 'The system only refunds to the card that *paid*.'), ('DETECTIVE', 'A monthly report', 'Refunds as a share of sales, by branch. 8.6% would jump out.'), ('CORRECTIVE', 'Put it right', 'Recover the money, claim on insurance, and close the gap.')], '''So let's close it. Controls come in three types.

Preventive controls stop it happening. A refund needs a manager's approval and has to match a real sale. And the system will only refund to the card that paid. That second one's free, and on its own it would have stopped this completely.

Detective controls spot it quickly. A monthly report of refunds as a share of sales would have shown 8.6 percent in the first month. The loss would've been $2,000 rather than $18,000.

Corrective controls put it right. Recover the money, make the insurance claim, and fix the hole.

You want all three. Preventive controls are cheaper, but they fail sometimes, and then you need to know quickly.''')
quiz([('A salesperson who’s about to miss their target books a sale early. Which side is the target?', 'Pressure. It doesn’t have to be personal debt.'), ('Is a surprise cash count preventive or detective?', 'Detective. But if people know it can happen, it prevents too.'), ('The fraud was found in month 3. What’s the loss?', '3 × $2,000 = $6,000. Speed matters.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Pressure. Work targets count, and in big financial statement frauds, they're the usual pressure.

Question two. It's detective, because it finds a shortage that's already happened. But if everybody knows that it might happen on any day, it puts people off as well.

Question three. $6,000. The longer it runs, the more it costs. Finding it two months sooner is worth $4,000.

If you missed one, rewatch microteach 11.1.''')
recap('That’s 11A', ['You can’t fix greed.', 'You can fix the gap.', 'Compare, every month.'], '11B · Is the control worth it?', '''That's 11A.

You can't control what people need or what they tell themselves. You can control the opportunity, and you can compare the numbers every month.

But controls cost money. If you tried to stop everything, you'd go broke doing it. Next time, we work out which ones are worth having.

See you then.''')

deck('11B', 'Is the control worth it?', '11.3, 11.4', 'Put a price on four risks, compare it with the cost of a control, and choose a response to each.')
cover('Is the control *worth it?*', 'Pricing risk, and choosing a response.', [('RISKS', '4'), ('CONTROLS BOUGHT', '2')], '''Welcome back. This is work-through 11B.

Alex has a list of four things that could go wrong at Kestrel, and a small budget. Somebody could pay a supplier twice. Ransomware could lock every file. Stock could walk out of the door. And a tornado could take the roof off.

You can't stop all of them. Today we decide what to do about each one, using numbers. This goes with microteaches 11.3 and 11.4.''')
plan('Price, compare, *respond*', [('Price', 'How bad, and how likely?', 'Microteach 11.4'), ('Compare', 'What does a control save?', 'Microteach 11.4'), ('Respond', 'Four choices.', 'Microteach 11.4')], '''Three moves.

First, price. For each risk, how bad would it be, and how likely is it?

Second, compare. What does a control cost, and what does it save?

Third, respond. There are four things that you can do about a risk, and we'll use all but one of them.''')
sort('Where this fits', 'Which *COSO* component?', [('1', 'Alex lists what could go wrong', 'RISK ASSESSMENT', 'That’s what we’re doing today.'), ('2', 'The owner fires a top seller for faking expenses', 'CONTROL ENVIRONMENT', 'The tone at the top.'), ('3', 'Purchases over $10,000 need approval', 'CONTROL ACTIVITIES', 'The controls themselves.'), ('4', 'A hotline for reporting problems', 'INFO + COMMUNICATION', 'Bad news has to travel.'), ('5', 'Internal audit tests the approvals', 'MONITORING', 'Is it still working?')], '''First, where does this fit? The COSO framework has five components. Match one to each line. Pause and try.

[Pause, then click to reveal each answer.]

Listing what could go wrong is risk assessment. That's today's job.

The owner firing a top seller for faking expenses is the control environment, the tone at the top. Everybody else in the building learned something that day.

Needing approval over $10,000 is a control activity.

A hotline is information and communication.

And internal audit testing whether the approvals really happen is monitoring.

Students often think that internal control means only number three. The approvals don't work if the boss ignores them, and that's number two.''')
tab('Step 1 · Price', 'How bad × *how likely*', 'lrrr', '''Risk|If it happens|Chance in a year|Expected loss
Paying a supplier twice|$20,000|60%|?$12,000
Ransomware|$200,000|5%|?$10,000
Stock theft|$5,000|80%|?$4,000
Tornado|$900,000|0.5%|?$4,500''', '''Step one, price. Multiply how bad it would be by the chance of it happening in a year. That gives the expected loss. Pause and work out all four.

[Pause, then click to reveal each answer.]

Paying twice: $20,000 times 60 percent is $12,000. Ransomware: $200,000 times 5 percent is $10,000. Theft: $4,000. The tornado: $900,000 times half a percent is $4,500.

So the dull one, paying somebody twice, is the most expensive risk on the list.

Where do the percentages come from? Judgment, mostly. Past experience, what's happened to similar companies, and the insurance company. They're estimates. But a rough estimate that you've written down beats a feeling that you haven't.''', pause=True)
tab('Step 2 · Compare', 'What does the control *save?*', 'lrrrr', '''Control|Loss before|Loss after|Cost a year|Better off by
Automatic duplicate check|$12,000|$1,000|$2,000|?$9,000
MFA and tested backups|$10,000|$2,000|$4,000|?$4,000
Cameras and a locked cage|$4,000|$1,000|$6,000|?*− $3,000*''', '''Step two, compare. Here are three controls. Each one brings the expected loss down. It doesn't get to zero, because no control's perfect. What's left is called residual risk.

Take the loss before, less the loss after, less what the control costs. Is Kestrel better off? Pause and try.

[Pause, then click to reveal each answer.]

The duplicate check: it saves $11,000 and costs $2,000. Better off by $9,000.

Multi-factor sign-in and tested backups: saves $8,000, costs $4,000. Better off by $4,000.

The cameras and the cage: saves $3,000 and costs $6,000. Kestrel would be $3,000 worse off. It would be spending $6,000 to protect $3,000 worth of helmets.

A control can work perfectly and still not be worth having.''', 'What’s left after the control is called *residual risk*.', pause=True)
sort('Step 3 · Respond', 'Four risks. *What do we do?*', [('1', 'Paying a supplier twice', 'REDUCE', 'Turn on the duplicate check. $9,000 better off.'), ('2', 'Ransomware', 'REDUCE', 'MFA and backups. $4,000 better off.'), ('3', 'Stock theft', 'ACCEPT', 'Keep counting. Don’t buy the cage.'), ('4', 'Tornado', 'SHARE', 'Nobody can stop it. Insure the building.')], '''Step three, respond. There are four choices. Reduce it, with a control. Share it, with insurance or a partner. Accept it, on purpose. Or avoid it, by not doing the thing at all. Choose one for each. Pause and try.

[Pause, then click to reveal each answer.]

Paying twice: reduce. Ransomware: reduce.

Stock theft: accept. That doesn't mean ignore it. We'll carry on with the monthly counts, and if the losses grow, we'll look again.

The tornado: share. We can't prevent it, and $900,000 would finish the company, so we buy insurance. The expected loss is only $4,500, but this is where the average misleads you. If you can't survive it, you insure it.

And avoid? We haven't used that one. Kestrel would use it if it were thinking of selling to a country where every deal seems to need a bribe. The answer there is: don't go.''')
quiz([('Impact $50,000, chance 10%. A control costs $3,000 and cuts the chance to 2%. Worth it?', 'Yes. It saves $4,000 and costs $3,000. Better off by $1,000.'), ('Alex decides to accept a risk. What should happen next?', 'Write it down, with who decided and when to look again.'), ('A risk has a tiny expected loss, but it would close the company. Is the average enough?', 'No. Insure it, or avoid it.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Before: $5,000. After: 2 percent of $50,000 is $1,000. That saves $4,000 for a cost of $3,000, so it's just worth it.

Question two. Write it down. Who accepted it, why, and when we'll look again. An accepted risk that nobody wrote down looks exactly like one that nobody noticed.

Question three. No. Averages are fine for things that happen often and don't hurt much. For something that could end the company, ask whether you'd survive it.

If you missed one, rewatch microteach 11.4.''')
recap('That’s 11B', ['Price the risk.', 'Price the control.', 'Choose on purpose.'], '11C · Who can do what?', '''That's 11B.

Put a price on the risk, put a price on the control, and make a choice on purpose.

There's one control that costs almost nothing and does more than any other. You just have to be careful who can do what. Next time, we look at Kestrel's access list, and find three people who can do too much.

See you then.''')

deck('11C', 'Who can do what?', '11.2, 11.6', 'Review an ERP access list for segregation-of-duties conflicts, fix them, and cope with a team of three.')
cover('Who can *do what?*', 'Segregation of duties in an ERP.', [('PEOPLE', '7'), ('CONFLICTS', '3')], '''Welcome to work-through 11C, the last one for lecture eleven.

Seven people use Kestrel's ERP. Each has a set of permissions, called roles. This is how the access list looked a year ago, before anybody had reviewed it. Three of the seven could steal from the company without needing anybody's help.

They hadn't. But they could. Today we find them and fix it. This goes with microteaches 11.2 and 11.6.''')
plan('Learn the rule, *find*, fix', [('Rule', 'Three jobs to keep apart.', 'Microteach 11.6'), ('Find', 'Read the access list.', 'Microteach 11.6'), ('Fix', 'Move a role, or watch it.', 'Microteach 11.6')], '''Three moves.

First, the rule. There are three kinds of job that you keep apart.

Second, find. We read the access list and look for people who hold two of them.

Third, fix. We move a role to somebody else, without creating a new problem. And then we look at what to do when there aren't enough people.''')
sort('Step 1 · The rule', 'Which *kind of job* is it?', [('1', 'Approve a purchase over $10,000', 'AUTHORIZE', 'Say yes.'), ('2', 'Post a supplier invoice', 'RECORD', 'Write it down.'), ('3', 'Hold the keys to the warehouse', 'CUSTODY', 'Have your hands on it.'), ('4', 'Release a payment', 'CUSTODY', 'Cash counts too.'), ('5', 'Raise a customer’s credit limit', 'AUTHORIZE', 'Say yes to more risk.')], '''Step one, the rule. There are three kinds of job in any transaction. Authorizing: saying yes. Recording: writing it down. And custody: having your hands on the thing itself. Which is each of these? Pause and try.

[Pause, then click to reveal each answer.]

Approving a purchase is authorizing. Posting an invoice is recording. Holding the warehouse keys is custody. Releasing a payment is custody too, because you're the one moving the cash. And raising a credit limit is authorizing.

The rule is that nobody should have two of the three for the same transaction. If you can take something and also write the record, you can hide what you took. With two people, they'd have to agree to steal together, and most people won't risk asking.''')
tab('Step 2 · Find', 'The access list, *a year ago*', 'lll', '''Person|Could do this in the ERP|Conflict?
Dana, sales|Enter orders. Release credit blocks.|?*Yes:* approves her own orders
Marcus, credit|Release credit blocks|?No
Sam, warehouse|Ship and receive goods|?No
Priya, buyer|Create purchase orders. Receive goods.|?*Yes:* orders it and says it came
Grace, payables|Post supplier invoices|?No
Tom, treasurer|Release payments. Change supplier bank details.|?*Yes:* redirects and pays
Alex, controller|Approve orders and payment runs|?No''', '''Step two. Here's the list. Seven people. Who's got two jobs that shouldn't go together, and what could they do? Pause and find them.

[Pause, then click to reveal each answer.]

Dana can enter an order and release the credit block on it. She could sell to a customer who'll never pay, and earn the commission.

Priya can order goods and also say that they've arrived. She could order something that never comes, or that goes to her house, and the company would pay for it.

And Tom can change a supplier's bank details and release payments. That's the most dangerous one. He could point a real supplier's account at his own bank, pay a real invoice, and change it back afterward.

The other four are fine.

Remember, nobody's done anything wrong. We're reviewing the access, not the people.''', size=27, pause=True)
tab('Step 3 · Fix', 'Take a role away. *Who gets it?*', 'lll', '''Role to move|Tempting choice|Better choice, and why
Dana’s credit release|Nobody: just delete it|?Yes, delete it. Marcus already has it.
Priya’s goods receipt|Grace, in payables|?Sam only. Grace would receive goods *and* post the bill.
Tom’s supplier bank details|Grace, who knows the suppliers|?Marcus. Grace could create a supplier *and* post its invoice.''', '''Step three, fix. We take those three roles away. But somebody has to do the work. Look at the tempting choice for each one. Is it all right, or does it create a new problem? Pause and decide.

[Pause, then click to reveal each answer.]

Dana's credit release: just delete it. Marcus already does that job.

Priya's goods receipts: not Grace. She posts the invoices. If she also confirmed deliveries, she'd control two of the three documents in the three-way match. Leave it with Sam.

Tom's supplier bank details: it's tempting to give it to Grace, because she knows all the suppliers. But then she could create a fake supplier and post an invoice from it. Marcus works on the customer side and never touches a supplier payment, so he's a better choice.

Fixing one conflict often creates another. Check the whole list again every time you move a role.''', pause=True)
tab('Not enough people', 'Three people. *Five jobs.*', 'lllll', '''Job at the Duluth branch|Kind|Manager|Clerk|Bookkeeper
Approve purchases|Authorize|?Yes||
Receive goods|Custody||?Yes|
Post invoices|Record|||?Yes
Release payments|Custody|?Yes||
Reconcile the bank|Check|?No|?No|?No: do it in Minneapolis''', '''What if you don't have seven people? The Duluth branch has three: a manager, a clerk and a bookkeeper. And there are five jobs. Share them out. Pause and try.

[Pause, then click to reveal my answer.]

The manager approves purchases and releases payments. That's authorizing and custody together, and it isn't ideal. The clerk receives the goods. The bookkeeper posts the invoices.

So who reconciles the bank? Not the manager, because they released the payments. Not the bookkeeper either, because they posted the invoices. And the clerk isn't trained for it. I'd send it to Minneapolis.

That's called a compensating control. When you can't separate two jobs, somebody independent checks afterward. In a really small business, it's often the owner opening the bank statement before anybody else does. It takes ten minutes, and it's worth more than most software.''', pause=True)
quiz([('Alex goes on vacation and gives Tom the controller’s password. What’s wrong?', 'Tom can now prepare *and* approve a payment run. Name a deputy instead.'), ('A programmer can change the payroll program and put it live. Conflict?', 'Yes. Writing the code and moving it into use must be separate.'), ('A public company finds a conflict like Tom’s at year end. Which law makes management report on controls?', 'Sarbanes-Oxley, Section 404.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. The system thinks it's Alex, so Tom can now prepare a run and approve it. And the log will say that Alex did. Give a deputy the role for two weeks, and then take it away.

Question two. Yes. We'll see that again next lecture. Whoever writes the code shouldn't be able to put it live.

Question three. Sarbanes-Oxley, Section 404. Management has to report on its internal control over financial reporting. Kestrel's private, so it doesn't apply to them, but the good sense behind it does.

If you missed one, rewatch microteach 11.6. Then try Mission 6 in the simulator. There's still one conflict in there, waiting to be found.''')
recap('That’s lecture eleven', ['Say yes.', 'Write it down.', 'Hold it. Never two.'], 'Lecture 12 · IT controls and cybersecurity', '''And that's lecture eleven.

Say yes, write it down, or have your hands on it. One person gets one of those, never two. And when you can't manage that, have somebody independent look afterward.

All of that depends on the system knowing who's who. Next time, we check the accounts themselves. Kestrel has 22 staff and 26 user accounts. Who are the other four?

See you then.''')
