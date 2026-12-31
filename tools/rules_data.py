# Rulebook search data for rules.html and the app. Each entry: (game, section title, html).
# Released games carry their whole rulebook. Coming-soon games carry what's settled; the full rulebook ships with the files.
def ul(*a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def ol(*a): return '<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'

GENERAL=[
 ('Printing','What paper should I use?',ul('Plain printer paper works for the rulebook, board and score sheets.','Cardstock (65 to 110 lb) works best for cards, mats and tokens. Most home printers take it from the rear tray.','Every page is US Letter. On A4 paper, print at "Actual size" or "Fit to page".')),
 ('Printing','Printer settings',ul('Print at 100% or "Actual size" so cards line up with their cut lines.','For double-sided cards, use the fronts-and-backs file and flip on the short edge. If your printer drifts, print fronts only and play with blank backs.','Turn off "borderless" printing; it enlarges the page.')),
 ('Printing','Cutting cards and pieces',ul('Follow the dashed lines. A paper trimmer is fastest; scissors work fine.','Cards fit standard poker sleeves (63.5 by 88 mm). Sleeves let you shuffle without marking the cards.','Lost a card? Print just that page again.')),
 ('Printing','Printing the board',ul('Boards print on four Letter pages. Trim the white edge on two sides and tape them together on the back.','Or send the poster file to a print shop for one big sheet.')),
 ('Buying','How do I get the files?',ul('Click "Buy the files" on a game page. After you pay, you get a download link by email straight away.','It is a digital product. Nothing is shipped.','You can print as many copies as you like for your own household.')),
 ('Buying','Refunds and help',ul('If the files won\u2019t open or print correctly, tell us within 14 days. We\u2019ll fix it or refund you.','Reply to your order email, or write to chris@printableboardgame.com.')),
 ('Buying','When do Coming soon games go on sale?',ul('Every game on the shelf has been designed and balance-tested. Each one goes on sale once its art and print files are finished.','Prices shown on Coming soon games are the planned prices.')),
 ('Playing','Ties, first games and fairness',ul('Every Cut & Deal rulebook has a tiebreak, so a game always has one winner (co-op games: you win or lose together).','Many games give first-time players a small head start in their first game only. It is written in that game\u2019s rules.','We test each game with thousands of simulated games so no seat has an unfair edge and skill wins out.')),
]

LASTCAST=[
 ('Setting up',ol('Put out the board. Shuffle the three catch decks separately.','Shuffle the conditions and tackle decks.','Hour marker on 6 AM, tide marker on Rising.','Each captain takes a mat, a boat, a fuel marker on 12 and four bait cards. Boats start at the Marina.','Deal two hidden tackle cards to each captain.','Give the lead captain marker to whoever caught a fish most recently. Set out both bonus markers.')),
 ('The hour, step by step',ol('<b>Move the clock.</b> Skip this at 6 AM. The tide also moves at 8 AM, 10 AM and noon.','<b>Flip a conditions card.</b> It affects everyone for this hour only.','<b>Pick bait.</b> Everyone puts one bait card face down.','<b>Run your boats,</b> lead captain first, then clockwise. Spend no more than 3 fuel.','<b>Reveal and cast.</b> Each captain takes a full casting turn, lead captain first.','<b>Sort the livewell.</b> Keep any five fish, take your bait back and pass the lead.')),
 ('Casting and snags',ul('Flip cards from the deck that matches your spot, one at a time.','If the fish eats your bait, you land it. If not, discard it and ignore its text.','Your first snag does no harm. Your second breaks your line: lose every fish you landed this hour, and stop.','Fish already in your livewell are safe.','Stop whenever you like. You must stop when you land your third fish.','On your spot\u2019s best tide, ignore your first snag. If conditions help too, ignore two.')),
 ('Text on the fish',ul('<b>Add weight:</b> the fish keeps the extra pounds all game.','<b>Also counts as a snag:</b> you land it, then treat it as a snag. If that breaks your line, you lose this fish too.','<b>Steals your bait:</b> keep casting this hour, then park that bait for the next hour.','<b>Ignore your next snag:</b> this hour only.')),
 ('Boats, fuel and the Marina',ul('Follow the dashed routes and pay the fuel shown. You can\u2019t stop partway along a route.','Each circle holds one boat. You can pass through a full spot, but you can\u2019t stop there.','End your run at the Marina and you don\u2019t cast. Fill up to 12 fuel and draw one tackle card.','Out of fuel? You can still fish your spot. A Spare Fuel Can or a Tailwind gets you moving again.')),
 ('Race bonuses',ul('<b>Inshore slam:</b> a redfish, a speckled trout and a flounder. First captain 22 lb, others 12 lb.','<b>Inlet mix:</b> four different kinds of inlet fish. First captain 20 lb, others 10 lb.','You must still have the full set at the weigh-in to score it.')),
 ('Tackle cards',ul('Play them on your own turn, as many as you like, then discard them.','Hold up to three. If you draw a fourth, discard one.','Only a Fluorocarbon Leader or a Landing Net can help with a broken line.')),
 ('The weigh-in and ties',ul('After the 1 PM hour, make one last run of up to 3 fuel with no casting.','If you can\u2019t reach the Marina, throw back your heaviest fish.','Count your best five fish. Only one can be from offshore. Add any bonus. The most pounds wins.','Ties go to the heaviest single fish, then to the most fuel left.')),
 ('Two or three captains',ul('<b>Two captains:</b> every spot holds only one boat.','<b>Three captains:</b> don\u2019t pass the lead. The captain with the lightest livewell leads next.')),
 ('Empty decks and other questions',ul('If a deck runs out, shuffle its discard pile.','You can skip casting. Stay where you are and flip nothing.','You can keep an extra offshore fish, but only one scores.')),
]

DEADHEAD=[
 ('Setting up',ol('Board in the middle, Today marker on day 1.','Shuffle the load, road, inspection and dispatch decks. Upgrades go in three face-up stacks.','Deal a row of loads face up: 5 for two drivers, 6 for three, 7 for four.','Each driver takes a mat, a truck and markers. Fuel on 10, empty on 0. Take $10 and 2 hidden dispatch cards.','Whoever drove farthest today leads. The driver to their right goes last and gets $1 extra.','Pick starting cities, last driver first. No two trucks start in the same city.')),
 ('How each day works',ol('<b>Flip a road card.</b> It sets today\u2019s fuel price and any special conditions.','<b>Refresh the loads.</b> Skip on day 1. Discard the oldest load, then fill the row.','<b>Take turns,</b> lead driver first, clockwise.','<b>End the day.</b> Pass the lead left and move the Today marker.')),
 ('Your turn',ol('<b>Upgrade:</b> Reefer Trailer $12, Flatbed Trailer $14, Sleeper Cab $5 (drive 5 blocks).','<b>Book one load</b> if your Booked slot is empty. Put a due marker on its due day.','<b>Drive</b> up to 4 blocks, 1 fuel each. In any city you pass, for free: pick up your booked load, deliver, buy fuel up to 10.')+'<p>Move your empty marker up 1 for each block you drive with nothing on your trailer.</p>'),
 ('Load types',ul('<b>Dry van</b> (36 cards): everyone can haul it.','<b>Reefer</b> (12): needs a Reefer Trailer.','<b>Flatbed</b> (12): needs a Flatbed Trailer.','You can book a load you can\u2019t haul yet, but not pick it up.')),
 ('Late loads, fuel and overtime',ul('Lose $3 of a load\u2019s pay for each day it is late. Pay never drops below $0.','Out of fuel with no money for it? A fuel truck comes: pay $6 (or all you have), gain 4 fuel.','<b>Overtime:</b> once a turn, drive 1 extra block, then flip an inspection card. Pulled Over costs $4 and 2 blocks next turn.','Pay $3 to discard a booked load you haven\u2019t picked up.')),
 ('Race bonuses',ul('<b>Four Corners:</b> deliver in all four regions. First driver $10, others $5.','<b>Full Fleet:</b> deliver a dry van, a reefer and a flatbed load. First driver $10, others $5.')),
 ('End of the game and ties',ol('After day 12, lose $3 for each load still carried or booked.','Fewest empty blocks gets $6 (all tied drivers get it).','The most money wins. Ties: more loads delivered, then fewer empty blocks.')),
 ('Quick questions',ul('Trucks never block each other.','You can pick up and deliver more than once a turn, but book only one load a turn.','The drive to a pickup counts as empty.','Buy fuel only in a city, not out on a road.','Regions: West (Seattle, San Francisco, Los Angeles, Phoenix), Mountain (Salt Lake City, Billings, Denver, Albuquerque), Central (Minneapolis, Kansas City, Chicago, Dallas, Memphis), East (New Orleans, Atlanta, Jacksonville, Columbus, New York).')),
]

# Settled rules for Coming soon games (from testing). Others show their summary only.
EXTRA={
 'Doubloon Showdown':[('Tied bids: the Captain\u2019s Coin','A tied highest bid goes to the tied player sitting closest after the Captain\u2019s Coin holder (the holder counts first). That player then passes the coin to their left.')],
 'Close Call':[('Answer cards','The answering partner holds cards 1 to 10 and plays each card once per game, so answers spread across the whole scale.'),('Levels','First Date 22 points, Going Steady 24, Soulmates 26, Legendary 28. Once a game, double one round.')],
 'Paws Home':[('Your pet, your call','Talk it over as a team, but each player decides about their own pet\u2019s dice.'),('Levels','Easy, Normal, Hard, Expert, and Legend for grown-ups with 3 pets. Kids alone: start on Easy. A kid with a grown-up: Hard.')],
 'Seed Secrets':[('Clues','A bee means a right flower in the right spot. A butterfly means a right flower in the wrong spot.'),('Scoring and ties','Crack 3 codes; the last code counts double. Ties: lowest total, then last code, then best code, then a sudden-death code.'),('First game','A first-time player sees one flower of each code they crack.')],
 'Wild Web':[('Scoring','Plants 1, grazers 3, hunters 5. +3 for each full chain (plant, grazer, hunter) in a habitat, +4 for all three habitats. Mushrooms are wild.'),('Ties','Most hunters, then most grazers, then the player later in turn order.'),('Turns','12 turns each with 2 players, 10 with 3, 9 with 4.')],
 'My Name Adventure':[('How to win','Collect every letter of the name and get the fox and the bunny to the castle before the moon rises. Each roll of 1 moves the moon.')],
 'Basket Bust':[('Worms','Roll the fruit dice and keep one kind. A third worm busts your turn, but you keep crates you already filled.')],
 'Sled Dog Derby':[('Bets','Bets are placed in secret and revealed together at the end of the round.')],
 'Home on Wheels':[('Postcards','Each player gets a secret Postcard with a personal goal.')],
}

EXTRA.update({
 'Party Crate':[
  ('What is in the crate','Eight quick games in one print: Fib or Fact, Category Clash, Sketch Relay, Speed Pitch, Hot Seat, Mime Time, One-Word Wonders and Last Word Standing. Play one for ten minutes or run all eight as a party night.'),
  ('Fib or Fact','The reader draws a card with a strange true fact and secretly decides to read it straight or swap in a fib of their own. Everyone else votes Fact or Fib. Each right vote scores 1; the reader scores 1 for every player fooled.'),
  ('Category Clash','Flip a letter card and a list of six categories, then write an answer for each in 90 seconds. Only answers nobody else wrote score. Blank or repeated answers score nothing.'),
  ('Sketch Relay','Write a phrase, pass it on. The next player draws it, the next writes what they think the drawing shows, and so on around the table. No points: the reveal is the fun.'),
  ('Speed Pitch','Draw a problem card and two random item cards, then pitch an invention in 30 seconds. Everyone else gives a secret thumbs-up chip to their favorite pitch that is not their own.'),
  ('Hot Seat','One player answers a question card about themselves in secret. Everyone else writes a guess. Each match scores 1 for the guesser and 1 for the player in the hot seat.'),
  ('Mime Time','Act out the card with no words or sounds while your team guesses inside 60 seconds. Teams alternate; three skips per turn.'),
  ('One-Word Wonders','Teams of two or more. One player gives one-word clues, one at a time, until their team says the secret word. Fewer clues scores more: 5 points for one clue down to 1 point for five.'),
  ('Last Word Standing','Say a word that fits the category card before the sand timer runs out, with no repeats. Pause or repeat and you are out for the round. Last player in scores 3, second-to-last 1.'),
  ('Winning and ties','Keep score on the score sheet across the night. Most points wins. Tied? Play one sudden-death round of Fib or Fact between the tied players; the first right answer wins.')],
 'Shower Party Pack':[
  ('What is in the pack','Matching baby-shower and bridal-shower versions in two color themes: bingo, guess the photo, word scramble, he said she said, the price is right, advice and wishes cards, emoji riddles, and an answer key for the host.'),
  ('Shower bingo','Guests fill their own blank card with gifts they expect, then mark them off as presents are opened. First full row calls Bingo. Thirty pre-filled cards are included too, each one different.'),
  ('The price is right','The host writes in real prices for ten everyday items before the party, from their own receipts or a store website, so the prices are current. Closest guess without going over scores each item.'),
  ('He said, she said (bridal)','The host asks the couple ahead of time; guests guess who said each line. Most right answers wins.'),
  ('Guess the photo','Guests bring a childhood photo or the host collects them. Number them on the display card and guests match numbers to names.'),
  ('Ties and prizes','Every scored game has a tiebreak printed on its sheet, usually the closest guess on a bonus question, so each game has one prize winner.')],
})

# Added by the nightly new-game run, Dec 29 2026 (both passed the 20,000-game tests).
EXTRA.update({
 'Bushel Split':[
  ('What is in the box','35 fruit cards: 5 cherries, 6 plums, 7 pears, 8 apples and 9 lemons, plus a scoring card. Poker-size cards on four US Letter sheets.'),
  ('A round','The splitter deals 4 fruit cards face up and 1 face down, then splits all 5 into two baskets. Each basket needs at least one card, and nobody looks at the face-down card. The other player takes either basket and the splitter gets the rest. Then turn the hidden card over. Swap jobs every round and play 6 rounds; 5 cards stay unseen in the deck.'),
  ('Scoring','For each fruit, whoever has more of it scores: cherries 7, plums 5, pears 4, apples 3, lemons 2. If you have the same number of a fruit, nobody scores it. The higher total wins.'),
  ('Ties','More cherries wins, then more plums, pears, apples and lemons. Still tied: the player who split the last round wins.'),
  ('First game','A player in their first game draws one card from the deck before round 1 and keeps it.')],
 'Mudpaw Dam':[
  ('What is in the box','24 log cards, a dam and flood board, and 3 level cards. You also need 4 ordinary six-sided dice.'),
  ('The logs','Small logs take 2 dice and add 1 to the dam: a pair, two dice adding to 9 or more, two dice adding to 5 or less, two dice adding to exactly 7, two odd dice, two even dice. Big logs take 3 dice and add 2: three in a row (like 3, 4, 5), three of a kind, three dice adding to 14 or more.'),
  ('Your turn','Roll the 4 dice. You may reroll any of them, up to two times. Then use your dice to build logs from the river of 3 face-up cards. Each die builds only one log, and a log needs exactly its number of dice. Built logs go on the dam; refill the river to 3.'),
  ('The flood','After every turn the flood rises 1. If you built nothing, it rises 1 more, and you may slide one river log under the deck and draw a new one.'),
  ('Winning','Reach the dam target before the flood reaches its mark and the whole team wins. If the flood gets there first, the team loses together.'),
  ('Levels','Trickle: dam 16, flood 13 (kids on their own). Creek: dam 18, flood 12 (a kid with a grown-up). River: dam 18, flood 11. Rapids: dam 20, flood 11 (grown-ups). Spring Flood: dam 20, flood 10 (grown-ups who like a real fight).'),
  ('Talking it over','Talk about every roll as a team, but whoever rolled makes the final call.')],
 'Lily Pad Lineup':[
  ('What is in the box','56 cards: four pond critters (dragonflies, snails, beetles and fish) numbered 1 to 12, plus 8 frogs. Frogs are worth 0 but count as any critter. Poker-size cards on seven US Letter sheets.'),
  ('Setting up','Deal each player 9 cards face down in a 3 by 3 pond, and turn 2 of them face up. Turn the top card of the deck face up to start the discard pile.'),
  ('Your turn','Take the top discard or draw from the deck. Swap the card into your pond in place of any card, face up or face down; the card you replace goes face up on the discard pile. If you drew from the deck, you may instead discard it and turn up one of your face-down cards.'),
  ('End and scoring','Everyone takes exactly 8 turns. Then turn up any face-down cards. Add up your card numbers, plus 10 for each row or column of three of the same critter.'),
  ('Ties and first game','Ties go to the player with more matching rows and columns, then the highest single card, then whoever went later in turn order. A player in their first game starts with 8 points.')],
 'Teacup Street':[
  ('What you need','A score sheet for each player, a pencil each and one ordinary six-sided die each.'),
  ('A turn','Everyone rolls their own die at the same time and draws that building in the next empty lot of any one of their three streets, left to right. 1 Cottage, 2 Garden, 3 Bakery, 4 Shop, 5 Park, 6 Lantern. After 15 turns all lots are full and the game ends.'),
  ('Scoring each street','Cottage: 1, plus 1 for each garden or park next to it. Garden: 1. Bakery: 1 for each cottage on its street, up to 3. Shop: 3 if it is the only shop on its street, otherwise 1. Park: 2. Lantern: 1, plus 1 for every two different other buildings on its street.'),
  ('Festival streets','A street with five different buildings is a festival street. Whoever finishes the first one scores 4 (if several players finish on the same turn, they all do). Every later festival street scores 2.'),
  ('Ties and first game','Ties go to more festival streets, then the best single street, then more cottages, then more parks, then a roll-off. A player in their first game starts with 2 points.')],
})

# Added by the nightly new-game run, Dec 30 2026 (both passed the 20,000-game tests).
EXTRA.update({
 'Bow and Stern':[
  ('What is in the box','16 river cards, a canoe mat with a water track, 3 lucky paddle tokens and a level card. Poker-size cards on US Letter sheets. You also need 6 ordinary dice, 3 for each paddler (two colors help).'),
  ('A river card','Each card shows a Rock rule, a Bend rule and a Speed number. Rules are things like: same number, add to 7, both odd, both even, one apart, add to 9 or more, add to 5 or less, three or more apart, or the same or one apart. Some rocks are big rocks.'),
  ('Each card, step by step','Flip the next river card. Both paddlers roll 3 dice and keep them hidden. Talk all you like before you roll, but after the roll never say or show your numbers. Starting with this card\u2019s lead paddler (swap every card), take turns placing one die at a time on one of your own three spots: Rock, Bend or Paddle. A placed die stays put.'),
  ('Checking the card','Your two Rock dice must follow the Rock rule, or add 1 water (2 on a big rock). Your two Bend dice must follow the Bend rule, or add 1 water. Your two Paddle dice must add up to the Speed number or more, or add 1 water. A clean run, with all three made, bails out 1 water.'),
  ('Lucky paddles','On your turn, before you place a die, you may spend a lucky paddle to reroll all the dice you have not placed yet. Each paddler can do this once per card.'),
  ('Winning and losing','Finish the whole trip and you both win. If the water reaches the sink line on your level, you tip over and lose together.'),
  ('Levels','Lazy River: 6 cards, sink at 9, 3 lucky paddles (kids on their own). Long Bend: 8 cards, sink at 10, 3 paddles (a kid with a grown-up). Rapids: 8 cards, sink at 8, 3 paddles. Whitewater: 8 cards, sink at 7, 2 paddles. Canyon Run: 10 cards, sink at 6, 2 paddles (for experts).')],
 'Spotty Garden':[
  ('What is in the box','6 different garden cards, each with 16 ladybugs showing 1 to 6 spots, plus a sheet of leaf counters (coins or cereal work too). You need one ordinary die, or one for each player.'),
  ('A round','Everyone rolls once (pass the die if you only have one). Count the dots and cover one ladybug on your card with that many spots. If they are all covered, you cover nothing this round.'),
  ('Winning','Get four in a row across, down or corner to corner and shout Spotty! Finish the round first, so everyone has the same number of rolls.'),
  ('Ties','If more than one player gets four in a row in the same round, whoever has covered more ladybugs wins. Still tied? Just those players keep playing rounds until only one of them makes another new row.')],
})
