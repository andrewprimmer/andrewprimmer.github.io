from wt_kit import *

deck('5A', 'Which ERP fits?', '5.1, 5.2, 5.3, 5.4, 5.5', 'Match five companies to the kind of system that suits them, and explain why.')
cover('Which ERP *fits?*', 'Matching five companies to five systems.', [('COMPANIES', '5'), ('PERFECT ERPS', '0')], '''Welcome to lecture five. This is work-through 5A.

People often ask me which is the best ERP. It's a bit like asking which is the best vehicle. It depends whether you're moving a family or a piano.

Today we take five companies and match each one to a system that would suit it. This uses all of the lecture's product microteaches, 5.1 to 5.5.''')
plan('Ask, match, *defend*', [('Ask', 'Four questions about any company.', 'Microteach 5.6'), ('Match', 'Five companies, five systems.', 'Microteaches 5.1–5.5'), ('Defend', 'Say why, in one sentence.', 'Microteach 5.6')], '''Three moves.

First, ask. There are four questions that narrow the field quickly.

Second, match. Five companies, five systems.

Third, defend. Anybody can name a product. What an employer wants is the reason, in one clear sentence.''')
grid('Step 1 · Ask', 'Four questions that *narrow it down*', [('1 · SIZE', 'How big, how many countries?', 'Sales, sites, currencies and legal entities.'), ('2 · BUSINESS', 'Making, moving or serving?', 'Factories need production. Services need people and projects.'), ('3 · ALREADY HAVE', 'What’s in place now?', 'A Microsoft shop may want to stay one.'), ('4 · HEADED', 'Where in five years?', 'Buy for where you’re going, not only for today.')], '''Step one, four questions.

How big is it? And not just the sales figure. How many countries, how many legal entities, how many currencies?

What kind of business is it? If it makes things, it needs strong production planning. If it moves things, inventory and shipping. If it sells people's time, then HR, projects and expenses.

What does it already have? A company that runs on Microsoft may find it easier to add another Microsoft product.

And where is it headed? An ERP lasts ten years or more. You're buying for the company it'll be, and not only the company it is.''')
tab('Step 2 · Match', 'Meet the *five companies*', 'lll', '''Company|What it does|The detail that matters
A · Two-person bike repair shop|Services, few parts|One location, one owner, one tax return
B · Global tractor maker|Factories in 14 countries|Complex production, 60 legal entities
C · Online clothing brand|Sales doubling every year|New subsidiary in Canada, tiny IT team
D · Regional HVAC parts distributor|80 staff, two warehouses|Lives in Outlook and Excel
E · University|9,000 employees|Its biggest cost is people''', '''Step two. Here are five companies, all made up. Let me read them, and as I do, listen for the detail that matters.

Company A is a two-person bike repair shop. One location, one tax return.

B makes tractors in 14 countries. It has 60 legal entities and very complicated factories.

C is an online clothing brand. Sales double every year, it's just opened a subsidiary in Canada, and it has a tiny IT team.

D distributes heating and air conditioning parts. 80 people, two warehouses, and everybody lives in Outlook and Excel.

And E is a university with 9,000 employees. Its biggest cost by far is people.

Write down a system for each one before the next slide.''', 'Write down a system for each one *before you go on*.', size=27)
sort('Step 2 · Match', 'My *five matches*', [('A', 'Two-person repair shop', 'QUICKBOOKS / XERO', 'Accounting software. It doesn’t need an ERP.'), ('B', 'Global tractor maker', 'SAP S/4HANA', 'Built for complex, global manufacturing.'), ('C', 'Fast-growing clothing brand', 'ORACLE NETSUITE', 'Cloud, quick to add a subsidiary.'), ('D', 'HVAC parts distributor', 'MS DYNAMICS 365', 'Mid-size, and fits with Outlook and Excel.'), ('E', 'University', 'WORKDAY', 'Strong on people, with finance attached.')], '''Got your five? Let's compare. Here are mine.

[Click to reveal each answer.]

A, the repair shop: QuickBooks Online or Xero. That's accounting software, not an ERP, and it's all they need.

B, the tractor maker: SAP S/4HANA. Complex, global manufacturing is its home ground. Oracle Fusion would be a serious rival.

C, the clothing brand: Oracle NetSuite. It's in the cloud from the start, and you can add a subsidiary without starting again.

D, the parts distributor: Microsoft Dynamics 365, probably the Business Central version, which is aimed at small and mid-size companies.

E, the university: Workday. When people are your biggest cost, start with the system that was built around people.

If you chose something else, that's fine, as long as you can defend it.''')
tab('Step 3 · Defend', 'A name isn’t a *reason*', 'll', '''Weak answer|Strong answer
“SAP, because it’s the biggest.”|“SAP, because they plan production across 14 countries.”
“NetSuite, because it’s in the cloud.”|?“NetSuite, because they add subsidiaries often and have almost no IT staff.”
“Dynamics, because everybody knows Microsoft.”|?“Dynamics, because staff already work in Outlook and Excel, so training is shorter.”''', '''Step three, defend. Look at the difference between these two columns.

"SAP, because it's the biggest." That's a fact about SAP. It tells me nothing about the tractor company.

"SAP, because they plan production across 14 countries." That's a fact about the company, connected to what the product does.

Now you turn the other two weak answers into strong ones. Pause and write them.

[Pause, then click to reveal each answer.]

NetSuite, because they add subsidiaries often and have almost no IT staff. Dynamics, because the staff already work in Outlook and Excel, so the training is shorter.

The pattern is: product, because, something true about this company. Use it in the exam, and use it in an interview.''', 'Product + because + *something true about this company*.', pause=True)
quiz([('The bike repair shop’s owner has seen an advert for SAP S/4HANA. What do you say?', 'Far too much system. Accounting software covers what they do.'), ('The tractor maker’s HR team wants Workday. Can it run alongside SAP?', 'Yes. Many large firms do that. Budget for the link between them.'), ('D plans to buy a rival in Mexico. Which question does that change?', 'Size and where it’s headed: a second country, currency and legal entity.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. It's far too much system for two people. They'd spend more time running the software than fixing bikes.

Question two. Yes. Plenty of large firms use one system for HR and another for finance and production. But somebody has to build, and check, the connection between the two.

Question three. It changes size, and where they're headed. A second country means another currency, another legal entity and another set of tax rules. Ask for that in the demo.

If you missed one, go back to the microteach for that product.''')
recap('That’s 5A', ['Ask four questions.', 'Match the need.', 'Say why.'], '5B · Score the vendors', '''That's 5A.

There's no best ERP. There's one that fits this company, and you should be able to say why in a sentence.

But when three products all fit, how do you choose fairly? Next time, we score them, and I'll show you how the winner can change without anybody touching a score.

See you then.''')

deck('5B', 'Score the vendors', '5.6', 'Build a weighted scorecard for three vendors, find the winner, and test how safe the answer is.')
cover('Score the *vendors*', 'A weighted scorecard, step by step.', [('VENDORS', '3'), ('WINNER', 'It depends')], '''Welcome back. This is work-through 5B.

Let's go back to when Kestrel Cycles was choosing its ERP. It had seen demos from three vendors, and everybody had a different favorite. The sales team liked the pretty one. The controller liked the cheap one.

Today we choose properly, with a weighted scorecard. Get a calculator. This goes with microteach 5.6.''')
plan('Weigh, score, *shake*', [('Weigh', 'Decide what matters most.', 'Microteach 5.6'), ('Score', 'Multiply and add up.', 'Microteach 5.6'), ('Shake', 'Would a small change flip it?', 'Microteach 5.6')], '''Three moves.

First, weigh. We decide how much each thing matters, and we do it before we look at the vendors.

Second, score. We multiply each score by its weight and add them up.

Third, shake it. We change the weights a bit and see if the winner changes. If it does, we've learned something important.''')
tab('Step 1 · Weigh', 'Decide what matters *before the demos*', 'lrl', '''Criterion|Weight|Why Kestrel cares
Fit with how we work|35%|Stock, scanners and credit blocks
Five-year cost|25%|A small company, with a tight budget
Support|15%|No IT department of our own
Ease of use|15%|Warehouse staff, on scanners
Security|10%|Customer and bank data
=Total|100%|''', '''Step one, weigh. These are Kestrel's five criteria, and the weights add up to 100 percent.

Fit is the biggest, at 35 percent, because a system that doesn't match how you work costs you every day. Cost over five years is 25. Support and ease of use are 15 each. Security is 10.

You could argue with any of those, and you should. But argue now. The rule is that the weights are agreed, written down and signed before anybody sees a demo. You'll see why in a few minutes.''')
tab('Step 2 · Score', 'Scores *out of 10*', 'lrrrr', '''Criterion|Weight|Vendor A|Vendor B|Vendor C
Fit with how we work|35%|8|7|5
Five-year cost|25%|5|8|9
Support|15%|8|7|6
Ease of use|15%|6|8|9
Security|10%|9|7|6
=Simple total||36|37|35''', '''Step two, score. A small team watched every demo and scored each vendor out of 10, using the same script each time. The vendors are made up, so they're just A, B and C.

Vendor A fits best, but it's expensive. Vendor C is cheap and easy, but it can't do some of what we need. Vendor B is good at everything and best at nothing much.

If you simply add up the scores, they're almost level: 36, 37 and 35. But a simple total says that security matters just as much as fit, and we've already decided it doesn't. So we need to use the weights.''')
tab('Step 2 · Score', 'Now *multiply by the weights*', 'lrrrr', '''Criterion|Weight|Vendor A|Vendor B|Vendor C
Fit with how we work|35%|2.80|?2.45|?1.75
Five-year cost|25%|1.25|?2.00|?2.25
Support|15%|1.20|?1.05|?0.90
Ease of use|15%|0.90|?1.20|?1.35
Security|10%|0.90|?0.70|?0.60
=Weighted score|100%|7.05|?*7.40*|?6.85''', '''I'll do vendor A with you. Fit: 8 times 35 percent is 2.80. Cost: 5 times 25 percent is 1.25. Support is 1.20. Ease of use is 0.90. Security is 0.90. Add those up and you get 7.05.

Now you do B and C. Pause and work them out.

[Pause, then click to reveal each answer.]

Vendor B: 2.45, 2.00, 1.05, 1.20 and 0.70. That's 7.40.

Vendor C: 1.75, 2.25, 0.90, 1.35 and 0.60. That's 6.85.

So B wins, with 7.40 out of 10. Every score is a number between 0 and 10, so if you ever get an answer bigger than 10, check that your weights add up to 100.''', pause=True)
tab('Step 3 · Shake', 'Somebody wants to *change the weights*', 'lrrrr', '''Criterion|New weight|Vendor A|Vendor B|Vendor C
Fit with how we work|*50%*|4.00|3.50|2.50
Five-year cost|*10%*|0.50|0.80|0.90
Support|15%|1.20|1.05|0.90
Ease of use|15%|0.90|1.20|1.35
Security|10%|0.90|0.70|0.60
=Weighted score|100%|?*7.50*|?7.25|?6.25''', '''Step three, shake it. The demos are over. The sales manager, who loves vendor A, says: "Surely fit should be 50 percent, and cost only 10." It sounds reasonable. The scores don't change at all. Add up the new columns. Pause and try.

[Pause, then click to reveal the totals.]

A gets 7.50. B gets 7.25. C gets 6.25. Now A wins.

Not one score was changed. Only the weights moved, after everybody knew who they'd help. That's why you fix them first. If somebody wants to change a weight after the demos, ask what's changed about the business. If the answer is "nothing", leave it alone.

It also tells you something useful. A and B are close, and the choice comes down to one question: how much is a better fit worth to you in dollars?''', pause=True)
vs('Before you sign', 'Numbers open the *conversation*', ('THE SCORECARD SAYS', 'B by 0.35', 'A small lead, from five people’s opinions. It isn’t a fact.'), ('NOW GO AND CHECK', '3 calls', 'Ring three customers of the *same size*. Ask what went wrong, and what it really cost.'), '''So B wins by 0.35. Are we done? Not quite.

These are opinions turned into numbers. A gap of 0.35 is small. A scorecard is good at ruling out the wrong answer, vendor C here. It's not good at splitting two close ones.

So check. Ring three customers who are about your size, and choose them yourself if you can. Don't ask if they like it. Ask what went wrong, how late it was, and how much more it cost than the quote.

And write down why you chose. In three years' time somebody will ask.''')
quiz([('Score 6, weight 25%. What’s the weighted score?', '1.50'), ('The weights add up to 110%. What’s wrong with the result?', 'Every total is too high, and nobody agreed which criterion got the extra.'), ('One vendor can’t block orders over a credit limit, but it still scores 6.85. What should you have done?', 'Made that a must-have. Fail it, and you’re out before scoring.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 6 times 25 percent is 1.50.

Question two. The totals are inflated, and more to the point, nobody's decided what gives way. Weights force you to choose.

Question three. This is an important one. Some things aren't worth points. They're pass or fail. If a system can't do something you can't live without, take it off the list first, and score only the ones that are left.

If you missed one, rewatch microteach 5.6.''')
recap('That’s 5B', ['Weigh first.', 'Score second.', 'Then shake it.'], '5C · The real price tag', '''That's 5B.

Agree the weights before the demos, score everybody the same way, and then shake it to see if the answer holds.

One of those criteria was five-year cost, and I just gave you a score for it. Next time we work it out properly. The brochure says $60,000. The first year costs three and a half times that.

See you then.''')

deck('5C', 'The real price tag', '4.5, 5.6', 'Work out the five-year cost of a cloud and an on-premise ERP, and find when the answer would change.')
cover('The *real* price tag', 'Total cost of ownership.', [('THE BROCHURE', '$60,000'), ('YEAR ONE', '$210,000')], '''Welcome to work-through 5C, the last one for lecture five.

The brochure says $60,000 a year. When Kestrel added everything up, the first year came to $210,000. Nobody lied. The brochure was only talking about the software.

Today we work out the total cost of ownership for two options: one in the cloud, and one on Kestrel's own servers. This goes with microteaches 4.5 and 5.6.''')
plan('Once, yearly, *crossover*', [('Once', 'What do we pay to get started?', 'Microteach 5.6'), ('Yearly', 'What do we pay every year?', 'Microteach 4.5'), ('Crossover', 'When does the answer change?', 'Microteach 5.6')], '''Three moves.

First, the one-time costs. What do we pay to get started?

Second, the yearly costs, multiplied by five.

Third, the crossover. If we keep the system for longer than five years, does the answer change? That's the question most people forget to ask.''')
tab('Step 1 · Once', 'What it costs to *get started*', 'lrr', '''One-time cost|Cloud|On-premise
Software license|0|$180,000
Servers|0|$60,000
Implementation partner|$90,000|$110,000
Cleaning and moving data|$20,000|$20,000
Training|$25,000|$25,000
=Total to get started|?$135,000|?$395,000''', '''Step one. What do we pay once? The numbers are made up for this example, but the pattern is typical.

In the cloud there's no license to buy and no server. You're renting. But you still pay a partner to set it up, you still clean your data, and you still train your people.

On your own premises, you buy the license and the servers as well.

Add up both columns. Pause and try.

[Pause, then click to reveal the totals.]

The cloud is $135,000. On-premise is $395,000.

Look at the cloud column again. $135,000, and not a cent of it is the software. That's what catches people out. The partner, the data and the training often cost more than the product.''', pause=True)
tab('Step 2 · Yearly', 'What it costs *every year*', 'lrr', '''Yearly cost|Cloud|On-premise
Subscription|$60,000|0
Maintenance contract|0|$30,000
Support staff|$15,000|$20,000
=Total each year|?$75,000|?$50,000
Five years|?$375,000|?$250,000''', '''Step two. What do we pay every year?

In the cloud, the $60,000 subscription, and some of an employee's time to look after users. That's the brochure price, finally.

On-premise, there's a maintenance contract, plus somebody to look after the servers and the updates.

Add them up, and multiply by five. Pause and try.

[Pause, then click to reveal the totals.]

Cloud: $75,000 a year, $375,000 over five years. On-premise: $50,000 a year, $250,000 over five years.

So the cloud is cheaper to start and more expensive to run. Now put the two together.''', pause=True)
tab('Step 2 · Yearly', 'Five years, *all in*', 'lrr', '''Total cost of ownership|Cloud|On-premise
To get started|$135,000|$395,000
Five years of running it|$375,000|$250,000
=Five-year cost|?*$510,000*|?*$645,000*
Year one alone|?$210,000|?$445,000''', '''Add them together. What's the five-year cost of each, and what do we spend in the first year alone? Pause and try.

[Pause, then click to reveal each answer.]

Cloud: $510,000. On-premise: $645,000. Over five years, the cloud is $135,000 cheaper.

And the first year. Cloud is $135,000 plus $75,000, which is $210,000. That's three and a half times the brochure price. On-premise is $445,000.

For a small company, that first year can matter more than the total. You could choose the option that's cheapest over ten years and run out of cash in the first one.''', 'Cloud is *$135,000 cheaper* over five years.', pause=True)
tab('Step 3 · Crossover', 'What if we keep it for *longer?*', 'lrrl', '''Years|Cloud|On-premise|Cheaper
5|$510,000|$645,000|Cloud
8|?$735,000|?$795,000|?Cloud, just
10|?$885,000|?$895,000|?Nearly level
12|?$1,035,000|?$995,000|?On-premise''', '''Step three. The cloud costs $25,000 a year more to run. So the longer you keep it, the more the gap closes. Work out 8, 10 and 12 years. Start-up cost, plus the yearly cost times the number of years. Pause and try.

[Pause, then click to reveal each answer.]

At 8 years, the cloud's still ahead, $735,000 against $795,000. At 10 years they're nearly level. At 12, on-premise is cheaper.

You can find the crossover directly. On-premise costs $260,000 more to start and $25,000 a year less to run. 260 divided by 25 is 10.4 years.

But what have we left out? Servers don't last ten years. You'd replace them once, maybe twice. Add another $60,000 and the crossover moves out to nearly 13 years. For Kestrel, the cloud is the sensible choice.''', 'Crossover: $260,000 ÷ $25,000 = *10.4 years*.', pause=True)
quiz([('The subscription goes up to $70,000. What’s the new five-year cloud cost?', '$560,000. That’s $10,000 × 5 more.'), ('Which cost is most often underestimated: license, servers, or data and training?', 'Data and training. They’re people’s time, so nobody sends you a quote.'), ('Six staff spend a month on the project. It isn’t in the table. Is it a cost?', 'Yes. Their normal work still has to be done. That’s called backfill.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. $10,000 more a year, for five years, is $50,000. So $510,000 becomes $560,000. It's worth asking for a cap on price rises in the contract.

Question two. Data and training. A license comes with a quote. Your own people's time doesn't.

Question three. Yes, it's a cost. Somebody has to cover their normal jobs. It's called backfill, and leaving it out is how projects go over budget on paper before they've even started.

If you missed one, rewatch microteach 5.6.''')
recap('That’s lecture five', ['Start-up cost.', 'Yearly cost.', 'How many years?'], 'Lecture 6 · The revenue cycle', '''And that's lecture five done.

Add up what it costs to start, what it costs to run, and be honest about how many years you'll keep it.

We've now got a company, a database and an ERP. It's time to use them. In lecture six we start on the transaction cycles, with the one everybody likes best: selling something and getting paid.

See you then.''')
