from wt_kit import *

deck('8A', 'What does one bike cost?', '8.1, 8.2', 'Build a standard cost from a bill of materials and a routing, then work out what to order.')
cover('What does *one bike* cost?', 'Bills of materials and routings.', [('PARTS', '$280'), ('FINISHED', '$350')], '''Welcome to lecture eight. This is work-through 8A.

Kestrel Cycles has bought and sold bikes for years. Now it's going to build one: a simple city bike called the Prairie Commuter. It'll assemble it from parts in the back of the warehouse.

Before it makes a single one, two questions need answers. What does one cost? And what do we need to buy? Today we answer both. This goes with microteaches 8.1 and 8.2.''')
plan('Parts, time, *shopping list*', [('Parts', 'The bill of materials.', 'Microteach 8.2'), ('Time', 'The routing.', 'Microteach 8.2'), ('Shopping list', 'What to order for 60 bikes.', 'Microteach 8.1')], '''Three moves.

First, parts. The bill of materials, or BOM, is the recipe: what goes in, and how much of it.

Second, time. The routing is the method: what gets done, and how long it takes.

Third, the shopping list. If we want to build 60, what do we have to order?''')
tab('Step 1 · Parts', 'The *bill of materials*', 'lrrr', '''Part|How many|Cost each|Total
Frame|1|$95|?$95
Wheels|2|$38|?$76
Drivetrain|1|$64|?$64
Seat, bars, pedals, bell|1 set|$45|?$45
=Materials for one bike|||?$280''', '''Step one. Here's the recipe for one Prairie Commuter. One frame, two wheels, one drivetrain, and a set with the seat, handlebars, pedals and bell. Work out the material cost. Pause and try.

[Pause, then click to reveal each answer.]

The frame is $95. Two wheels at $38 is $76. The drivetrain is $64. The set is $45. That's $280.

The one that catches people is the wheels. The BOM says two. If somebody sets it up with a one in that box, every bike looks $38 cheaper than it is, and we'd run out of wheels halfway through the first batch. We'll put a number on that later.''', pause=True)
tab('Step 2 · Time', 'Add the *routing*', 'lrrr', '''Cost of one bike|Hours|Rate|Total
Materials, from the BOM|||$280
Assembly labor|1.25|$24|?$30
Overhead|1.25|$32|?$40
=Standard cost|||?*$350*''', '''Step two. The routing says that it takes an hour and a quarter to assemble one bike. Labor costs $24 an hour. Overhead, which is the rent, the power and the supervisor, is charged at $32 for every labor hour. Pause and finish the cost.

[Pause, then click to reveal each answer.]

Labor: 1.25 times $24 is $30. Overhead: 1.25 times $32 is $40. Add the $280 of materials, and the standard cost is $350.

"Standard" means it's what the bike should cost. When we actually build some, we compare the real cost with this one. The difference is a variance, and it tells the manager where to look.''', pause=True)
tab('Step 3 · Shopping list', 'What do we *order* for 60 bikes?', 'lrrrr', '''Part|Needed|On hand|On order|Buy
Frames|60|20|0|?40
Wheels|?120|150|0|?0
Drivetrains|60|15|25|?20
Seat and bar sets|60|0|0|?60''', '''Step three. We want to build 60 bikes. The system multiplies the BOM by 60, takes off what we already have and what's already on its way, and tells us what to buy. That's material requirements planning, or MRP. You be the computer. Pause and try.

[Pause, then click to reveal each answer.]

Frames: we need 60, we've got 20, so buy 40.

Wheels: 60 bikes, two each, is 120. We've got 150. Buy none.

Drivetrains: we need 60, we've got 15 and there are 25 on the way. That's 40, so buy 20.

And 60 sets of seats and bars.

If the stock record says there are 150 wheels and there are really 90, the system will tell you, very confidently, not to buy any. MRP is only as good as the BOM and the stock count.''', pause=True)
tab('What if?', 'One wrong *digit*', 'lrr', '''The BOM says…|2 wheels|1 wheel
Materials|$280|?$242
Standard cost|$350|?$312
Selling at $449, profit looks like|$99|?$137
On 800 bikes a year, profit is wrong by||?*$30,400*''', '''So what happens if the BOM says one wheel? Pause and work down the right-hand column. The selling price is $449.

[Pause, then click to reveal each answer.]

Materials drop to $242. The standard cost drops to $312. Profit looks like $137 a bike, when it's really $99.

Over 800 bikes a year, that's 800 times $38. The profit forecast is wrong by $30,400, because of one digit.

That's why a BOM is treated like the vendor file or the price list. It's master data. Few people can change it, somebody approves the change, and the system logs who did it.''', pause=True)
quiz([('Wheels go up to $42. What’s the new standard cost?', '$358. Two wheels, $4 more each.'), ('Assembly really takes 1.5 hours. What does the bike cost now?', '$280 + $36 + $48 = $364'), ('Which document tells the assembler what to do, and in what order?', 'The routing. The BOM only lists the parts.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. $4 more, times two wheels, is $8. So $358. If you said $354, you've forgotten a wheel.

Question two. Labor becomes 1.5 times $24, which is $36. Overhead becomes 1.5 times $32, which is $48. With the parts, that's $364. Notice that overhead moved too, because it's charged by the hour.

Question three. The routing.

If you missed one, rewatch microteach 8.2.''')
recap('That’s 8A', ['The recipe.', 'The method.', 'The shopping list.'], '8B · The bike that loses money', '''That's 8A.

The bill of materials is the recipe, the routing is the method, and together they give you a standard cost and a shopping list.

But there was something a bit lazy in there. We charged overhead at $32 an hour, the same for every bike. Next time, Kestrel adds a custom model, and that lazy rate makes a loss look like a profit.

See you then.''')

deck('8B', 'The bike that loses money', '8.4', 'Cost two products the traditional way and with activity-based costing, and see which one was hiding a loss.')
cover('The bike that *loses money*', 'Activity-based costing.', [('LOOKS LIKE', '+ $39'), ('REALLY', '− $17')], '''Welcome back. This is work-through 8B.

Kestrel now builds two bikes. The Prairie Commuter, made in big batches. And the Prairie Custom, made to order, in whatever color you like. According to the cost report, both make money. The sales team loves the Custom, and wants to sell more.

Today we cost them again, a better way, and find out that one of them loses $17 every time. This goes with microteach 8.4.''')
plan('Spread it, trace it, *decide*', [('Spread', 'One rate for everything.', 'Microteach 8.4'), ('Trace', 'Ask what causes the cost.', 'Microteach 8.4'), ('Decide', 'What do we do about it?', 'Microteach 8.4')], '''Three moves.

First, spread. We do it the old way, with one overhead rate for everything.

Second, trace. We ask what's really causing the overhead, and charge each bike for what it uses. That's activity-based costing, or ABC.

Third, decide. We'll have a different answer, so what should Kestrel do?''')
tab('The facts', 'Two bikes, *one workshop*', 'lrrr', '''This year|Commuter|Custom|Total
Bikes made|800|200|1,000
Assembly hours each|1.25|1.25|
Assembly hours in total|1,000|250|1,250
Batches (setups)|4|36|40
Materials and labor each|$310|$420|
Selling price|$449|$499|''', '''Here are the facts. 800 Commuters and 200 Customs. Both take an hour and a quarter to assemble.

The big difference is on the fourth line. The Commuters are made in 4 batches of 200. The Customs are made in 36 little batches, five or six at a time. And every time you change over, somebody has to stop, clean the paint line, change the tools and check the first one. That's called a setup.

Total overhead for the year is $40,000. The question is who should pay for it.''')
tab('Step 1 · Spread', 'One rate: *$32 an hour*', 'lrr', '''Each bike|Commuter|Custom
Materials and labor|$310|$420
Overhead: 1.25 hours × $32|?$40|?$40
=Cost|?$350|?$460
Selling price|$449|$499
Profit each|?$99|?$39''', '''Step one, the traditional way. $40,000 of overhead divided by 1,250 hours is $32 an hour. Both bikes take 1.25 hours. Work out the cost and the profit. Pause and try.

[Pause, then click to reveal each answer.]

Both bikes get $40 of overhead. The Commuter costs $350, and makes $99. The Custom costs $460, and makes $39.

So both are profitable. Sell more of both.

But look at that again. The same $40 each. One of them needed a setup every 200 bikes, and the other needed one every five or six. Does it feel right that they'd use the same amount of overhead?''', pause=True)
tab('Step 2 · Trace', 'What *causes* the overhead?', 'lrrrr', '''Activity|Cost|Caused by|How many|Rate
Setups|$16,000|Number of setups|40|?$400 a setup
Running the workshop|$24,000|Assembly hours|1,250|?$19.20 an hour
=Total overhead|$40,000|||''', '''Step two. We split the $40,000 by what causes it. $16,000 of it is spent on setups. The other $24,000 is spent on running the workshop, and that does depend on hours.

Now work out a rate for each one. Cost divided by how many. Pause and try.

[Pause, then click to reveal each answer.]

Setups: $16,000 divided by 40 is $400 for every setup.

Running the workshop: $24,000 divided by 1,250 hours is $19.20 an hour.

Same $40,000. We haven't found any new money, or lost any. We've just asked better questions about it.''', pause=True)
tab('Step 2 · Trace', 'Charge each bike for *what it uses*', 'lrr', '''Overhead|Commuter|Custom
Setups × $400|?4 → $1,600|?36 → $14,400
Hours × $19.20|?1,000 → $19,200|?250 → $4,800
=Total overhead|?$20,800|?$19,200
Bikes|800|200
Overhead for each bike|?*$26*|?*$96*''', '''Now charge each product. Commuter first. 4 setups and 1,000 hours. Then the Custom: 36 setups and 250 hours. Then divide by the number of bikes. Take your time. Pause and try.

[Pause, then click to reveal each answer.]

The Commuter: 4 setups is $1,600, and 1,000 hours is $19,200. Together, $20,800. Over 800 bikes, that's $26 each.

The Custom: 36 setups is $14,400, and 250 hours is $4,800. Together, $19,200. Over 200 bikes, that's $96 each.

Check the total. $20,800 plus $19,200 is $40,000. Good.

So it's $26 and $96, where we used to say $40 and $40.''', pause=True)
tab('Step 3 · Decide', 'So who’s *making money?*', 'lrr', '''Each bike|Commuter|Custom
Materials and labor|$310|$420
Overhead, traced|$26|$96
=Cost|?$336|?$516
Selling price|$449|$499
Profit each|?$113|?*− $17*''', '''Step three. Put it together. Pause and work out the profit on each.

[Pause, then click to reveal each answer.]

The Commuter costs $336 and makes $113. The Custom costs $516 and loses $17.

Every Custom that goes out of the door costs Kestrel $17. The sales team wants to sell more of them.

What would you do? You've got at least three choices. Raise the price: at $549 it would make $33. Make bigger batches: collect orders and build them once a month. Or make setups cheaper, with quicker tools.

What you wouldn't do is just stop making it. If the setups stop but the rent doesn't, some of that cost lands on the Commuter. ABC tells you where to look. It doesn't make the decision for you.''', pause=True)
quiz([('Kestrel makes Customs in 18 batches, not 36. Setups still cost $400. What’s the overhead for each one?', '18 × $400 + $4,800 = $12,000. ÷ 200 = $60.'), ('With that, does the Custom make money?', 'Yes. $420 + $60 = $480. Profit $19.'), ('A company makes one product. Does it need ABC?', 'No. All the overhead belongs to that product anyway.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. 18 setups at $400 is $7,200. Add $4,800 for the hours and you get $12,000. Divide by 200 bikes and it's $60 each.

Question two. $420 plus $60 is $480. Selling at $499, that's a profit of $19. Same bike, same price, bigger batches. That does assume the setup cost really goes away when we do fewer of them.

Question three. No. With one product, there's nobody else to share with.

If you missed one, rewatch microteach 8.4.''')
recap('That’s 8B', ['Don’t spread it.', 'Trace it.', 'Then decide.'], '8C · Count it, then explain it', '''That's 8B.

Spreading overhead evenly is quick, and it can hide a loss. Trace it to what causes it, and then decide.

Next time, we're back in the warehouse with a clipboard. The system says there are 12 e-bikes. Sam can only find 11. Where's the other one?

See you then.''')

deck('8C', 'Count it, then explain it', '8.5, 8.6', 'Compare a cycle count with the system, investigate the differences, and post only what’s really missing.')
cover('Count it, then *explain it*', 'Inventory counts and adjustments.', [('SYSTEM SAYS', '12 e-bikes'), ('SHELF SAYS', '11')], '''Welcome to work-through 8C, the last one for lecture eight.

Sam's just finished counting. The system says that Kestrel has 12 e-bikes. There are 11 on the shelf. An e-bike costs $1,250, and it's not the kind of thing you lose behind a cabinet.

Has it been stolen? Maybe. But the worst thing you can do now is guess. Today we do it in the right order. This goes with microteaches 8.5 and 8.6.''')
plan('Value, investigate, *adjust*', [('Value', 'Turn units into dollars.', 'Microteach 8.5'), ('Investigate', 'Find out why.', 'Microteach 8.5'), ('Adjust', 'Post only what’s really gone.', 'Microteach 8.5')], '''Three moves.

First, value. We turn the differences into dollars, so that we know which ones matter.

Second, investigate. We find out why, before we change anything.

Third, adjust. We correct the records for what's really missing, and nothing else.''')
tab('Step 1 · Value', 'The count, *in dollars*', 'lrrrrr', '''Item|System|Counted|Units|Cost|Difference
Ridgeline Trail Bike|40|40|0|$420|0
Volt E-Bike|12|11|?− 1|$1,250|?− $1,250
Summit Helmet|480|462|?− 18|$28|?− $504
Fortress U-Lock|250|250|0|$18|0
Inner Tube 4-Pack|800|812|?+ 12|$6|?+ $72
=Net difference|||||?− $1,682''', '''Step one. Here's the count. Work out the difference in units, and then in dollars. Pause and try.

[Pause, then click to reveal each answer.]

One e-bike short is $1,250. 18 helmets short is $504. 12 packs of inner tubes over is $72 the other way.

The net is $1,682 short.

But be careful with that net figure. The tubes are hiding some of the shortage. Always look at the lines one by one. A warehouse could be $50,000 short on one item and $50,000 over on another, and the net would be zero.

Now, which ones do we chase? Kestrel's rule is anything over $500. So that's the e-bike and the helmets.''', 'Never judge a count by its *net* difference.', pause=True)
sort('Step 2 · Investigate', 'Where did they *go?*', [('1', 'E-bike: shipped yesterday, not yet scanned out', 'NOT A LOSS', 'Post the shipment, and it’s right.'), ('2', '10 helmets: still in the receiving area', 'NOT A LOSS', 'Counted in the wrong place.'), ('3', '8 helmets: no trace at all', 'LOSS', '8 × $28 = $224. Write them off.'), ('4', '12 tube packs: extra on the shelf', 'GAIN', 'Miscounted when they arrived. Add $72.')], '''Step two, investigate. Sam and somebody from accounting go and look. Here's what they find. For each one, is it a real loss or not? Pause and decide.

[Pause, then click to reveal each answer.]

The e-bike was shipped yesterday, to Lakeside Sports. It's on a truck. Nobody's scanned it out yet. It isn't a loss. We post the shipment, and the record's right.

10 of the helmets are sitting in the receiving area. They were booked in and never put away. Not a loss.

8 helmets have no trace at all. That's a loss: 8 times $28 is $224.

And the 12 extra packs of tubes were miscounted when they arrived. That's a gain of $72.

Notice who's looking. Sam runs the warehouse, so he shouldn't be the only one explaining what's missing from it.''')
tab('Step 3 · Adjust', 'Post *only what’s real*', 'llrr', '''What we found|Account|Debit|Credit
E-bike shipped, not scanned|?Cost of goods sold|?1,250|
^|>?Inventory||?1,250
8 helmets lost, 12 tube packs found|?Inventory shrinkage|?152|
|>?Inventory||?152''', '''Step three. What do we post? Pause and write the entries.

[Pause, then click to reveal the entries.]

The e-bike: that's an ordinary shipment, just late. Debit cost of goods sold, credit inventory, $1,250. And make sure that Lakeside gets its invoice.

The helmets and the tubes: $224 lost, less $72 found, is $152. Debit inventory shrinkage, credit inventory. Many companies would post those two separately, so that you can see each one.

If we'd skipped step two, we'd have written off $1,682. We'd have recorded a theft that never happened, missed a sale that did, and probably upset Sam.

And somebody other than Sam approves the adjustment. Otherwise, stealing stock would be easy: take it, then adjust it away.''', 'If we hadn’t looked, we’d have written off *$1,682*, not *$152*.', pause=True)
tab('Count smarter', 'What should we count *most often?*', 'lrrrl', '''Group|Units|Value|Share of value|Count it
A · The three kinds of bike|77|$47,050|?67%|?Every month
B · Helmets|480|$13,440|?19%|?Every quarter
C · Locks and tubes|1,050|$9,300|?13%|?Twice a year
=Total|1,607|$69,790||''', '''One last idea. Kestrel has 1,607 items on the shelf. Counting all of them every month would be a waste of Sam's time. So we sort them by value. What share of the total is each group? And how often would you count it? Pause and try.

[Pause, then click to reveal each answer.]

The three kinds of bike are only 77 units, but they're 67 percent of the value. Count them every month.

Helmets are 19 percent. Every quarter.

Locks and tubes are 1,050 units and only 13 percent. Twice a year.

This is called ABC classification, which has nothing to do with activity-based costing. Sorry about that.

And the bikes could go further. Put an RFID tag on each one and a reader at the door, and the e-bike would have scanned itself out.''', pause=True)
quiz([('The system says 60, and we count 57, at $18 each. What’s the difference in dollars?', '− $54'), ('Sam’s count sheet has the system quantities printed on it. Good idea?', 'No. Count blind, or he’ll see what he expects to see.'), ('Who should be able to post an inventory adjustment?', 'Somebody who can’t touch the stock. And a second person approves it.')], '''Your turn. Pause and try all three.

[Pause, then click to reveal each answer.]

Question one. Three short, at $18, is $54.

Question two. No. A blind count, just like the receiving dock. If the sheet says 60, a tired person at five o'clock will find 60.

Question three. Somebody who can't touch the stock, and somebody else to approve it. That's custody, recording and authorization, kept apart.

If you missed one, rewatch microteach 8.5.''')
recap('That’s lecture eight', ['Value it.', 'Find out why.', 'Then post it.'], 'Lecture 9 · HR and payroll', '''And that's lecture eight done.

Put a value on the difference, find out why, and only then post it.

Next time, we look at the biggest cost in most companies, and the one that everybody checks personally: their own paycheck.

See you then.''')
