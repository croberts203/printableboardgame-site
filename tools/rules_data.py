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

# Approved rules, summarized for the website (Dec 31, 2026). Source: the Cut & Deal rules docs and the Dec 21 balance audit.
EXTRA.update({
 'Dragonsworn': [
  ('What is in the box', '52 cards in four suits numbered 1 to 13: Dragonfire, Storm, Stone and Shadow. Each suit has its own color and shape. There is also a score page and a dealer token.'),
  ('A round', 'Play 8 rounds (7 with five players). Deal 1 card each in round 1, 2 in round 2, and so on. Everyone picks an oath in secret, the exact number of tricks they will win, and all show it at once on their fingers.'),
  ('Playing tricks', 'Follow the suit that was led if you can. The highest card of that suit wins, unless someone plays Dragonfire. Then the highest Dragonfire card wins. The winner leads the next trick.'),
  ('Scoring', 'Score 1 point for each trick you win, plus 10 if you won exactly your oath. The highest total after the last round wins, and ties share the win.'),
  ('Your first game', 'Apprentice Oath: in your first game only, missing your oath by exactly 1 still earns 2 bonus points.')],
 'Hawker Row': [
  ('What is in the box', '45 food cards in five kinds (noodles, dumplings, skewers, tea and sweets) worth 1 to 3, plus 9 lanterns, 10 regulars and a score sheet.'),
  ('A round', 'Deal 9 cards to each player. Everyone picks one card at the same time, places it in an empty space of their own 3 by 3 stall, and passes the rest. Pass left in round 1 and right in round 2.'),
  ('Scoring a stall', 'Food scores its value. A row or column of three foods scores 10 if they are all the same kind, or 5 if all three are different. A lantern scores 2 for each food touching its sides. A regular scores 2 for each food they love in their row and column.'),
  ('Winning', 'Score your stall, clear it and play a second round. The higher total wins. Ties are shared.'),
  ('Your first game', 'Rookie Stall: keep your picks in a pile and arrange all nine at the end of the round. You also start with a few points.')],
 'Blurry Photo': [
  ('What is in the box', '60 evidence cards in five kinds (footprints, photos, hair samples, audio and plaster casts) worth 1 to 6, and 10 hoax cards.'),
  ('A round', 'Going around the table, flip the top card into your case file, or close your file and bank its total. Keep going until everyone has closed or been debunked.'),
  ('Hoaxes', 'Your first hoax is a warning. A second one debunks your case, and you score 0 for the round. When only one hunter is still flipping, they get at most 2 more flips.'),
  ('Scoring and winning', 'A file with all five kinds of evidence earns 6 extra points. When someone has 150 or more at the end of a round, the highest total wins.'),
  ('Your first game', 'Lucky Charm: in your first game only, you are not debunked until your third hoax.')],
 'Liftoff Ledger': [
  ('What is in the box', '28 cards: payloads 1 to 20, a second copy of 8 to 13, and 2 comets. Print a rocket page for each player.'),
  ('A turn', 'Flip one card. Everyone writes that number in any empty box on their own rocket, all at once. A comet fits anywhere. After 15 flips every box is full.'),
  ('Scoring', 'Neighboring boxes that never go down make a run. Equal numbers are fine. A run of 2 scores 3, 3 scores 6, 4 scores 10 and 5 scores 15. A box on its own scores 0. Ties go to the longest single run.'),
  ('Playing alone', 'Beat 40 for a good launch and 55 for a perfect orbit.'),
  ('A tip', 'Put low numbers near the launch pad and high numbers near the nose, and leave room in the middle.')],
 'Off the Scale': [
  ('What is in the box', '11 target cards (0 to 10) and 25 scale cards with two scales each, such as Cozy to Creepy place to spend the night, plus a page for guesses.'),
  ('A turn with two teams', 'One player looks at a secret number from 0 to 10 and names one thing that sits right there on the scale. Their team talks it over and agrees on a number.'),
  ('Scoring', 'An exact guess scores 4, off by 1 scores 3 and off by 2 scores 2. If the guess missed, the other team calls Higher or Lower and scores 1 if they are right. The highest total after 8 clues wins.'),
  ('With three players', 'Everyone plays for themselves. Guessers write their numbers in secret and score 3 for exact or 1 for off by 1. The clue giver scores 1 for each guess within 1.')],
 'The Sealed File': [
  ('What is in the box', '18 cards: 6 suspects, 6 places and 6 motives. There are also Yes and No answer cards and a notebook page for each detective.'),
  ('Setting up', 'Seal one suspect, one place and one motive in the case file without looking. Deal out the rest evenly, and put any extras face up.'),
  ('Asking', 'On your turn, name a suspect, a place and a motive. Every other player slides you a Yes or No card face down, Yes if they hold any of the three. Then pick one Yes player, who secretly shows you one matching card.'),
  ('Solving it', 'At the end of each round anyone may write down an accusation. All are revealed together. A wrong accuser is out but still answers questions. If several are right, whoever can correctly place the most other cards wins.'),
  ('Your first game', 'Rookie Detective: in your first game only, peek at one card in the case file before you start.')],
 'Ember Watch': [
  ('What is in the box', '48 power cards in four suits (Fire, Ward, Light and Hearth), 12 threat cards, a night track and ember tokens.'),
  ('A night', 'Flip a threat card to see its suit, and read its strength from the night track. About that suit, each player may say only strong, some or none. Then each player adds 0, 1 or 2 cards face down.'),
  ('Did it hold?', 'Reveal the cards. Those in the threat suit count their value and any other card counts 1. If the total is too low, the team loses an ember. Each player draws just 1 card a night, so spending too much now hurts later.'),
  ('Winning together', 'Get through night 10 with at least one ember left. Start with 4 embers on Easy, 3 on Normal or 2 on Hard. A table with a first-time player uses Easy.')],
 'Bone Rumble': [
  ('What is in the box', 'Bone cards for four dinosaurs (T. rex, Triceratops, Stegosaurus and Brachiosaurus), each with a skull, ribs, legs and tail, plus rockslide cards and a round tracker.'),
  ('A turn', 'Flip cards one at a time. Keep a bone you need in your dig. Give away one you already have to a player who needs it. Stop whenever you like, and your bones are safe in your museum.'),
  ('Rockslides', 'The first rockslide is a rumble. The second one caves in your dig, and you lose the bones from this turn. Players under 6 can survive two rumbles.'),
  ('Winning', 'After 6 rounds, a full skeleton scores 5 points and every other bone scores 1. Bones found in the last round or two score 1 extra. The most points wins.')],
 'Siren Squad': [
  ('What is in the box', 'A town board with 8 places on a ring road, 4 vehicles, 32 trouble cards, 4 siren cards and tokens.'),
  ('A turn', 'Flip a trouble card and put its token on that place. Then move any one vehicle up to 3 places. It fixes every trouble of its own kind where it stops.'),
  ('Sirens and levels', 'A siren card means flip 2 more trouble cards. Easy uses no siren cards, Normal uses 2 and Hard uses all 4.'),
  ('Winning together', 'The team wins if the town is still safe when the last trouble card is flipped. You lose if any place gets 3 troubles, or if 10 are out at once.')],
 'Rocket Pups': [
  ('What is in the box', 'A 25-space board from Earth to the Moon, 4 rocket tokens and 34 cards: boosts of 1, 2 and 3, meteors and shields.'),
  ('A turn', 'Play one card, then draw back up to 3. A boost flies you that many spaces. A meteor knocks a rocket ahead of you back 3 spaces. Keep a shield in your hand to block a meteor.'),
  ('On the board', 'A star flies you 1 more space, a wormhole jumps you ahead, and an asteroid makes you miss your next turn.'),
  ('Winning', 'The first pup to reach the Moon wins.')],
 'Alien Pet Roundup': [
  ('What is in the box', '32 alien cards, 4 each of 8 goofy pets, and 4 Tractor Beam cards.'),
  ('A turn', 'Ask any player for a kind of alien you already hold. If they have some, they give you all of them and you ask again. If not, they say Blast off! and you draw a card.'),
  ('Tractor Beam', 'Play it at the start of your turn to take one card from any player without looking.'),
  ('Winning', 'Lay down all 4 of a kind to send that family home. When all 8 families are home, the most families wins, and a tie is a shared win. Players under 6 get 3 Ask Again tokens.')],
 'Unicorn Cupcake Shop': [
  ('A turn', 'Take one cupcake from the 4 on the counter or from the top of the deck. Put it on the tray spot that matches its number of sprinkles. If that spot is full, you may swap them or discard the new one.'),
  ('Rainbow Unicorns', 'A Rainbow Unicorn cupcake fits any empty spot.'),
  ('Scoring', 'When anyone fills all 6 spots, finish the round. Score 1 point for each cupcake, 1 for each touching pair with the same frosting, and 3 for a full tray.'),
  ('Little Baker', 'Players under 6 take 1 cupcake from the counter before the game starts.')],
 'Mud Pit Rally': [
  ('What is in the box', '12 track cards that make a winding road, 36 speed cards numbered 1 to 4, and 4 monster trucks to cut out.'),
  ('A turn', 'Play one of your 4 speed cards and drive that many spaces. Then draw a new card.'),
  ('Ramps, mud and bumps', 'A ramp jumps you 2 more spaces. A mud pit makes you miss your next turn. Land on another truck and you push it back 1 space.'),
  ('Winning', 'The first truck past the finish wins. Younger drivers start a few spaces ahead.')],
 'Bug Block Party': [
  ('What is in the box', '45 bug cards: ladybugs, bees, beetles, butterflies and snails, 9 of each.'),
  ('A turn', 'Take one bug from the 4 in the market and place it in your own 3 by 3 apartment block. Once a bug is placed it stays put.'),
  ('Winning', 'After everyone has placed 9 bugs, score 1 point for every pair of matching bugs that touch side by side. The most points wins, and a tie is a shared win.'),
  ('Little Bug bonus', 'Young players add a small bonus at the end: 1 point with two players, 2 with three and 3 with four.')],
 'Puppy Playground': [
  ('What is in the box', '30 puppy cards from size 1 to size 5, and 6 play spot cards showing 2 to 5 treats.'),
  ('A round', 'Lay out 3 play spots and deal 3 puppies to each player. Everyone secretly picks a puppy and puts it by the spot they want. Flip them all together, then draw back up to 3.'),
  ('Winning', 'After 6 rounds, the biggest total of puppies at each spot wins its treats. With 3 or 4 players, second place there gets 1 treat. The most treats wins.'),
  ('Little Pup', 'Players under 5 get 1 extra treat at the end.')],
 'Rainbow Railway': [
  ('A turn', 'Take one car from the 4 in the station or from the top of the deck. Put it in the spot behind your engine that matches its number. If that spot is full, you may swap them or discard the new one.'),
  ('Rainbow cars', 'A Rainbow car fits any empty spot and matches every color.'),
  ('Scoring', 'When anyone fills all 6 spots, finish the round. Score 1 point for each car, 1 for each touching pair of the same color, and 3 for a full train.'),
  ('Little Conductor', 'Players under 6 take 1 car from the station before the game starts.')],
 'Kitty Crayon Party': [
  ('What you need', 'A kitten coloring page for each player, the crayon cards, and some crayons or markers.'),
  ('A flip', 'Turn up 2 crayon cards. Everyone colors one spot on their own kitten that matches either color, all at the same time, so nobody waits for a turn. A Rainbow crayon matches any spot.'),
  ('Stars', 'Finish a part of your kitten, such as the ears or the bow, to color 2 stars. The first to finish the whole kitten colors 3 more. The most stars wins.'),
  ('Little Artist', 'Players under 6 keep a rainbow crayon card of their own to use once, when neither color fits.')],
 'Hard Hat Crew': [
  ('The idea', 'An easy first rummy game. Collect four matching machines, such as four diggers. A Hard Hat card counts as any machine.'),
  ('A turn', 'Start with 4 cards. Take the top card of the deck or the discard pile, then discard one.'),
  ('Scoring', 'Shout Job done! when you have four of a kind, and score 2 points. Everyone else scores 1 for each pair of matching machines in their hand.'),
  ('Winning', 'Play 4 jobs, with a new player starting each one. The most points wins. Players under 6 get 5 cards instead of 4.')],
 'Ice Cream Orders': [
  ('What is in the box', '40 scoop cards in 5 flavors, 4 sprinkles cards that count as any flavor, and 15 order tickets.'),
  ('A turn', 'Do one of two things. Serve an order if your scoops match a showing ticket, and keep the ticket. Or take 2 scoops from the counter or the deck. You can hold up to 5.'),
  ('Winning', 'When the last ticket is turned up, finish the round. Every scoop on your tickets is 1 point, and the most points wins.'),
  ('Little Scooper', 'Players under 6 take 3 scoops on their turn instead of 2.')],
 'Seashell Sort': [
  ('What you need', 'The shell and starfish cards, a shell page for each player, and a pencil or crayon each.'),
  ('A flip', 'Turn up a card. Everyone writes that number in any empty shell on their own page. Each row must go from small to big, and equal numbers can sit side by side. If it fits nowhere, skip it.'),
  ('Starfish', 'A starfish fits in any empty shell. Players under 6 also keep one of their own to use once, when a number fits nowhere.'),
  ('Winning', 'After 14 flips, score 1 point for each filled shell and 2 more for each full row. Tip: small numbers go near the left and big ones near the right.')],
 'Fishing Hole Penguins': [
  ('A round', 'Turn up 3 ice holes, each showing some fish. Everyone secretly picks left, middle or right, then all flip their cards together.'),
  ('Catching fish', 'If you are alone at a hole, you catch all its fish. If penguins share a hole, the one furthest behind catches them. If those penguins are tied, the youngest player does.'),
  ('Winning', 'After 8 rounds, the penguin furthest along the fish-count page wins. A tie is a shared win.'),
  ('An example', 'The holes show 2, 6 and 3. Noah and Grandpa both pick the 6. Noah is behind, so he catches the 6 fish. Mia is alone at the 3 and catches 3.')],
})

# Approved by Chris Dec 23 2026 (rules doc "adult games, batch 3").
EXTRA.update({
 'Trail Log': [
  ('What is in the box', 'A one-page ranger journal. Print one for each player. You also need 5 ordinary dice. There are no cards to cut.'),
  ('A turn', 'The Ranger rolls 5 dice for the whole table and may reroll any of them once, out in the open. Everyone then writes that same roll into one empty badge in their own journal. The Ranger role passes to the left each turn. After 12 turns every badge is full.'),
  ('Wildflower badges', 'There are six, one for each number from 1 to 6. Each scores the total of the dice showing its number.'),
  ('The other six badges', 'Twin Lakes is two pairs for 12. Campsite is a full house for 20. River Run is 4 in a row for 25. Old Faithful is five of a kind for 40. Summit scores the total of all five dice if they add up to 20 or more. Animal Tracks needs three of a kind and scores the total of all five dice.'),
  ('When a roll fits nothing', 'You still have to fill a badge. Pick one and score 0 in it.'),
  ('Park bonuses', 'Each row of 3 badges is a park. Score in all three for 8 more points. If your Wildflowers total 50 or more, add 25.'),
  ('Your first game', 'Rookie Ranger: in your first game only, start with 28 points with 2 players, 22 with 3, 16 with 4, 14 with 5 or 12 with 6.'),
  ('An example', 'The dice show 3, 4, 5, 6 and 6. Ana writes them in River Run for 25. Ben already filled River Run, so he uses Summit. The dice total 24, and he scores 24.')],
})
