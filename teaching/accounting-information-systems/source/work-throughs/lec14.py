from wt_kit import *

deck('14A', 'Should a bot do it?', '14.1', 'Decide which tasks suit a bot, work out the payback, and design the controls it needs.')
cover('Should a *bot* do it?', 'Robotic process automation.', [('BY HAND', '480 hours'), ('PAYS BACK IN', '8.5 months')], '''Welcome to lecture fourteen, the last one. This is work-through 14A.

Grace, in accounts payable, types in 600 supplier invoices a month. She's fast, she's accurate, and she's bored. Somebody's suggested a bot: a piece of software that signs in, reads the invoice and fills in the screen, the way a person would.

Should Kestrel do it? Today we work it out. This goes with microteach 14.1.''')
plan('Pick, price, *protect*', [('Pick', 'Is it the right kind of job?', 'Microteach 14.1'), ('Price', 'Does it pay?', 'Microteach 14.1'), ('Protect', 'What could it get wrong, quickly?', 'Microteach 14.1')], '''Three moves.

First, pick. Bots are good at some jobs and hopeless at others.

Second, price. What does it save, and what does it cost?

Third, protect. A person makes one mistake at a time. A bot can make 600. So what controls does it need?''')
sort('Step 1 · Pick', 'Bot, or *not?*', [('1', 'Keying in standard supplier invoices', 'BOT', 'High volume, clear rules, same screen.'), ('2', 'Deciding whether to sue a late payer', 'PERSON', 'Judgment, and every case is different.'), ('3', 'Downloading bank statements every morning', 'BOT', 'Boring, daily, and always the same.'), ('4', 'Something that happens twice a year', 'PERSON', 'It’d cost more to build than it saves.'), ('5', 'A process that changes every few weeks', 'FIX IT FIRST', 'Otherwise you automate a mess.')], '''Step one. A good job for a bot has high volume, clear rules, and doesn't change much. For each of these, bot or not? Pause and decide.

[Pause, then click to reveal each answer.]

Keying in standard invoices: bot. It's exactly the right kind of job.

Deciding whether to sue somebody: a person.

Downloading bank statements every morning: bot.

Something that happens twice a year: a person. You'd spend longer building it than it'd ever save.

And a process that keeps changing? Neither. Fix the process first. If you automate a mess, you get a faster mess.''')
tab('Step 2 · Price', 'What does it *save?*', 'lrl', '''By hand, today|Amount|How
Invoices a month|600|
Time for each one|4 minutes|
Hours in a year|?480|600 × 4 ÷ 60 × 12
Cost in a year|?$14,400|480 × $30
The bot can do 80% of them|?*$11,520*|The other 20% need a person''', '''Step two. 600 invoices a month, 4 minutes each, at $30 an hour. How many hours is that in a year, what does it cost, and how much could the bot save? It can handle 80 percent. The rest are handwritten, or have something odd about them. Pause and try.

[Pause, then click to reveal each answer.]

600 times 4 is 2,400 minutes, which is 40 hours a month, or 480 hours a year. At $30, that's $14,400.

80 percent of that is $11,520.

Be suspicious of anybody who promises you 100 percent. There are always exceptions, and the exceptions are the ones that take the time.''', pause=True)
tab('Step 2 · Price', 'What does it *cost?*', 'lrrr', '''Year|Saves|Costs|Better off by
1|$11,520|$6,000 to build + $3,000 to run|?$2,520
2|$11,520|$3,000 to run|?$8,520
3|$11,520|$3,000 to run|?$8,520
=Three years|$34,560|$15,000|?*$19,560*''', '''The bot costs $6,000 to build and $3,000 a year to run and look after. How much better off is Kestrel each year, and over three? Pause and try.

[Pause, then click to reveal each answer.]

Year one: $11,520 less $9,000 is $2,520. Years two and three: $8,520 each. Over three years, $19,560.

How long before it's paid for itself? It saves $8,520 a year after running costs, which is $710 a month. $6,000 divided by $710 is about eight and a half months.

One honest question, though. Does Kestrel really save $11,520? Only if Grace does something useful with those 384 hours. If she uses them to chase the exceptions and talk to suppliers, it might be worth more. If nobody's planned for it, the saving's only on paper.''', 'Payback: $6,000 ÷ $710 a month = *8.5 months*.', pause=True)
tab('Step 3 · Protect', 'It’s fast. *What could go wrong?*', 'lll', '''What could happen|Why it’s worse with a bot|The control
It signs in as Grace|The log says that Grace did it all|?Its own account, with its own name
It can release payments too|One bot, both halves of the job|?Only the access it needs
The invoice layout changes|It fills in the wrong box 600 times|?Batch totals and an exception report
Somebody edits the bot|Nobody notices|?Change control: test it, and approve it
It stops one night|No one’s watching|?An alert, and a named owner''', '''Step three. What could go wrong, and what's the control? These are all controls that you already know. Pause and fill in the last column.

[Pause, then click to reveal each answer.]

If it signs in as Grace, the log can't tell them apart. So give the bot its own account.

If it can enter invoices and release payments, that's a segregation of duties conflict, even though it's a machine. Whoever controls the bot has both. Give it only what it needs.

If a supplier moves the total to a different place on the page, a person would notice. The bot will happily type the date into the amount box, 600 times. Batch totals catch that.

If somebody edits it: change control, just like any other program.

And if it stops, somebody has to know. Every bot needs an owner. A person, with a name.''', size=27, pause=True)
quiz([('The bot can only handle 40%, not 80%. What’s the yearly saving, after running costs?', '$5,760 − $3,000 = $2,760'), ('So how long is the payback?', '$6,000 ÷ $2,760 = 2.2 years. Much less tempting.'), ('The programmer who built the bot leaves. What do you do that day?', 'Change its password and check who can edit it. It’s a leaver issue.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 40 percent of $14,400 is $5,760. Take off $3,000 and you've got $2,760.

Question two. $6,000 over $2,760 is about 2.2 years. The whole case depended on that 80 percent. So before you spend anything, test it on last month's invoices and see what it can really do.

Question three. Treat it as a leaver. They may still know the bot's password. Change it that day.

If you missed one, rewatch microteach 14.1.''')
recap('That’s 14A', ['Pick a dull job.', 'Test the 80%.', 'Give it an owner.'], '14B · Check the AI’s work', '''That's 14A.

Pick a dull job, check what the bot can really do before you pay for it, and make somebody responsible for it.

A bot follows rules. It does exactly what you told it to. Next time, we look at something that doesn't. An AI's written a report for Kestrel's owner. It reads beautifully, and some of it isn't true.

See you then.''')

deck('14B', 'Check the AI’s work', '14.2, 14.3', 'Take a report written by generative AI and check every claim in it against the ledger.')
cover('Check the *AI’s work*', 'It reads well. Is it true?', [('CLAIMS', '6'), ('TRUE', '3')], '''Welcome back. This is work-through 14B.

Alex is short of time, and has asked an AI assistant to write the monthly note to Kestrel's owner. It took eight seconds. It's clear, it's confident, and it's got numbers in it.

It makes six claims. Three of them are true. Today we find out which, and we'll build a habit that you can use for the rest of your career. This goes with microteaches 14.2 and 14.3.''')
plan('Split, trace, *sign*', [('Split', 'Turn the prose into claims.', 'Microteach 14.3'), ('Trace', 'Check each one to a source.', 'Microteach 14.3'), ('Sign', 'It’s your name on it.', 'Microteach 14.3')], '''Three moves.

First, split. Smooth writing hides things. So we break it into separate claims.

Second, trace. We check every claim against something that we trust.

Third, sign. Whoever's name is at the bottom is responsible for it. That's never the AI.''')
sort('Before you type anything', 'Can I *paste this* in?', [('1', '“Explain what GR/IR means, in plain English”', 'FINE', 'No company data in it.'), ('2', 'The full customer list, into a free public tool', 'NEVER', 'You’ve just given it to somebody else.'), ('3', 'Sales totals, into a tool the company has approved', 'FINE', 'That’s what the contract’s for.'), ('4', 'An employee’s pay and medical leave', 'NEVER', 'Private. You don’t need a chatbot for that.')], '''Before we look at what came out, think about what went in. For each of these, is it all right to paste it into an AI tool? Pause and decide.

[Pause, then click to reveal each answer.]

Asking what GR/IR means is fine. There's nothing confidential in it.

The full customer list, into a free public tool: never. You don't know where it goes or how long it's kept.

Sales totals, into a tool that the company has approved and has a contract with: fine.

Somebody's pay and medical leave: never.

If you'd be uncomfortable reading it out on a bus, don't paste it into a tool that your company hasn't approved.''')
memo('Step 1 · Split', 'The draft. *It sounds great.*', ['#NOVEMBER AT A GLANCE (drafted by AI)', 'Sales reached *$96,400* in November, up *9.5%* on October. Growth was led by Duluth, where sales jumped *40%* to $28,000. Accessories did well too, making up *15%* of all sales.', 'The company earned a profit of *$23,200*. The increase was driven by *strong early holiday demand* across the region.'], '''Step one. Here's the draft. Let me read it.

"Sales reached $96,400 in November, up 9.5 percent on October. Growth was led by Duluth, where sales jumped 40 percent to $28,000. Accessories did well too, making up 15 percent of all sales. The company earned a profit of $23,200. The increase was driven by strong early holiday demand across the region."

It sounds as if the writer knew what they were talking about, doesn't it?

I've marked six claims in bold. Your job is to write each one down as its own line. Once they're separate, they're much harder to hide behind.''')
tab('Step 2 · Trace', 'What the *ledger* says', 'lrrr', '''From the closed books|October|November|Change
Total sales|$88,000|$96,400|?+ 9.5%
Duluth sales|$22,400|$28,000|?+ 25%
Accessories|$13,100|$14,900|?15.5% of November’s sales
Profit after the close|$17,900|$19,210|?+ 7.3%''', '''Step two, trace. Don't ask the AI whether it's right. It'll say yes. Go to the ledger. Here are the closed books. Work out the last column. Pause and try.

[Pause, then click to reveal each answer.]

Total sales went up $8,400 on $88,000. That's 9.5 percent.

Duluth went from $22,400 to $28,000, up $5,600. That's 25 percent. It isn't 40.

Accessories are $14,900 out of $96,400, which is 15.5 percent.

And profit after the close is $19,210. If $23,200 sounds familiar, it should. That's the number from work-through 10C, before the closing entries. The AI was given the wrong report, and it had no way of knowing.''', pause=True)
sort('Step 2 · Trace', 'True, false, or *can’t tell?*', [('1', 'Sales were $96,400', 'TRUE', 'It agrees with the ledger.'), ('2', 'Up 9.5% on October', 'TRUE', '$8,400 ÷ $88,000.'), ('3', 'Duluth jumped 40%', 'FALSE', 'It was 25%.'), ('4', 'Accessories were 15% of sales', 'TRUE', '15.5%. I’d write “about 15%”.'), ('5', 'Profit was $23,200', 'FALSE', 'Before the close. It was $19,210.'), ('6', 'Driven by early holiday demand', 'CAN’T TELL', 'Nothing in the data says why.')], '''Now go through the six claims. True, false, or can't tell? Pause and mark them.

[Pause, then click to reveal each answer.]

Sales: true. Up 9.5 percent: true. Duluth, 40 percent: false. Accessories: true, near enough. Profit: false, because it's the wrong version.

And the last one. "Driven by early holiday demand." Is it true? We can't tell. Nothing that the AI was given says why sales rose. It sounded like the kind of thing that a report says at that point, so it said it.

That's the most dangerous sentence on the page. A wrong number can be checked. A made-up reason sounds like insight, and the owner might order $50,000 of stock because of it.''')
memo('Step 3 · Sign', 'The version you could *put your name to*', ['#NOVEMBER AT A GLANCE (drafted by AI, checked against the closed books by Alex, December 7)', 'Sales were $96,400, up 9.5% on October. Duluth grew fastest: up *25%*, to $28,000. Accessories were about 15% of sales.', 'Profit was *$19,210*, after closing entries of $3,990.', '*We don’t yet know why sales rose.* Dana is asking the largest customers this week.'], '''Step three. Here's the version that Alex could sign. The numbers are right. The profit's the right one. And look at the last line: "We don't yet know why sales rose. Dana is asking the largest customers this week."

That's a better report than the first one, because the owner now knows what's known and what isn't.

It also says at the top who drafted it, who checked it, and against what. If somebody asks in a year's time, there's a trail.

Did the AI save time? Yes. Writing it from nothing might have taken an hour. Checking it took fifteen minutes. That's a good trade, as long as you do the fifteen minutes.''')
quiz([('The AI quotes a paragraph of an accounting standard. How do you check it?', 'Look it up in the Codification itself. AI tools can invent references.'), ('A model flags unusual invoices. Last year’s fraud was labeled “normal” in its training data. What happens?', 'It learns that the fraud is normal, and stays quiet.'), ('Who’s responsible if the owner acts on a wrong number?', 'Alex. The tool can’t be.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Go to the source and read it. These tools can produce a reference that looks perfect and doesn't exist.

Question two. It learns what you teach it. If the fraud's marked as normal, then fraud looks normal. That's why somebody has to check the training data, and check the model's results now and then.

Question three. Alex. "The AI said so" isn't a defense, any more than "the calculator said so".

If you missed one, rewatch microteach 14.3.''')
recap('That’s 14B', ['Split the claims.', 'Trace each one.', 'Then sign it.'], '14C · Follow the trail', '''That's 14B.

Split it into claims, trace each one to a source, and only then put your name on it.

There's one more to go. Back in lecture two, we drew Kestrel's process the way that people said it worked. Next time, we let the data draw it, and it turns out that they weren't telling us everything.

See you then.''')

deck('14C', 'Follow the trail', '14.4, 14.5, 14.6', 'Use an ERP event log to see how purchases really happen, then tie the whole course together.')
cover('Follow *the trail*', 'Process mining, and the end of the course.', [('THEY SAID', 'Always'), ('THE DATA SAID', '78%')], '''Welcome to work-through 14C. This is the last one in the course.

In lecture two we asked people how purchasing works, and drew what they told us. We raise a purchase order, the goods arrive, the invoice comes, we pay. Always.

But the ERP has been keeping a diary. Every step, every time, with a date on it. Today we read it. It goes with microteaches 14.4 and 14.5, and then we'll finish with 14.6 and put the whole course on one page.''')
plan('Read, sort, *look back*', [('Read', 'What order did things happen in?', 'Microteach 14.5'), ('Sort', 'Which paths are a problem?', 'Microteach 14.5'), ('Look back', 'The whole course, in one sale.', 'Microteach 14.6')], '''Three moves.

First, read. We look at five purchases, and the day on which each step happened.

Second, sort. Which ones followed the rules, and which are a problem?

Third, look back. We finish by putting the whole course together.''')
tab('Step 1 · Read', 'Five purchases, *day by day*', 'lrrrrl', '''Purchase|Order|Goods in|Invoice|Paid|What order did it go in?
A|Day 1|Day 8|Day 10|Day 38|?Order, goods, invoice, pay
B|Day 5|Day 6|Day 3|Day 33|?*Invoice*, order, goods, pay
C|Day 1|Day 9|Day 10|Day 40|?As it should, but the price was changed on day 15
D|Day 1|Day 14|Day 6|Day 12|?Order, invoice, *pay*, goods
E|Day 2|Day 9|Day 11|Day 39|?Order, goods, invoice, pay''', '''Step one. This is called an event log. Each row's a purchase, and each column's the day on which something happened. The columns are in the order that they're supposed to happen in. The numbers might not be. Put each one in its real order. Pause and try.

[Pause, then click to reveal each answer.]

A: order, goods, invoice, pay. Perfect.

B: the invoice came on day 3, and the order was raised on day 5. The invoice came first.

C goes in the right order, but somebody changed the price on day 15, after the invoice had arrived.

D was paid on day 12, and the goods didn't come until day 14.

E is perfect.

So that's two out of five done by the book. Nobody lied to us in lecture two. They told us how it's supposed to work.''', size=28, pause=True)
sort('Step 2 · Sort', 'What’s *behind* it?', [('B', 'The invoice came before the order', 'MAVERICK BUYING', 'Somebody bought it, then did the paperwork.'), ('C', 'The price was changed after the invoice', 'REWORK', 'Or the order was altered to force a match.'), ('D', 'Paid before the goods came', 'SKIPPED STEP', 'There was no three-way match. How did it get through?')], '''Step two. Three purchases need explaining. What's behind each one? Pause and think.

[Pause, then click to reveal each answer.]

B. Somebody rang a supplier, bought it, and when the bill came, they raised an order to match. It's called maverick buying. The approval was a formality, because the money was already spent.

C. The price on the order was changed after the invoice arrived. It might be an honest correction. Or somebody changed the order so that it would pass the match. We talked about that in 7B.

D is the serious one. It was paid before the goods came. So the three-way match didn't happen. Either it was a deposit, or somebody got around the control. How?''')
tab('Step 2 · Sort', 'Now do it for *1,000 purchases*', 'lrrl', '''Path|Purchases|Share|What we’d do
By the book|780|78%|Nothing
Invoice before order|180|?18%|?$630,000 bought with no approval first
Price changed after the invoice|30|?3%|?Check who changed them
Paid before the goods came|10|?1%|?Read *all ten*, today''', '''Five purchases is an anecdote. Process mining software reads every one and draws the map for you. Here are a thousand. Work out the shares, and decide what you'd do first. The purchases with a late order average $3,500 each. Pause and try.

[Pause, then click to reveal each answer.]

180 is 18 percent. At $3,500 each, that's $630,000 that was spent before anybody approved it. That's the biggest number, and it needs a change in habits: a rule that says no order number, no payment.

30 is 3 percent. Look at who changed them.

10 is 1 percent. It's the smallest group, and it's where I'd start. There are only ten. Read every one. A control that should never fail failed ten times.

The biggest group isn't always the most urgent.''', pause=True)
vs('A quick word on blockchain', 'Would it have *stopped this?*', ('WHAT IT DOES', 'Can’t be edited', 'Once it’s recorded, nobody can quietly change it. Useful when companies *don’t trust each other*.'), ('WHAT IT CAN’T DO', 'Check it’s true', 'Record “goods received” when they weren’t, and it’s false *forever*.'), '''People sometimes ask whether blockchain would fix all this.

A blockchain is a shared record that nobody can quietly change afterward. Purchase C, where the price was altered, would have left a mark that everybody could see. That's useful, especially between companies that don't trust each other.

But it can't check whether what you record is true. If somebody records that the goods have arrived and they haven't, it's now permanently, unchangeably wrong.

You still need Sam at the dock, counting. That's been true in every lecture. The technology changes, and the question doesn't: how do we know that this really happened?''')
tab('Step 3 · Look back', 'The whole course in *one sale*', 'lll', '''A bike shop orders 10 bikes|The question|Where we learned it
The order is entered once|Is it data, or information?|Lectures 1 to 3
The ERP checks their credit|Who can say yes?|Lectures 4 to 6
We buy, build and pay people|Did we get what we paid for?|Lectures 7 to 9
It lands in the ledger|Is it complete, and in the right month?|Lecture 10
Somebody could cheat|Who could do it alone?|Lectures 11 and 12
The auditor arrives|How do you know?|Lectures 13 and 14''', '''Let's finish with the whole course in one sale. A bike shop orders 10 bikes.

The order's entered once, into a database, and turned into information for anybody who needs it. Lectures one to three.

The ERP checks whether they can pay, and somebody who isn't in sales decides. Four to six.

Behind that sale, we bought the bikes, or built them, and paid the people who packed them. Seven to nine.

It all lands in the ledger, in the right month. Ten.

At every step, somebody could cheat or make a mistake, so we split the jobs and locked the doors. Eleven and twelve.

And at the end, somebody comes along and asks: how do you know? Thirteen and fourteen.

If you can tell that story from start to finish, you're ready for the exam.''', size=28)
quiz([('Name the document that proves the goods arrived.', 'The receiving report, or goods receipt.'), ('Which three jobs do you keep apart?', 'Authorizing, recording and custody.'), ('A system says that something happened. What do you ask?', '“How do you know?” Then look for evidence from outside.')], '''One last time. Pause and try all three, without looking anything up.

[Pause, then click to reveal each answer.]

Question one. The receiving report, or in an ERP, the goods receipt.

Question two. Authorizing, recording and custody. If you only remember one line from this course, make it that one.

Question three. How do you know? Then you go and look for evidence, and the best evidence comes from outside: a bank statement, a signed delivery note, a customer who confirms what they owe.

If any of those were shaky, go back to the microteach. That's what they're for.''', h2='The last three. *Pause + try.*')
recap('That’s the course', ['Enter it once.', 'Split the jobs.', 'Ask how you know.'], 'Your final exam. You’re ready.', '''And that's the course.

Enter it once. Split the jobs. And always ask how you know.

You started with three orders and a pencil. You can now draw a process, design a database, follow a sale through an ERP, match an invoice, close the books, find a ghost and question an AI. There are people who've worked in accounting for years who can't do all of that.

Thank you for working through these with me. Go back over any that you found hard, spend some time in the simulator, and good luck in the exam.''')
