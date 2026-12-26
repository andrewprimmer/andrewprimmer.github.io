from wt_kit import *

deck('13A', 'Where would you look?', '13.1, 13.2', 'Use the audit risk model on four areas of a company, then plan where the testing hours go.')
cover('Where would *you look?*', 'Planning a risk-based audit.', [('HOURS WE HAVE', '200'), ('PLACES TO LOOK', '4')], '''Welcome to lecture thirteen. This is work-through 13A.

You've got 200 hours to audit Kestrel Cycles. You could spend 50 hours on each of four areas. It sounds fair. It's also a bad plan, because two of those areas are far more likely to be wrong than the others.

Today we work out where to look, using a formula with only three numbers in it. This goes with microteaches 13.1 and 13.2.''')
plan('Rate, solve, *plan*', [('Rate', 'How risky is each area?', 'Microteach 13.2'), ('Solve', 'How careful must we be?', 'Microteach 13.2'), ('Plan', 'Put the hours where it matters.', 'Microteach 13.2')], '''Three moves.

First, rate each area. How likely is it to go wrong, and how likely are the controls to miss it?

Second, solve. The audit risk model tells us how careful we need to be.

Third, plan. We put the hours where they'll do some good.''')
sort('First, who’s asking?', 'What *kind of audit* is it?', [('1', 'Are the financial statements fairly presented?', 'FINANCIAL', 'Usually an outside CPA firm.'), ('2', 'Is the warehouse wasting time and money?', 'OPERATIONAL', 'Often internal audit.'), ('3', 'Are we following the overtime rules?', 'COMPLIANCE', 'Against a law, rule or contract.'), ('4', 'Who can change the payroll program?', 'IT AUDIT', 'The controls inside the systems.'), ('5', 'Who took $18,000 from Duluth?', 'FORENSIC', 'The evidence may end up in court.')], '''Before we plan anything, what kind of audit are we talking about? Pause and name each one.

[Pause, then click to reveal each answer.]

Are the statements fairly presented? That's a financial statement audit.

Is the warehouse wasting money? Operational.

Are we following the overtime rules? Compliance.

Who can change the payroll program? An IT, or information systems, audit.

And who took $18,000 from Duluth? That's forensic. The evidence might go to court, so you collect it differently.

Today's is the first kind. But to do it, we'll need some of the fourth. The numbers in the financial statements come out of the systems.''')
tab('Step 1 · Rate', 'Two questions for *each area*', 'llrr', '''Area|What we know|Inherent risk|Control risk
Revenue|A bonus depends on it. Bundled contracts.|80%|50%
Inventory|Easy to steal, and the counts were off.|80%|80%
Payroll|Lots of it, but simple. Good controls.|50%|40%
Equipment|Only a few items, and they don’t move.|40%|50%''', '''Step one. For each area we ask two questions.

Inherent risk: how likely is this to be wrong if there were no controls at all? Revenue's high, because a bonus depends on it, and there are contracts with two promises in one price. Inventory's high too, because it's easy to steal. Equipment's low. There are a few items, and they don't go anywhere.

Control risk: how likely is it that the company's own controls would miss a mistake? For inventory, the counts keep coming up short, so we don't trust them much: 80 percent. Payroll's controls are good, so it's 40.

These are judgments. What matters is that you can explain them, and that you've written down why.''')
tab('Step 2 · Solve', 'How much risk can *we* take?', 'lrrrr', '''Area|Audit risk|Inherent|Control|Detection risk allowed
Revenue|5%|80%|50%|12.5%
Inventory|5%|80%|80%|?*7.8%*
Payroll|5%|50%|40%|?25%
Equipment|5%|40%|50%|?25%''', '''Step two. The model says that audit risk equals inherent risk times control risk times detection risk.

Audit risk is the chance that we give a clean opinion when we shouldn't. We want that to be low: 5 percent. We can't change the first two. They belong to the company. The only one that we control is detection risk, the chance that our own tests miss something.

So turn it around. Detection risk equals 5 percent, divided by inherent times control. For revenue: 80 percent times 50 percent is 40 percent. 5 divided by 40 is 12.5 percent. Now you do the other three. Pause and try.

[Pause, then click to reveal each answer.]

Inventory: 80 times 80 is 64 percent. 5 over 64 is 7.8 percent. Payroll: 50 times 40 is 20 percent. 5 over 20 is 25 percent. Equipment: 40 times 50 is 20, so 25 percent as well.''', 'Detection risk = 5% ÷ (inherent × control). *Low means look harder.*', pause=True)
vs('Read it the right way round', 'A *lower* number means more work', ('PAYROLL', '25%', 'We can live with a 1 in 4 chance that our tests miss something. *Fewer* tests.'), ('INVENTORY', '7.8%', 'Only 1 in 13. Bigger samples, better evidence, done at *year end*.'), '''This is where people go wrong, so let's slow down.

A detection risk of 25 percent doesn't mean that payroll is riskier. It means that we can afford a 1 in 4 chance of our tests missing something, because the company's own controls are good and the area's simple. So we do less.

Inventory is 7.8 percent. We can only afford about a 1 in 13 chance of missing something. So we do more. Bigger samples. Stronger evidence. We go and count the bikes ourselves. And we do it at year end, and not in October.

High risk of error, low detection risk, more work. Low risk of error, high detection risk, less work. Say it a few times. It'll be in the exam.''')
tab('Step 3 · Plan', 'Now spend the *200 hours*', 'lrrl', '''Area|Fair shares|My plan|What we’d do
Inventory|50|?80|?Count at year end. Test costs and write-downs.
Revenue|50|?70|?Read the contracts. Test cutoff.
Payroll|50|?30|?Test the controls. Compare with last year.
Equipment|50|?20|?Check the new ones. Recalculate depreciation.
=Total|200|200|''', '''Step three, the plan. You've got 200 hours. How would you share them out? There's no single right answer, but your order should follow the detection risk. Pause and have a go.

[Pause, then click to reveal mine.]

I'd put 80 hours into inventory and 70 into revenue. That leaves 30 for payroll and 20 for equipment.

Payroll and equipment came out the same, at 25 percent, but payroll's a much bigger number in the accounts, so it gets a bit more. That's materiality.

Compare that with fair shares. We've moved 50 hours away from places where we'd probably have found nothing.

And it isn't fixed. If we start on payroll and find two ghosts, the plan changes that afternoon.''', pause=True)
quiz([('Kestrel fixes its stock controls and control risk drops to 40%. What’s the new detection risk?', '5% ÷ (80% × 40%) = 15.6%'), ('Which of the three risks can the auditor change?', 'Only detection risk, by doing more or better tests.'), ('Internal audit reports to the CFO. Is that a problem?', 'Yes. They audit the CFO’s area. They should report to the audit committee.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 80 times 40 is 32 percent. 5 over 32 is 15.6 percent. It used to be 7.8. Better controls mean less audit work, and usually a smaller bill.

Question two. Only detection risk. The auditor assesses the other two, but can't change them.

Question three. It's a problem. You can't easily criticize the person who decides your salary. Internal audit should report to the audit committee.

If you missed one, rewatch microteach 13.2.''')
recap('That’s 13A', ['Rate the risk.', 'Solve for ours.', 'Spend it there.'], '13B · Try to break it', '''That's 13A.

Rate the risk, solve for the part that we control, and spend the hours where it matters.

We gave payroll only 30 hours because we said that its controls are good. Are they? Next time, we find out, by feeding the payroll program some rubbish and seeing what it does with it.

See you then.''')

deck('13B', 'Try to break it', '13.3', 'Design test data for a payroll program, predict the results, and find two faults it has been hiding.')
cover('Try to *break it*', 'Testing a program with test data.', [('TESTS', '6'), ('FAILED', '3')], '''Welcome back. This is work-through 13B.

Kestrel's payroll program has a set of rules in it. Management says they work. Lots of auditors would look at a few paychecks, see that they add up, and move on.

Today we do something more fun. We make up some transactions, some good and some ridiculous, feed them in, and see what the program does. That's called test data. It goes with microteach 13.3.''')
plan('Rules, predict, *run*', [('Rules', 'What should it do?', 'Microteach 13.3'), ('Predict', 'Work it out by hand first.', 'Microteach 13.3'), ('Run', 'Compare, and explain.', 'Microteach 13.3')], '''Three moves.

First, the rules. What is the program supposed to do?

Second, predict. We work out the right answer by hand, before we run anything. That's important. If you run it first, you'll look at the answer and think that it seems fine.

Third, run it, compare, and explain what's gone wrong.''')
vs('Three ways to audit a system', 'Around it, or *through it?*', ('AROUND THE COMPUTER', 'In and out', 'Take a time sheet, find the paycheck, check they agree. *Never look inside*.'), ('THROUGH THE COMPUTER', 'Test the logic', 'Send in cases that ought to fail, and see if the program *stops them*.'), '''There are different ways to audit a system. You can go around it. Take a time sheet, take the paycheck, and check that they agree. It's simple. But you'll only see the cases that happened to come up. If nobody worked 72 hours this month, you'll never find out what the program would have done.

Or you can go through it. You test the logic itself, with cases that you've made up.

There's also auditing with the computer, which means using software to go through all the data. That's next time.

Today, we're going through.''')
memo('Step 1 · Rules', 'What it’s *supposed* to do', ['#PAYROLL PROGRAM: ONE WEEK, ONE EMPLOYEE', '1. The employee number must be in the HR file.', '2. The hours must be more than 0 and no more than 60.', '3. The first 40 hours are paid at the employee’s normal rate.', '4. Hours over 40 are paid at 1.5 times the normal rate.', '5. Anything that breaks rule 1 or rule 2 is rejected, and goes on an error report.'], '''Step one. Here are the rules, from the program's documentation. Let me read them.

The employee has to be in the HR file. The hours have to be more than 0 and no more than 60. The first 40 hours are at the normal rate. Over 40, it's time and a half. And anything that breaks the first two rules is rejected.

Good test data covers every rule, both ways. One case that should pass, one that should fail, and one that's right on the edge. The edges are where programmers make mistakes. Is 60 allowed, or not?

Think about what you'd send in.''')
tab('Step 2 · Predict', 'Six tests. What *should* happen?', 'llll', '''Test|Employee 101 earns $25 an hour|What it’s testing|Should be
1|101, 40 hours|A normal week|?$1,000
2|101, 44 hours|Overtime|?$1,000 + $150 = $1,150
3|101, 60 hours|The edge of the limit|?$1,000 + $750 = $1,750
4|101, 72 hours|Over the limit|?Rejected
5|101, − 8 hours|A silly number|?Rejected
6|999, 40 hours|Nobody has this number|?Rejected''', '''Step two. Here are my six. Employee 101 earns $25 an hour. What should the program do with each one? Pause and work it out.

[Pause, then click to reveal each answer.]

Test 1: 40 times $25 is $1,000.

Test 2: 4 hours of overtime at $37.50 is $150. $1,150.

Test 3: 60 is allowed, just. 20 hours at $37.50 is $750. $1,750.

Test 4: 72 hours is over the limit. Rejected.

Test 5: minus 8 hours. Rejected.

Test 6: there's no employee 999. Rejected.

Write those down before you run it. This is your standard.''', size=27, pause=True)
tab('Step 3 · Run', 'What *did* happen?', 'lllll', '''Test|What we sent|Should be|Was|Pass?
1|40 hours|$1,000|$1,000|?Pass
2|44 hours|$1,150|$1,100|?*Fail*
3|60 hours|$1,750|$1,500|?*Fail*
4|72 hours|Rejected|Rejected|?Pass
5|− 8 hours|Rejected|Rejected|?Pass
6|Employee 999|Rejected|Paid $1,000|?*Fail*''', '''Step three, run it. Here are the results. Which tests failed, and what's causing it? Pause and try.

[Pause, then click to reveal each answer.]

Tests 1, 4 and 5 pass.

Tests 2 and 3 fail, and they fail for the same reason. 44 hours came out at $1,100. That's 44 times 25. 60 hours came out at $1,500, which is 60 times 25. The program's paying overtime at the normal rate. Rule 4 is broken.

And test 6. The program paid $1,000 to employee 999, who doesn't exist. Rule 1 isn't working. Remember the ghosts from lecture nine? This is how you get them.

So it's three failed tests and two faults.''', pause=True)
tab('So what?', 'Put a *price* on it', 'lrl', '''The overtime fault|Amount|How
Underpaid for each overtime hour|?$12.50|$37.50 − $25.00
Overtime hours in a month, all staff|120|From the time records
Underpaid each month|?$1,500|120 × $12.50
Over two years|?$36,000|24 × $1,500, before any penalties''', '''A finding needs a number, or nobody'll act on it. Kestrel's staff work about 120 overtime hours a month between them. What's the fault costing them? Pause and work it out.

[Pause, then click to reveal each answer.]

They're losing $12.50 on every overtime hour. That's $1,500 a month. The fault came in with an update two years ago, so $36,000. And this is wages. It's the law. There could be penalties on top, and Kestrel has to pay it back.

Notice who's been hurt. The staff. An audit isn't only about protecting the company's money.

And ask the next question. How did a broken update get into live use? Somebody didn't test it. That's a general control: change management. So the payroll program's fault is really a finding about IT.''', pause=True)
quiz([('Should you run test data in the live payroll system?', 'No. Use a test copy, or you could really pay employee 999.'), ('How do you know that the test copy is the same program that runs live?', 'Compare the versions, and check the change log.'), ('Suggest one more test for rule 2.', '0 hours, 60.25 hours, or letters instead of a number. All should be rejected.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Not in the live system. Employee 999 might get a bank transfer. Use a copy.

Question two. That's the weak point of test data. You might have tested a perfect copy of the wrong version. Compare the versions, and look at the change log.

Question three. There are lots of answers. 0 hours: the rule says more than 0. 60.25: just over the edge. Or type the word "forty". All of those ought to be rejected.

If you missed one, rewatch microteach 13.3.''')
recap('That’s 13B', ['Predict first.', 'Then run it.', 'Then price it.'], '13C · Too many fours', '''That's 13B.

Predict the answer before you run the test, compare the two, and put a price on what you find.

Test data tells you whether the program works. It doesn't tell you what people have been up to. For that, you need all the real transactions. Next time, we look at 2,000 payments, and there are far too many fours.

See you then.''')


_exp = [30.1, 17.6, 12.5, 9.7, 7.9, 6.7, 5.8, 5.1, 4.6]
_act = [590, 346, 244, 316, 92, 128, 110, 96, 78]


def _bars():
    p = [f'<path d="M90 300H1540" stroke="#3A1807" stroke-width="4"/>']
    for i, (e, a) in enumerate(zip(_exp, _act)):
        x = 125 + i * 158
        he, ha = e * 8, a / 20 * 8
        odd = i in (3, 4)
        p.append(f'<rect x="{x}" y="{300 - he:.0f}" width="52" height="{he:.0f}" fill="#CDBE95"/><rect x="{x + 56}" y="{300 - ha:.0f}" width="52" height="{ha:.0f}" fill="{"#9A4A12" if odd else "#3A1807"}"/>')
        p.append(lab(x + 54, 330, str(i + 1), 30, '#3A1807'))
    p.append('<rect x="980" y="30" width="28" height="28" fill="#CDBE95"/>' + lab(1022, 45, 'Expected (Benford)', 25, '#2A211D', 'start') + '<rect x="980" y="72" width="28" height="28" fill="#3A1807"/>' + lab(1022, 87, 'Kestrel’s 2,000 payments', 25, '#2A211D', 'start'))
    return p


deck('13C', 'Too many fours', '13.4, 13.5', 'Test 2,000 payments with Benford’s law, drill into the odd digit, and decide what the pattern means.')
cover('Too many *fours*', 'Audit analytics and Benford’s law.', [('PAYMENTS', '2,000'), ('START WITH A 4', '316')], '''Welcome to work-through 13C, the last one for lecture thirteen.

Kestrel made 2,000 payments last year. 316 of them start with the digit 4. $4 something, $47, $4,900. There ought to be about 194.

Does that matter? It could be nothing. Today we find out, starting with a strange piece of math and ending with one supplier. This goes with microteaches 13.4 and 13.5.''')
plan('Count, drill, *decide*', [('Count', 'Compare first digits.', 'Microteach 13.4'), ('Drill', 'Go where it’s odd.', 'Microteach 13.4'), ('Decide', 'Reason, or red flag?', 'Microteach 13.5')], '''Three moves.

First, count. We count how many payments start with each digit, and compare that with what we'd expect.

Second, drill. We go into the part that looks odd.

Third, decide. Is there a good reason for it, or is it a red flag? And how do we get the computer to watch for it from now on?''')
dia('Step 1 · Count', 'The first digit of *every payment*', 350, _bars(), 'Bar chart of the share of payments by first digit. Expected shares fall smoothly from 30 percent for 1 to 5 percent for 9. Actual payments follow this except that digit 4 is much higher than expected and digit 5 is much lower.', '''Step one. You'd think that every first digit would turn up equally often. They don't. In a lot of real data, about 30 percent of numbers start with a 1, 18 percent with a 2, and so on, down to under 5 percent for a 9. That's Benford's law.

Here's why, roughly. To get from $1,000 to $2,000, a number has to double. To get from $9,000 to $10,000, it only has to grow by 11 percent. So amounts spend a lot longer starting with a 1.

The pale bars are what Benford expects. The dark ones are Kestrel's payments. Pause, and find the two digits that don't fit.

[Pause.]

Four is far too high. And five is far too low. It's as if a lot of fives have turned into fours.

Hold on to that thought. Who'd want a five to be a four?''', 'Pale = expected. Dark = actual. *Which two don’t fit?*'  )
tab('Step 1 · Count', 'How far *out* are they?', 'lrrrr', '''First digit|Expected share|Expected of 2,000|Actual|Difference
3|12.5%|250|244|− 6
4|9.7%|?194|316|?*+ 122*
5|7.9%|?158|92|?*− 66*
6|6.7%|?134|128|?− 6''', '''Let's put numbers on it. Benford expects 9.7 percent to start with a 4. What's that out of 2,000, and how far out are we? Do 4, 5 and 6. Pause and try.

[Pause, then click to reveal each answer.]

9.7 percent of 2,000 is 194. We've got 316. That's 122 too many.

7.9 percent is 158. We've got 92. That's 66 too few.

And 6 is 134 against 128, which is nothing. Real data always wobbles a bit.

This isn't proof of anything. It's a direction. We had 2,000 payments and no idea where to start. Now we've got 316, and a question.''', pause=True)
tab('Step 2 · Drill', 'Which *fours?*', 'lrl', '''Payments that start with a 4|How many|Anything odd?
$4.00 to $4.99 and $40 to $49|61|?No. Postage and small supplies.
$400 to $499|78|?No. Lots of different suppliers.
$4,000 to $4,499|47|?No. Looks normal.
$4,500 to $4,999|*130*|?*84 of them to one supplier*
=Total|316|''', '''Step two, drill. We break the 316 into size bands. Which band would you look at? Pause and think about why.

[Pause, then click to reveal each answer.]

The small ones are postage and supplies. The hundreds are spread over lots of suppliers. $4,000 to $4,499 looks normal.

But there are 130 payments between $4,500 and $4,999. And 84 of those went to one supplier.

Now the missing fives make sense. At Kestrel, a manager has to approve any supplier payment over $5,000. So if you've got a bill for $9,800 and you don't want anybody to look at it, you'd turn it into two bills for $4,900.''', pause=True)
memo('Step 2 · Drill', 'Meet *Northgate Services*', ['#WHAT THE FILES SAY', 'Added as a supplier in January. No website. The address is a mailbox store.', '84 payments, averaging $4,870. That’s *$409,080* in the year.', 'Every invoice says “consulting”. The invoice numbers run 1 to 84, with no gaps.', 'Not one has a purchase order. All 84 were approved by the same person.'], '''Here's what the files say about that supplier. Read it, and write down everything that bothers you. I've got five. Pause and try.

[Pause.]

One: it's new, and its address is a mailbox store.

Two: 84 payments averaging $4,870 is $409,080, and every one of them was under the limit.

Three: "consulting". There's nothing to count at the receiving dock.

Four, and this is my favorite: the invoice numbers run from 1 to 84 with no gaps. So Kestrel is its only customer.

Five: no purchase orders, and one person approved the lot.

Any one of those could be innocent. All five together is something you take to the audit committee today.''', pause=True)
sort('Step 3 · Decide', 'Fraud, or a *good reason?*', [('1', 'Hundreds of payments of exactly $49.95', 'GOOD REASON', 'A monthly software fee. Benford doesn’t fit fixed prices.'), ('2', '40 payments of $4,950, all to one supplier', 'RED FLAG', 'Just under the limit. Look at who approved them.'), ('3', 'All the invoice numbers start with a 1', 'GOOD REASON', 'They’re labels, and not amounts. Don’t test them.'), ('4', 'No payments at all begin with a 7', 'RED FLAG', 'With 2,000 payments, you’d expect about 116.')], '''Step three. Not everything that breaks Benford is a fraud. For each of these, is there a good reason, or is it a red flag? Pause and decide.

[Pause, then click to reveal each answer.]

Hundreds of payments of $49.95: a software subscription. Benford needs amounts that vary naturally. Fixed prices don't.

40 payments of $4,950: a red flag.

Invoice numbers that all start with a 1: a good reason. They're labels that count upward. They aren't amounts, so Benford has nothing to say about them.

No sevens at all: a red flag. You'd expect about 116. Perhaps some data's missing, or somebody has been inventing numbers. People who make up numbers are bad at being random.''')
grid('From now on', 'Let the computer *keep watch*', [('EVERY NIGHT', 'Just under the limit', 'More than 3 payments a month to one supplier between $4,500 and $5,000.'), ('EVERY NIGHT', 'New and busy', 'Any supplier under 90 days old that’s been paid over $10,000.'), ('EVERY NIGHT', 'No purchase order', 'Any payment over $1,000 without one.'), ('THE CATCH', 'Somebody has to read it', 'An alert that nobody looks at is only a log of what you missed.')], '''We found this once a year. By then it had cost $409,080. How do we find it in the first month?

We write rules, and the system checks every payment, every night. That's continuous monitoring.

More than three payments a month just below the limit. A new supplier that's suddenly busy. Anything over $1,000 without a purchase order. Northgate would have set off all three in January.

Here's the catch. Somebody has to read them. If you get 200 alerts a day, you'll stop looking. So start with three good rules, tune them until most of the alerts are worth reading, and then add a fourth.''')
quiz([('Benford expects 30.1% ones. How many in 500 payments?', 'About 150.'), ('Would Benford work on employees’ heights in inches?', 'No. They nearly all start with 6 or 7. The range is too narrow.'), ('You’ve found 37 possible duplicate payments. What do you tell the client?', 'Nothing yet. Check the invoices first. Some will be real repeats.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 30.1 percent of 500 is about 150.

Question two. No. Heights are nearly all between 60 and 77 inches, so they start with a 6 or a 7, and a few with a 5. Benford needs numbers that spread over several sizes: tens, hundreds, thousands.

Question three. Don't say anything yet. A possible duplicate is a question. Pull the invoices. Some of them will be two real deliveries for the same amount.

If you missed one, rewatch microteach 13.4.''')
recap('That’s lecture thirteen', ['Count the digits.', 'Drill down.', 'Then ask people.'], 'Lecture 14 · Emerging technologies', '''And that's lecture thirteen.

Count the digits, drill into what's odd, and then go and ask people. The computer finds the question. You find the answer.

We're nearly there. In the last lecture, we look at what's coming: bots, AI, and software that can draw your process for you. And we ask the same question that we've asked all the way through. Can I trust it?

See you then.''')
