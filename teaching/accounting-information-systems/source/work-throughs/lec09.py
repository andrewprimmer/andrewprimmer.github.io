from wt_kit import *

deck('9A', 'From gross to net', '9.1, 9.3, 9.4', 'Work out one paycheck, find what the employer pays on top, and write the payroll journal.')
cover('From gross *to net*', 'One paycheck, three destinations.', [('EARNED', '$2,150.00'), ('TAKEN HOME', '$1,608.02')], '''Welcome to lecture nine. This is work-through 9A.

An assembler at Kestrel has earned $2,150 in the last two weeks. $1,608.02 will reach their bank account. Where did the rest go? And here's the part that employees never see: Kestrel paid more than $2,150.

Today we work out all three numbers. This goes with microteaches 9.1, 9.3 and 9.4.''')
plan('Earn, deduct, *record*', [('Earn', 'Hours times rate.', 'Microteach 9.3'), ('Deduct', 'Taxes and choices.', 'Microteach 9.4'), ('Record', 'The payroll journal.', 'Microteach 9.3')], '''Three moves.

First, earn. Hours times rate, with overtime.

Second, deduct. Some of it the law requires, and some of it the employee chooses.

Third, record. We add what the employer pays, and write the journal entry.''')
tab('Step 1 · Earn', 'Two weeks, *84 hours*', 'lrrr', '''Pay|Hours|Rate|Amount
Regular|80|$25.00|?$2,000.00
Overtime, time and a half|4|?$37.50|?$150.00
=Gross pay|84||?$2,150.00''', '''Step one. The assembler earns $25 an hour. They worked 40 hours in the first week and 44 in the second. Under federal law, anything over 40 hours in a week is paid at time and a half. Pause and work out the gross pay.

[Pause, then click to reveal each answer.]

80 regular hours at $25 is $2,000. The overtime rate is $25 times 1.5, which is $37.50. 4 hours of that is $150. Gross pay is $2,150.

Overtime is worked out week by week. If they'd worked 36 hours one week and 48 the next, that's still 84 hours, but it's 8 hours of overtime. So the system needs the hours for each week, and not only the total.

And before any of this, a supervisor has approved those hours. Payroll multiplies. It doesn't decide.''', pause=True)
tab('Step 2 · Deduct', 'What comes *off?*', 'lrrl', '''Deduction|How|Amount|Whose choice?
Social Security|6.2% × $2,150|?$133.30|The law
Medicare|1.45% × $2,150|?$31.18|The law
Federal income tax|From the W-4 and the tables|$180.00|The law
Minnesota income tax|From the state tables|$90.00|The law
401(k)|5% × $2,150|?$107.50|The employee
=Total deductions||?$541.98|''', '''Step two. What comes off? I've given you the two income taxes, because they come from tables that depend on the employee's W-4. You work out the other three, and the total. Pause and try.

[Pause, then click to reveal each answer.]

Social Security is 6.2 percent: $133.30. Medicare is 1.45 percent: $31.18, rounded up. Those two together are called FICA. The 401(k) is 5 percent: $107.50. That one's a choice.

The total is $541.98.

One detail. Going into a traditional 401(k) reduces the wages that income tax is worked out on. It doesn't reduce the wages for Social Security and Medicare. So FICA is on the full $2,150. That's an easy one to get wrong when you set up a payroll system.''', pause=True)
trio('Net pay', '$2,150 in. *Where does it go?*', [('THE EMPLOYEE', '$1,608', '$2,150.00 − $541.98 = *$1,608.02*, by direct deposit on Friday.'), ('GOVERNMENTS', '$434', 'Federal and state taxes that Kestrel is *only holding*.'), ('THE 401(K)', '$108', 'Sent to the plan within days, because it’s the *employee’s money*.')], '''So net pay is $2,150 less $541.98. That's $1,608.02.

The rest is split between governments, about $434, and the retirement plan, about $108.

Neither of those belongs to Kestrel. It's holding somebody else's money. If a company gets short of cash and "borrows" the withheld taxes, the IRS can come after the people responsible personally. The payroll system should have those due dates built in.''')
tab('Step 3 · Record', 'What does the *employer* add?', 'lrrr', '''Tax|Employee pays|Employer pays|Total to send in
Social Security, 6.2%|$133.30|?$133.30|?$266.60
Medicare, 1.45%|$31.18|?$31.18|?$62.36
=FICA|$164.48|?$164.48|?$328.96''', '''Step three. The employer pays FICA too, at the same rates. Pause and fill it in.

[Pause, then click to reveal each answer.]

Another $133.30, and another $31.18. So Kestrel pays $164.48 on top of the wages, and sends in $328.96 altogether.

In real life there's a bit more. The employer also pays federal and state unemployment tax, on the first part of each employee's wages for the year, and Minnesota has a paid leave premium. I've left those out to keep the example short.

So even on this simple version, one paycheck of $2,150 costs Kestrel $2,314.48.''', 'Left out to keep it short: *unemployment taxes and Minnesota Paid Leave*.', pause=True)
tab('Step 3 · Record', 'The *payroll journal*', 'lrr', '''Account|Debit|Credit
?Wages expense|?2,150.00|
?Payroll tax expense|?164.48|
>?Income taxes payable (180 + 90)||?270.00
>?FICA payable||?328.96
>?401(k) payable||?107.50
>?Cash, net pay||?1,608.02
=Totals|?2,314.48|?2,314.48''', '''Now the journal entry. There are two debits and four credits. Pause and write it.

[Pause, then click to reveal each line.]

Debit wages expense with the gross pay, $2,150. Not the net. Debit payroll tax expense with the employer's share, $164.48.

Then the credits. Income taxes payable, $270. FICA payable, both halves, $328.96. The 401(k), $107.50. And cash, $1,608.02.

Both sides come to $2,314.48.

The classic mistake is debiting wages with the net pay, because that's what left the bank. The expense is what the employee earned. In an ERP, the payroll module posts this by itself for every employee at once, and somebody reviews the total.''', pause=True)
quiz([('An employee earns $1,000. What’s their FICA?', '$62.00 + $14.50 = $76.50'), ('And what does the employer pay in FICA on that $1,000?', 'The same: $76.50.'), ('An employee tells payroll by email that they’ve had a raise. What should payroll do?', 'Nothing, until HR confirms it. Payroll can’t change a rate.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 6.2 percent is $62. 1.45 percent is $14.50. Together, $76.50.

Question two. The same again, $76.50.

Question three. Nothing yet. HR sets the rates and payroll runs the pay. If one person can do both, they can give themselves a raise.

If you missed one, rewatch microteach 9.4.''')
recap('That’s 9A', ['Gross is the cost.', 'Net is the deposit.', 'The rest isn’t yours.'], '9B · Hunt the ghosts', '''That's 9A.

The expense is the gross pay. The deposit is the net. And everything in between belongs to somebody else.

That employee was real. Next time we look at a payroll file with eight people on it, and two of them don't exist.

See you then.''')

deck('9B', 'Hunt the ghosts', '9.5', 'Test a payroll file for ghost employees, clear the innocent, and work out what the fraud cost.')
cover('Hunt the *ghosts*', 'Eight people on the payroll. Six people.', [('ON THE PAYROLL', '8'), ('REAL', '6')], '''Welcome back. This is work-through 9B.

Kestrel has just taken over a small rival with its own warehouse. Before they join the payroll, Alex wants to check the staff list. There are eight people on it. By the end of this video, we'll know that two of them don't exist.

A ghost employee is somebody who's on the payroll and not in the building. Today we find two, without leaving our desk. This goes with microteach 9.5.''')
plan('Test, clear, *count the cost*', [('Test', 'Run three checks on the file.', 'Microteach 9.5'), ('Clear', 'Rule out the innocent.', 'Microteach 9.5'), ('Count', 'What did it cost, and why?', 'Microteach 9.5')], '''Three moves.

First, test. We run three simple checks on the payroll file.

Second, clear. Some honest people will show up too. We rule them out carefully, because a mistake here hurts somebody.

Third, count. What did it cost, and how was it possible?''')
tab('The file', 'Eight names. *Look for patterns.*', 'llrrlr', '''ID|Name|Bank account|Badge scans|Health plan|Net pay
101|Ana Ruiz|…2210|10|Yes|$1,640
104|Ben Cole|…8834|10|Yes|$1,590
109|Carl Voss|…5107|0|No|$1,720
112|Dee Lund|…3391|9|Yes|$1,610
115|Ed Lund|…3391|10|Yes|$1,580
118|Fay Holt|…5107|0|No|$1,720
121|Gus Rask|…7702|0|Yes|$1,655
124|Hal Dunn, payroll clerk|…5107|10|Yes|$1,900''', '''Here's the file for one two-week pay period. For each person: the last four digits of their bank account, how many days their badge opened the door, whether they've joined the health plan, and their net pay.

Take a minute with it. Pause, and write down anything that looks odd.

[Pause.]

What makes a ghost? They get paid, so there has to be a bank account. But they never come to work, so there are no badge scans. And nobody signs a ghost up for health insurance.

Let's turn those three ideas into tests.''', size=27, pause=True)
tab('Step 1 · Test', 'Three tests. *Who fails?*', 'll', '''Test|Who comes up
1 · Two or more people, one bank account|?*3391:* Dee and Ed Lund. *5107:* Carl Voss, Fay Holt, Hal Dunn
2 · Paid, but no badge scans|?Carl Voss, Fay Holt, Gus Rask
3 · No health plan and no other deductions|?Carl Voss, Fay Holt
=Fail all three|?Carl Voss and Fay Holt''', '''Step one. Three tests. Go back to the file if you need to, and list who comes up in each. Pause and try.

[Pause, then click to reveal each answer.]

Test one, shared bank accounts. Account 3391 is used by Dee and Ed Lund. Account 5107 is used by Carl Voss, Fay Holt and Hal Dunn.

Test two, paid with no badge scans. Carl, Fay and Gus.

Test three, no health plan. Carl and Fay.

Two names come up every time: Carl Voss and Fay Holt.

In SQL, test one is a GROUP BY on the bank account, with HAVING count greater than one. It's the same query we used to find the double payment in lecture three.''', pause=True)
sort('Step 2 · Clear', 'Guilty, or *just unusual?*', [('1', 'Dee and Ed Lund share an account', 'CLEARED', 'Married, both at work, both have badge scans.'), ('2', 'Gus Rask has no badge scans', 'CLEARED', 'On approved vacation, and has a health plan.'), ('3', 'Carl Voss and Fay Holt', 'GHOSTS', 'No scans, no benefits, no HR file.'), ('4', 'Hal Dunn, the payroll clerk', 'INVESTIGATE', 'Real, but two ghosts are paid into *Hal’s* account.')], '''Step two, clear. A test gives you names to look into. It doesn't tell you who's guilty. For each of these, what would you check, and what do you think the answer is? Pause and think.

[Pause, then click to reveal each answer.]

Dee and Ed Lund are a married couple with a joint account. Both of them are at work every day. Cleared.

Gus Rask was on approved vacation for two weeks. Cleared.

Carl Voss and Fay Holt have no badge scans, no benefits and no HR file. Nobody in the warehouse has ever heard of them. Ghosts.

And Hal Dunn is perfectly real. But two ghosts are being paid into Hal's bank account, and Hal's the payroll clerk.

If you'd accused everybody who failed test one, you'd have accused the Lunds.''')
tab('Step 3 · Count', 'What did it *cost?*', 'lrl', '''The cost of two ghosts|Amount|How
Each pay period|?$3,440|2 × $1,720
Each year|?$89,440|× 26 pay periods
Plus the employer’s FICA, taxes and time|More|On people who don’t exist''', '''Step three. What did it cost? They're paid every two weeks. Pause and work it out.

[Pause, then click to reveal each answer.]

Two ghosts at $1,720 is $3,440 a pay period. Times 26 pay periods is $89,440 a year. And the company's been sending in payroll taxes on them as well.

So what do you do now? You don't confront Hal. You keep the evidence as it is, you tell the controller and the lawyers, you cut off Hal's access quietly, and you let the right people handle it. A good case can be spoiled by somebody rushing in.''', pause=True)
vs('How was it possible?', 'One person, *two jobs*', ('HAL COULD…', 'Add + pay', 'Create an employee *and* run the payroll. No one else looked at the list.'), ('NOW…', 'HR adds', 'Payroll pays, and managers confirm their *own staff list* every quarter.'), '''So how was it possible? Hal could add an employee and also run the payroll. That's the whole story.

The fix is to split it. HR adds and removes people. Payroll pays them. Neither can do the other's job.

Then add one detective control. Every quarter, each manager gets a list of the people being paid in their department and signs it. A manager with six staff will notice two extra names in about four seconds.

The best controls are often like that. Cheap, slightly boring, and done every time.''')
quiz([('Someone left in June and is still being paid in August. Ghost or not?', 'Yes, a kind of ghost. Compare leaving dates with the payroll.'), ('Why check employee addresses against supplier addresses?', 'An employee may be running a fake supplier as well.'), ('The file has 4,000 people. Which test do you run first?', 'Shared bank accounts. It’s quick, and it follows the money.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Yes. The person's real, but the job isn't. Often somebody has changed the bank account and kept the pay. Compare HR's leaving dates with the payroll file every period.

Question two. Because people who find one way in often find another. A match between an employee's address and a supplier's address needs an explanation.

Question three. Shared bank accounts. A ghost can have a name, an address and a badge, but the money has to land somewhere.

If you missed one, rewatch microteach 9.5.''')
recap('That’s 9B', ['Follow the account.', 'Clear the innocent.', 'Split the job.'], '9C · Can we trust the provider?', '''That's 9B.

Follow the bank account, take care to clear the innocent, and never let one person add people and pay them.

A lot of companies solve this by handing payroll to somebody else. But then how do you know that they're doing it properly? Next time, we read their report card.

See you then.''')

deck('9C', 'Can we trust the provider?', '9.2, 9.6', 'Read a SOC 1 report for an outsourced payroll provider, then check the provider’s first payroll.')
cover('Can we *trust them?*', 'Outsourcing payroll, and reading a SOC 1 report.', [('WE SENT', '24 people'), ('THEY PAID', '25')], '''Welcome to work-through 9C, the last one for lecture nine.

Kestrel has decided to hand its payroll to an outside provider. They're good at it, they know the tax rules in every state, and they cost less than doing it badly yourself.

But if they get it wrong, it's still Kestrel's payroll. In the first month, we sent them 24 people and they paid 25. This goes with microteaches 9.2 and 9.6.''')
plan('Read, bridge, *compare*', [('Read', 'What does the report say?', 'Microteach 9.6'), ('Bridge', 'What doesn’t it cover?', 'Microteach 9.6'), ('Compare', 'What we sent with what they did.', 'Microteach 9.6')], '''Three moves.

First, read. The provider gives us a SOC 1 report. We need to know what it tells us.

Second, bridge. No report covers everything. We find the gaps and fill them.

Third, compare. Every payday, we check what they did against what we asked for.''')
tab('Step 1 · Read', 'Five things to *look for*', 'lll', '''Look for|This report says|Is that good?
Type 1 or Type 2|Type 2|?Yes. The controls were *tested over time*.
Period covered|Oct 1, 2025 to Sep 30, 2026|?Mostly. Our year ends on Dec 31.
The auditor’s opinion|Unqualified|?Yes. That’s a clean opinion.
Exceptions found|1: two leavers kept access for 9 days|?Read it. Does it affect us?
What *we* must do|Approve the register before each run|?Only if we really do it.''', '''Step one. A SOC 1 report is written by an independent auditor, about controls at a provider that affect their customers' financial statements. It can run to a hundred pages, but these five things tell you most of it. Is each one good news? Pause and decide.

[Pause, then click to reveal each answer.]

Type 2 is what you want. A Type 1 says the controls looked right on one day. A Type 2 says they worked over a period.

The period ends on September 30. Our year ends on December 31. There's a gap.

An unqualified opinion is a clean one. In ordinary English, "unqualified" sounds bad. Here it's the best you can get.

One exception. Two people who'd left kept their access for 9 days. Worth reading.

And the last line. The report assumes that we approve the register. If we don't, the whole thing has a hole in it.''', size=27, pause=True)
dia('Step 2 · Bridge', 'Mind the *gap*', 330, [lab(40, 60, 'Our year', 28, '#3A1807', 'start'), f'<rect x="420" y="30" width="1100" height="64" fill="#BCAA71" stroke="#3A1807" stroke-width="4"/>', lab(970, 62, 'January 1 to December 31, 2026', 26, '#2A211D'),
    lab(40, 165, 'SOC 1 report', 28, '#3A1807', 'start'), f'<rect x="250" y="135" width="995" height="64" fill="#3A1807" stroke="#3A1807" stroke-width="4"/>', lab(748, 167, 'October 1, 2025 to September 30, 2026', 26, '#F6EFDF'),
    show(f'<rect x="1245" y="135" width="275" height="64" fill="#fff" stroke="#9A4A12" stroke-width="5" stroke-dasharray="12 8"/>' + lab(1382, 167, '3 months', 28)),
    show(lab(1382, 245, 'Ask for a bridge letter', 26, '#2F5C5B') + lab(1382, 285, 'and keep our own checks going', 24, '#2A211D'))],
    'Timeline: the company year runs January to December 2026. The SOC 1 report covers October 2025 to September 2026, leaving October to December 2026 uncovered.', '''Step two, bridge. Draw it as two bars. Our year runs from January to December. The report runs from October to the end of September. Which part of our year isn't covered? Pause and mark it.

[Pause, then click to reveal the gap.]

October, November and December. Three months, and they're the busiest ones, with bonuses and year-end tax forms.

What do we do? We ask the provider for a bridge letter. It's a short letter that says whether anything important has changed since the report ended.

It's written by the provider, though, and not by the auditor, so it's weaker evidence. For those three months we rely more on our own checks. Which brings us to step three.''', pause=True)
tab('Step 3 · Compare', 'What we sent. *What they did.*', 'lrrr', '''October payroll|We approved|They processed|Difference
Employees|24|25|?+ 1
Hours|1,920|2,000|?+ 80
Gross pay|$48,000|$49,840|?+ $1,840''', '''Step three. Here's October. On the left, what Kestrel approved. On the right, what the provider processed. Work out the differences. Pause and try, and then see if you can guess what happened.

[Pause, then click to reveal each answer.]

One more person. 80 more hours. $1,840 more pay.

80 hours is one person for two weeks. $1,840 divided by 80 is $23 an hour. So we're looking for one full-time person who earns $23 an hour and isn't on our list.

Three totals, and we already know nearly everything about the problem. That's why control totals are so useful.''', '$1,840 ÷ 80 hours = *$23 an hour*. We’re looking for one person.', pause=True)
chain('Step 3 · Compare', 'So *what happened?*', [('We looked', 'A leaver', 'A packer on $23 an hour left on October 9.'), ('We checked', 'Our mistake', 'HR never told the provider.'), ('We fixed it', 'Reversed', 'The provider pulled the payment back.'), ('We changed', 'Same day', 'HR now sends leavers on the *day they leave*.')], '''So what happened? We looked for somebody on $23 an hour and found them. A packer who'd left on October 9.

Whose mistake was it? Ours. The provider paid everybody on its list. HR never told them that the packer had gone.

The provider reversed the payment before it cleared. And we changed the process: HR now sends leavers across on the day that they leave.

This is the lesson of the whole deck. You can outsource the work. You can't outsource the responsibility. A perfect SOC 1 report wouldn't have caught this, because their controls worked. Ours didn't.''')
quiz([('A provider offers a Type 1 report dated June 30. What does it prove?', 'The controls were designed properly on that day. Not that they worked all year.'), ('The provider keeps its data with a cloud company, which the report leaves out. What do you do?', 'Ask for the cloud company’s own SOC report.'), ('Which three totals do you check every payday?', 'Number of people, hours, and gross pay.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. A Type 1 is a snapshot. It says the controls were in place and sensibly designed on June 30. It doesn't say they worked on July 1.

Question two. Read that section carefully. If another company is left out of the report, nobody's told you anything about it. Ask for their report too.

Question three. People, hours, and gross pay. It takes about two minutes.

If you missed one, rewatch microteach 9.6.''')
recap('That’s lecture nine', ['Read the report.', 'Mind the gap.', 'Check every payday.'], 'Lecture 10 · The general ledger', '''And that's lecture nine.

Read the SOC 1 report, find what it doesn't cover, and check three totals every payday. You can hand over the work and never the responsibility.

We've now been through revenue, expenditure, production and payroll. Next time, they all arrive in the same place. We close the books.

See you then.''')
