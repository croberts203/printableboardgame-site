import os,hashlib
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM='https://printableboardgame.com/'
V=lambda f:f+'?v='+hashlib.md5(open(OUT+'/'+f,'rb').read()).hexdigest()[:8]
# Category tabs on the games list. A game's kind must be one of these. Keep app/app.js CATS the same.
CATS=['Kids games','Push your luck','Resource management','Party games','Puzzle games','Card games','Deduction','Co-op']
GAMES=[dict(id='lastCast',page='last-cast.html',name='Last Cast',kind='Push your luck',players='2 to 4 players',ages='Ages 10 and up',time='About 60 minutes',img='cover',alt='Last Cast box art: an angler at sunrise with a big redfish chasing a shrimp below',blurb='A one-day fishing tournament. Pick your bait in secret, run your boat and keep casting until you dare to stop.'),
       dict(id='deadhead',page='deadhead.html',name='Deadhead',kind='Resource management',players='2 to 4 players',ages='Ages 10 and up',time='About 60 minutes',img='dh/cover',alt='Deadhead box art: a red semi truck on a wet highway at sunset',blurb='Haul freight across the country for 12 days. Line up your next load before you drop this one, because every empty mile costs you.')]
# Adult games designed and through the stringent tests, waiting for rules approval, art and files.
# (name, kind, blurb, players, ages, time, art key, color). Same rules as SOON below.
SOON_ADULT=[
 ('Dragonsworn','Card games','A trick-taking card game. Swear in secret how many tricks your rider will win, then win exactly that many. Dragonfire beats everything.','3 to 5 players','Ages 10 and up','30 minutes','dragon','#f4c7b8'),
 ('Hawker Row','Card games','Pass hands of street-food cards and build the best 3 by 3 food stall. Matching rows, lanterns and regulars all score.','2 to 5 players','Ages 10 and up','25 minutes','bowl','#ffe2a0'),
 ('Blurry Photo','Push your luck','Flip evidence into your cryptid case file. Stop before a second hoax gets your whole night debunked.','2 to 6 players','Ages 10 and up','20 minutes','camera','#cfe6d4'),
 ('Liftoff Ledger','Puzzle games','Mission Control calls out payload weights and everyone writes them on their rocket. Keep the numbers climbing for big scores.','1 to 6 players','Ages 8 and up','15 minutes','rocket','#cfe0f5'),
 ('Off the Scale','Party games','A secret number sits on a scale like Overrated to Underrated. Give one clue and see if your team can read your mind.','3 to 10 players','Ages 12 and up','20 to 30 minutes','dial','#f7d6e6'),
 ('The Sealed File','Deduction','One suspect, one place and one motive are sealed in the file. Ask sharp questions, read the private answers, and name the truth first.','3 to 6 players','Ages 12 and up','25 minutes','folder','#e3dccb'),
 ('Party Crate','Party games','Eight quick party games in one printable pack: drawing relays, bluffing, fake facts, speed pitches and more. One print, a whole night of fun.','4 to 12 players','Ages 14 and up','10 to 60 minutes','star','#f9dca4'),
 ('Wild Web','Card games','Build a meadow, pond and forest food web. Every animal needs food below it, and full chains score big.','2 to 4 players','Ages 8 and up','25 minutes','bug','#caecc8'),
 ('Seed Secrets','Deduction','Everyone hides a 4-flower code. Bees and butterflies tell you how close your guess is. Crack 3 codes in the fewest guesses to win.','2 to 5 players','Ages 7 and up','20 minutes','heart','#e4deff'),
 ('Shower Party Pack','Party games','Printable baby and bridal shower games: bingo, guess the photo, word scramble, he said she said, the price is right and more.','4 to 30 players','All ages','Plays all party','heart','#fbd6e5'),
 ('Close Call','Party games','A date-night game for two. One of you secretly answers a question with a card from 1 to 10, each card used once, and the other guesses. Get close together to reach Soulmates.','2 players','Ages 16 and up','20 minutes','heart','#fbd6e5'),
 ('Home on Wheels','Resource management','Fit out a solar camper van, chase the weather and race to landmarks. A secret Postcard gives each player a different plan.','2 to 4 players','Ages 12 and up','45 minutes','cone','#f9dca4'),
 ('Basket Bust','Push your luck','Roll the fruit dice, keep one kind and roll again, but a third worm spoils the basket. Stop in time to fill orders.','2 to 5 players','Ages 8 and up','20 minutes','bug','#fbd6e5'),
 ('Trail Log','Puzzle games','Everyone uses the same roll of five dice. Write it in one park badge on your trail map and fill whole parks for bonus points.','2 to 6 players','Ages 8 and up','20 minutes','star','#caecc8'),
 ('Sled Dog Derby','Push your luck','Play cards to move five sled-dog teams and bet in secret on who wins. Every bet is revealed together at the end of the round.','2 to 5 players','Ages 10 and up','25 minutes','bone','#cce3fd'),
 ('Ember Watch','Co-op','Work together to keep the last ember alive for 10 nights. You may say only one word about your cards, so play just enough.','1 to 5 players','Ages 10 and up','25 minutes','flame','#ffd9b0'),
 ('Bushel Split','Card games','A game for two. One of you splits the fruit into two baskets, the other picks first. Win the most of each fruit, and watch the basket with the hidden card.','2 players','Ages 8 and up','15 minutes','bowl','#fbd6c8'),
 ('Mudpaw Dam','Co-op','A team dice game. Roll and reroll to match the log cards and build the beavers\' dam before the spring flood rises. Five levels, from kids alone to grown-ups only.','1 to 4 players','Ages 6 and up','20 minutes','saw','#cfe6d4'),
 ('Lily Pad Lineup','Card games','Build a pond of nine cards. Swap in big numbers and line up three of the same pond critter for bonus points, but you only get eight turns.','2 to 4 players','Ages 8 and up','15 minutes','fish','#caecc8'),
 ('Teacup Street','Puzzle games','Everyone rolls a die at once and draws a cottage, bakery, shop, park or lantern on one of their three little streets. Good neighbors score big.','2 to 5 players','Ages 8 and up','20 minutes','castle','#f9dca4'),
 ('Bow and Stern','Co-op','A canoe trip for two. Roll your dice in secret and place them one at a time to clear the rocks, round the bends and paddle hard enough. No saying your numbers, so read your partner\'s moves.','2 players','Ages 10 and up','20 minutes','ship','#cfe0f5')]
# Kids games designed and tested, waiting for art and files. They show on the shelf as "Coming soon"
# with a drawn tile, no page and no buy button. Move a game into GAMES once its files and store page are approved.
SOON=[
 ('My Name Adventure','A personalized game: the path spells your child\'s name. Move the fox and the bunny to collect every letter before the moon rises.','1 to 4 players','Ages 3 and up','15 minutes','star','#cce3fd'),
 ('Paws Home','A team game: three lost pets roll their dice to cross rivers, cliffs and bears and get home before the days run out.','1 to 3 players','Ages 6 and up','20 minutes','bone','#ffe2a0'),
 ('Bone Rumble','Dig up dinosaur bones, but stop before the rockslide.','2 to 3 players','Ages 5 and up','15 minutes','bone','#e9cfae'),
 ('Meteor Match','Match the color or the dinosaur and be first to empty your hand.','2 to 4 players','Ages 4 and up','10 to 15 minutes','star','#c9d3f2'),
 ('Siren Squad','A team game: drive the fire truck, ambulance, police car and tow truck to fix trouble around town.','1 to 4 players','Ages 5 and up','15 to 20 minutes','siren','#ffd2cc'),
 ('Rocket Pups','Race your puppy’s rocket to the Moon, dodging meteors along the way.','2 to 4 players','Ages 5 and up','15 minutes','rocket','#bfe3ee'),
 ('Alien Pet Roundup','Ask your friends for alien pets and fly whole families home.','3 to 4 players','Ages 5 and up','10 to 15 minutes','star','#cdbdf0'),
 ('Unicorn Cupcake Shop','Fill your unicorn bakery tray with cupcakes and match the frostings.','2 to 4 players','Ages 4 and up','10 minutes','castle','#f7c6dd'),
 ('Capybara Bath Time','A memory game: find the matching critters soaking in the hot springs.','2 to 4 players','Ages 4 and up','10 to 15 minutes','heart','#ffe2a0'),
 ('Mud Pit Rally','Monster trucks race over ramps and around mud pits.','2 to 4 players','Ages 4 and up','10 minutes','crane','#e9cfae'),
 ('Shark Snack','Match colors or fish and feed your whole hand to the reef.','2 to 4 players','Ages 4 and up','10 to 15 minutes','fish','#bfe3ee'),
 ('Bug Block Party','Build a bug apartment where every bug lives next door to a friend.','2 to 4 players','Ages 4 and up','10 minutes','bug','#caecc8'),
 ('Doubloon Showdown','Pirates bid in secret for treasure. Tied bids go to whoever holds the Captain\'s Coin, and watch out for the Kraken!','2 to 4 players','Ages 5 and up','10 minutes','ship','#bfe3ee'),
 ('Fox at the Gate','A team memory game: walk the farm animals home before the fox sneaks in.','1 to 4 players','Ages 3 and up','10 minutes','heart','#caecc8'),
 ('Puppy Playground','Send your puppies to the best play spots and win the treats.','2 to 4 players','Ages 4 and up','10 minutes','bone','#ffe2a0'),
 ('Rainbow Railway','Fill your train with cars 1 to 6 and line up matching colors.','2 to 3 players','Ages 4 and up','10 minutes','train','#ffd2cc'),
 ('Kitty Crayon Party','Flip crayon cards and color your own kitten before the party.','2 to 4 players','Ages 4 and up','15 minutes','heart','#f7c6dd'),
 ('Hard Hat Crew','Collect four matching diggers, dump trucks or cranes to finish the job.','2 to 4 players','Ages 5 and up','15 minutes','crane','#ffc72c'),
 ('Ice Cream Orders','Scoop flavors from the counter and serve your customers’ orders.','2 to 4 players','Ages 4 and up','15 minutes','cone','#f7c6dd'),
 ('Seashell Sort','Help the mermaid line up her shells from small to big.','2 to 3 players','Ages 5 and up','10 minutes','shell','#bfe3ee'),
 ('Beep Boop Boogie','A team game: remember the robot dance as it grows one move at a time.','1 to 4 players','Ages 4 and up','10 minutes','saw','#d3dde1'),
 ('Fishing Hole Penguins','Pick an ice hole in secret. Share a hole, and the penguin furthest behind gets the fish.','2 to 4 players','Ages 4 and up','10 minutes','fish','#e6f2fa'),
 ('Warm Carrot, Cold Carrot','One bunny hides the carrot. Find it with warm and cold clues.','2 to 4 players','Ages 4 and up','15 minutes','carrot','#caecc8'),
 ('Spotty Garden','A dice bingo for little ones. Roll, count the dots, and cover a ladybug with that many spots. Four in a row wins.','2 to 6 players','Ages 4 and up','10 minutes','bug','#fbd6c8')]
mark='<svg width="36" height="36" viewBox="0 0 36 36" aria-hidden="true"><rect x="4" y="5" width="18" height="25" rx="3" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="3.600 2.400" transform="rotate(-9 13 17.500)"/><rect x="13" y="6" width="18" height="25" rx="3" fill="#ffc72c" stroke="#0f463c" stroke-width="1.500" transform="rotate(9 22 18.500)"/><path d="M22 12.500l4.200 6-4.200 6-4.200-6z" fill="#0f463c" transform="rotate(9 22 18.500)"/></svg>'
def page(f,title,desc,body,cur,search,style='',script='',img='og.jpg'):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in (('index.html','Games'),('rules.html','Rules help'),('paper.html','Paper'),('print-guide.html','How to print'),('terms.html','Terms')))
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOM}{'' if f=='index.html' else f}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Cut &amp; Deal"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{DOM}img/{img}"><meta property="og:url" content="{DOM}{'' if f=='index.html' else f}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0f463c">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&amp;family=Lilita+One&amp;display=swap">
<link rel="stylesheet" href="{V('site.css')}">
<style>{style}</style>
</head>
<body>
<header><div class="w"><a class="logo" href="index.html">{mark}<span>Cut &amp; Deal <small>Board games you print at home</small></span></a><nav aria-label="Main">{nav}</nav></div></header>
<main>
{body}
</main>
<footer><div class="w"><div><p class="logo">Cut &amp; Deal</p><p style="margin-top:10px">Board games you print at home</p></div><p class="row"><a href="index.html#games">All games</a><a href="print-guide.html">How to print</a><a href="terms.html">Terms and refunds</a></p></div><p data-amazon-disclosure style="margin:14px auto 0;padding:0 16px;text-align:center;font-size:14px">As an Amazon Associate I earn from qualifying purchases.</p></footer>
<script src="{V('site.js')}"></script>
{script}
</body>
</html>'''
    open(OUT+'/'+f,'w').write(html)
I=lambda n,alt,w=460,h=660,x='':f'<img src="img/{n}.webp" alt="{alt}" width="{w}" height="{h}" {x}>'
fan=lambda l:''.join(I(n,a) for n,a in l)
HERO='''.hero{overflow:hidden}.hero .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(24px,4vw,60px);align-items:center;padding-block:clamp(40px,6vw,80px)}
.hero p{font-size:20px;max-width:44ch;margin:18px 0 26px}
.table{position:relative;aspect-ratio:1/.86}.table img{position:absolute;box-shadow:0 10px 22px rgba(0,0,0,.35);border-radius:3%}
.table .bx{width:56%;left:20%;top:4%;border-radius:4px;transform:rotate(-4deg)}
.table .a{width:27%;left:0;top:44%;transform:rotate(-13deg)}.table .b{width:27%;left:24%;top:53%;transform:rotate(-3deg)}.table .c{width:27%;left:49%;top:52%;transform:rotate(5deg)}.table .d{width:27%;left:72%;top:40%;transform:rotate(14deg)}
@media(max-width:820px){.hero .w{grid-template-columns:1fr}}'''

def card(x,y,c,art,rot=0): return f'<g transform="translate({x} {y}) rotate({rot})"><rect width="118" height="164" rx="9" fill="#fff" stroke="#16251f" stroke-width="3"/><path d="M1.500 10a8.500 8.500 0 0 1 8.500-8.500h98a8.500 8.500 0 0 1 8.500 8.500v86h-115z" fill="{c}"/>{art}<path d="M16 116h58M16 132h84M16 146h66" stroke="#b8c7c0" stroke-width="6" stroke-linecap="round"/></g>'
K='stroke="#16251f" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
A=dict(
 fish=f'<path d="M78 50l22-17c-5 12-5 22 0 34z" fill="#e0813f" {K}/><path d="M16 52c16-28 46-28 66-2-20 26-50 28-66 2z" fill="#f2a35e" {K}/><circle cx="32" cy="47" r="3.500" fill="#16251f"/>',
 castle=f'<path d="M28 86V36h12v9h10v-9h16v9h10v-9h12v50z" fill="#d9d3e8" {K}/><path d="M50 86V70a8 8 0 0 1 16 0v16z" fill="#4b3b78" {K}/><path d="M58 36V16l18 7-18 7" fill="#e5484d" {K}/>',
 rocket=f'<path d="M45 72l-14 13V65l12-11zM73 72l14 13V65L75 54z" fill="#e5484d" {K}/><path d="M43 74V42c0-14 8-24 16-29 8 5 16 15 16 29v32z" fill="#fff" {K}/><circle cx="59" cy="43" r="8" fill="#7cc7ef" {K}/><path d="M51 76l8 14 8-14z" fill="#ffc72c" {K}/>',
 crane=f'<path d="M40 88V22M54 88V22M40 88l14-16-14-16 14-16-14-18M30 88h34" fill="none" {K}/><path d="M18 22h82M54 22l-7-11-7 11M47 11l50 11" fill="none" {K}/><path d="M88 22v24" fill="none" {K}/><path d="M77 46h22v17H77z" fill="#ffc72c" {K}/>',
 saw=f'<circle cx="59" cy="51" r="33" fill="#d3dde1" {K} stroke-dasharray="11 5"/><circle cx="59" cy="51" r="25" fill="#eef3f4" {K}/><circle cx="59" cy="51" r="6" fill="#16251f"/>',
 bone=f'<path d="M30 34a9 9 0 1 1 12-6l34 0a9 9 0 1 1 12 6 9 9 0 1 1-12 6H42a9 9 0 1 1-12-6z" fill="#fff8e8" {K}/>',
 star=f'<path d="M59 16l10 22 24 3-18 16 5 24-21-12-21 12 5-24-18-16 24-3z" fill="#ffc72c" {K}/>',
 siren=f'<path d="M36 72V50a23 23 0 0 1 46 0v22z" fill="#e5484d" {K}/><path d="M28 72h62v12H28z" fill="#cfd8dc" {K}/><path d="M59 16v-8M32 26l-6-6M86 26l6-6" {K} fill="none"/>',
 heart=f'<path d="M59 84C30 64 20 50 22 36c2-13 18-20 30-10l7 6 7-6c12-10 28-3 30 10 2 14-8 28-37 48z" fill="#e5484d" {K}/>',
 bug=f'<ellipse cx="59" cy="54" rx="28" ry="30" fill="#e5484d" {K}/><path d="M59 24v60" {K}/><circle cx="47" cy="46" r="5" fill="#16251f"/><circle cx="71" cy="46" r="5" fill="#16251f"/><circle cx="48" cy="66" r="5" fill="#16251f"/><circle cx="70" cy="66" r="5" fill="#16251f"/><circle cx="59" cy="20" r="9" fill="#16251f"/>',
 train=f'<path d="M20 74V40h34v-14h18v14h26v34z" fill="#e5484d" {K}/><path d="M64 50h26v12H64z" fill="#7cc7ef" {K}/><circle cx="36" cy="78" r="9" fill="#16251f"/><circle cx="82" cy="78" r="9" fill="#16251f"/>',
 cone=f'<path d="M42 48l17 40 17-40z" fill="#e9b56b" {K}/><circle cx="59" cy="38" r="20" fill="#f7a8c8" {K}/><circle cx="59" cy="16" r="6" fill="#e5484d" {K}/>',
 shell=f'<path d="M59 84L24 44c10-22 60-22 70 0z" fill="#ffd2b0" {K}/><path d="M59 84L40 30M59 84V24M59 84l19-54M59 84L28 40M59 84l31-44" {K} fill="none"/>',
 carrot=f'<path d="M36 40l50 0-25 46z" fill="#f28a2e" {K} transform="rotate(-20 61 60)"/><path d="M60 30c-6-10-4-18 2-22M66 30c2-12 10-18 18-18M56 32c-10-4-18-2-22 4" stroke="#2e9e5b" stroke-width="5" fill="none" stroke-linecap="round"/>',
 dragon=f'<path d="M20 74L38 26l62-8-10 32c-8-6-15-3-17 6-8-8-17-4-19 7-9-8-20-4-34 11z" fill="#e5484d" {K}/><path d="M38 26l12 41M38 26l35 30M38 26l52 24" fill="none" {K}/><circle cx="38" cy="26" r="5" fill="#16251f"/>',
 bowl=f'<path d="M22 50h76c-2 22-18 36-38 36S24 72 22 50z" fill="#fff" {K}/><path d="M40 50c2-14 8-20 12-20M56 50c0-16 6-24 12-26M72 50c2-10 6-14 10-14" fill="none" {K}/><path d="M84 14L60 46M94 20L64 48" {K}/><path d="M26 58h68" stroke="#e5484d" stroke-width="5"/>',
 camera=f'<rect x="20" y="32" width="78" height="50" rx="8" fill="#5b6b73" {K}/><path d="M42 32l6-10h22l6 10" fill="#5b6b73" {K}/><circle cx="59" cy="57" r="16" fill="#cfe6d4" {K}/><circle cx="59" cy="57" r="7" fill="#16251f"/><path d="M82 40h8" {K}/>',
 dial=f'<path d="M18 74a41 41 0 0 1 82 0z" fill="#fff" {K}/><path d="M18 74a41 41 0 0 1 20-35l21 35z" fill="#f7a8c8" {K}/><path d="M59 74L84 42" stroke="#e5484d" stroke-width="5" stroke-linecap="round"/><circle cx="59" cy="74" r="6" fill="#16251f"/>',
 folder=f'<path d="M18 30h30l8 8h44v46H18z" fill="#e9b56b" {K}/><path d="M18 46h82v38H18z" fill="#f5d39a" {K}/><circle cx="59" cy="65" r="12" fill="#c8323a" {K}/><circle cx="59" cy="65" r="6" fill="none" stroke="#ffd2b0" stroke-width="3"/>',
 flame=f'<path d="M59 14c4 18 26 26 24 48-2 16-12 24-24 24s-24-8-24-24c0-12 8-18 12-26 2 8 6 10 10 10-6-12 0-24 2-32z" fill="#f28a2e" {K}/><path d="M59 54c4 8 12 12 10 20-1 6-5 10-10 10s-10-4-10-10c0-6 6-10 10-20z" fill="#ffc72c" {K}/>',
 ship=f'<path d="M22 64h74c-4 15-13 22-22 22H42c-10 0-17-8-20-22z" fill="#9a5b34" {K}/><path d="M58 64V14" {K}/><path d="M62 18c22 6 29 20 27 38H62z" fill="#fff" {K}/><path d="M54 26c-16 6-22 16-22 30h22z" fill="#e5484d" {K}/>')
meeple=lambda x,y,c,k=1,ro=0: f'<g transform="translate({x} {y}) rotate({ro}) scale({k})"><path d="M4 8h60l6 8H10z" transform="translate(-4 66)" fill="#000" opacity=".22"/><path d="M33 0a13 13 0 0 1 12 18c10 3 22 8 22 14 0 5-9 6-17 6 3 10 9 19 13 28 2 4-1 7-5 7H42c-3 0-4-2-5-5l-4-9-4 9c-1 3-2 5-5 5H8c-4 0-7-3-5-7 4-9 10-18 13-28-8 0-17-1-17-6 0-6 12-11 22-14A13 13 0 0 1 33 0z" fill="{c}" {K}/></g>'
die=lambda x,y,ro,c,p: f'<g transform="translate({x} {y}) rotate({ro})"><rect x="5" y="7" width="62" height="62" rx="12" fill="#000" opacity=".22"/><rect width="62" height="62" rx="12" fill="{c}" {K}/>'+''.join(f'<circle cx="{a}" cy="{b}" r="5.500" fill="#16251f"/>' for a,b in p)+'</g>'
grid=''.join(card(28+c*138,26+rw*184,col,A[a]) for rw,c,col,a in [(0,0,'#bfe3ee','fish'),(0,1,'#cdbdf0','castle'),(0,2,'#27345f','rocket'),(1,0,'#ffe2a0','crane'),(1,1,'#e9cfae','saw')])
ART=f'<svg viewBox="0 -24 640 584" role="img" aria-label="A printed sheet of game cards being cut out, with meeples and dice beside it"><g transform="translate(52 26) rotate(-5)"><path d="M8 12h446v199H301v203H8z" fill="#000" opacity=".25"/><path d="M0 0h446v199H293v203H0z" fill="#fff"/><path d="M0 18h446M0 199h293M0 384h293M18 0v402M155 0v402M293 0v199M428 0v199" stroke="#9db3aa" stroke-width="2" stroke-dasharray="8 6"/>{grid}</g><g transform="translate(410 262) rotate(11)"><rect x="5" y="8" width="120" height="166" rx="9" fill="#000" opacity=".25"/>{card(0,0,"#a8dccb",A["ship"])}</g><g transform="translate(356 452) rotate(-38)"><path d="M0 0l120-17c8-1 10 8 3 10L34 13zM0 6l118 33c8 2 13-6 6-10L34-4z" fill="#dfe6e8" {K}/><circle cx="34" cy="5" r="5" fill="#16251f"/><circle cx="-20" cy="-16" r="19" fill="none" stroke="#ffc72c" stroke-width="10"/><circle cx="-18" cy="27" r="19" fill="none" stroke="#ffc72c" stroke-width="10"/><path d="M-4-8l12 8M-4 19L8 5" stroke="#ffc72c" stroke-width="10" stroke-linecap="round"/></g>{meeple(58,452,"#e5484d",1.1,-6)}{meeple(142,470,"#ffc72c",.95,8)}{meeple(560,196,"#3f9ad6",.95,10)}{die(522,470,14,"#fff",[(16,16),(46,16),(31,31),(16,46),(46,46)])}{die(230,486,-12,"#fff",[(16,16),(46,46)])}</svg>'
tiles=''.join(f"""<article data-kind="{g['kind']}"><a href="{g['page']}" tabindex="-1" aria-hidden="true"><img src="img/{g['img']}.webp" alt="" width="1000" height="1000"></a><div><p class="kind">{g['kind']}</p><h3><a href="{g['page']}">{g['name']}</a></h3><p>{g['blurb']}</p><ul class="facts"><li>{g['players']}</li><li>{g['ages']}</li><li>{g['time']}</li><li data-price="{g['id']}">$12</li></ul><a class="btn" href="{g['page']}">See the game</a></div></article>""" for g in GAMES)
assert all(g['kind'] in CATS for g in GAMES)
PRICE={  # recommended launch prices (Dec 27 market check)
 'Home on Wheels':10, 'Close Call':6, 'Party Crate':20, 'Wild Web':8, 'Seed Secrets':6, 'Shower Party Pack':12, 'My Name Adventure':9,
 'Dragonsworn':8,'Hawker Row':8,'The Sealed File':8,'Sled Dog Derby':8,'Ember Watch':8,
 'Blurry Photo':6,'Liftoff Ledger':6,'Off the Scale':6,'Basket Bust':6,'Trail Log':6,
 'Bushel Split':5,'Mudpaw Dam':5,'Lily Pad Lineup':5,'Teacup Street':5,'Bow and Stern':6,'Spotty Garden':4,
 'Paws Home':5,'Siren Squad':5,'Bone Rumble':5,'Doubloon Showdown':5,'Hard Hat Crew':5,'Fox at the Gate':5,
 'Meteor Match':4,'Rocket Pups':4,'Alien Pet Roundup':4,'Unicorn Cupcake Shop':4,'Capybara Bath Time':4,'Mud Pit Rally':4,'Shark Snack':4,'Bug Block Party':4,'Puppy Playground':4,'Rainbow Railway':4,'Kitty Crayon Party':4,'Ice Cream Orders':4,'Seashell Sort':4,'Beep Boop Boogie':4,'Fishing Hole Penguins':4,'Warm Carrot, Cold Carrot':4,
}
def pr(n): return f"<li>${PRICE.get(n,4)}</li>"
import os,re
def slug(n): return re.sub(r'[^a-z0-9]+','-',n.lower().replace("'",'')).strip('-')
def cover(n,art,col):
    f=f'img/covers/{slug(n)}.jpg'
    if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),f)):
        return f'<img src="{f}" alt="{n} cover art" loading="lazy" width="800" height="450"><span class="ribbon">Coming soon</span>'
    return soon_art(art,col)
def soon_art(art,col):
    return (f'<svg viewBox="0 0 500 400" role="img" aria-label="Coming soon" preserveAspectRatio="xMidYMid slice"><rect width="500" height="400" fill="{col}"/>'
      +'<g transform="translate(250 230) scale(1.35) translate(-250 -230)">'+card(150,150,'#fff',A[art],-12)+card(258,125,col,A[art],9)+'</g>'
      +'<g transform="rotate(-6 250 56)"><rect x="128" y="26" width="244" height="56" rx="12" fill="#0f463c"/><text x="250" y="64" text-anchor="middle" textLength="200" lengthAdjust="spacingAndGlyphs" font-family="Lilita One,Figtree,sans-serif" font-size="28" fill="#ffc72c">COMING SOON</text></g></svg>')
assert all(k in CATS for n,k,*_ in SOON_ADULT)
# Chris, Dec 28 2026: no Coming soon games on the site. Games in the SOON lists stay hidden until their
# files are built and they move into GAMES. Set True to show them again.
SHOW_SOON=True  # Chris, Dec 29 2026: show every Coming soon game again.
# Chris, Dec 29 2026: show these Coming soon games (each has a cover and its own page). Others stay hidden.
SHOWN={'Bushel Split','Mudpaw Dam','Lily Pad Lineup','Teacup Street'}
def shown(n): return SHOW_SOON or n in SHOWN
if True:
 tiles+=''.join(f"""<article data-kind="{k}" class="later"><div class="sa">{cover(n,a,c)}</div><div><p class="kind">{k} · Coming soon</p><h3><a href="soon-{slug(n)}.html">{n}</a></h3><p>{b}</p><ul class="facts"><li>{p}</li><li>{ag}</li><li>{t}</li>{pr(n)}</ul></div></article>""" for n,k,b,p,ag,t,a,c in SOON_ADULT if shown(n))
 tiles+=''.join(f"""<article data-kind="Kids games" class="later"><div class="sa">{cover(n,a,c)}</div><div><p class="kind">Kids games · Coming soon</p><h3><a href="soon-{slug(n)}.html">{n}</a></h3><p>{b}</p><ul class="facts"><li>{p}</li><li>{ag}</li><li>{t}</li>{pr(n)}</ul></div></article>""" for n,b,p,ag,t,a,c in SOON if shown(n))
tabs=''.join(f'<button type="button" aria-pressed="{"true" if c=="All games" else "false"}">{c}</button>' for c in ['All games']+CATS)
TABJS='''<script>
{
  const tabs = [...document.querySelectorAll('.tabs button')], games = [...document.querySelectorAll('.shelf article')];
  const t = document.querySelector('#soon-t'), p = document.querySelector('#soon-p');
  for (const b of tabs) b.onclick = () => {
    const c = b.textContent, all = c === 'All games';
    tabs.forEach(x => x.setAttribute('aria-pressed', x === b));
    games.forEach(g => g.hidden = !all && g.dataset.kind !== c);
    const none = games.every(g => g.hidden);
    t.textContent = none ? 'Nothing here yet' : 'Next game in the works';
    p.textContent = none ? 'We haven\\u2019t released a game of this kind yet. See All games for what\\u2019s ready to print.' : 'This spot is saved for our next release.';
  };
}
</script>'''
page('index.html','Cut &amp; Deal: printable board games','Original board games you print at home. Buy the PDF files, print on your own printer, cut out the pieces and play.',f"""
<section class="hero mat"><div class="w"><div><h1>Print it, cut it, play it tonight</h1><p>Pick a game, buy the files and run them through your own printer. Cut out the pieces and you’re ready to play.</p><div class="row"><a class="btn" href="#games">Browse the games</a><a class="btn two" href="print-guide.html">How printing works</a></div></div><div class="art">{ART}</div></div></section>
<section class="sec" id="games"><div class="w"><h2>Our games</h2><p class="in">We design every game ourselves and make it for home printers. New titles join the shelf as we finish them.</p><div class="tabs" role="group" aria-label="Game categories">{tabs}</div><div class="shelf" aria-live="polite">{tiles}<div class="soon cut"><svg viewBox="0 0 70 76" width="84" height="92" aria-hidden="true">{meeple(2,1,"#fff",1)}</svg><h3 id="soon-t">Next game in the works</h3><p id="soon-p">This spot is saved for our next release.</p></div></div></div></section>
<section class="sec pale"><div class="w"><h2>How it works</h2><div class="steps"><div class="cut"><h3>Print</h3><p>Every page is US Letter, so a home printer can do it. Cardstock works best for cards.</p></div><div class="cut"><h3>Cut</h3><p>Follow the dashed lines with scissors or a paper trimmer. Cards fit standard sleeves.</p></div><div class="cut"><h3>Play</h3><p>Open the rulebook and deal everyone in. Lose a card? Just print it again.</p></div></div><p style="margin-top:26px"><a href="print-guide.html">Read the full printing guide</a></p></div></section>
<section class="sec mat"><div class="w why"><h2>What every game comes with</h2><ul><li><b>Clear rules</b> with a worked example turn</li><li><b>Everything on paper:</b> cards, board, mats and tokens</li><li><b>Two ways to print cards:</b> fronts only, or fronts and backs</li><li><b>A personal license</b> to reprint for your own table</li></ul></div></section>""",'index.html','Home page and catalog of a shop for original print-at-home board games. Visitors browse the games and learn how printing and cutting works. Green cutting-mat look with an illustrated sheet of game cards, meeples and dice.',"""
.hero .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(36px,5vw,64px)}.hero{overflow:hidden}.hero p{font-size:20px;max-width:42ch;margin:18px 0 26px}.art svg{display:block;width:100%;height:auto}
.in{margin:12px 0 28px;font-size:19px}.shelf{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:28px}.shelf article{display:flex;flex-direction:column;border-radius:10px;overflow:hidden;background:#fff;box-shadow:0 6px 24px rgba(15,70,60,.2)}.shelf article img{width:100%;aspect-ratio:1/.8;object-fit:cover;object-position:50% 0}.shelf article>div{padding:22px 24px 26px;display:flex;flex-direction:column;align-items:flex-start;gap:10px;flex:1}.shelf h3{font-size:32px}.shelf h3 a{color:var(--ink);text-decoration:none}.shelf h3 a:hover{text-decoration:underline}.shelf p{margin:0}.kind{font-weight:700;color:var(--mat)}.shelf .facts{font-size:16px;gap:4px 20px}.shelf .btn{margin-top:auto}
.tabs{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:24px}.tabs button{min-height:46px;padding:8px 18px;border-radius:10px;border:2px solid var(--mat);background:#fff;color:var(--mat);font:700 17px Figtree,sans-serif;cursor:pointer}.tabs button[aria-pressed=true]{background:var(--mat);color:#fff}.shelf article[hidden]{display:none}.shelf .later>.sa{padding:0;flex:none}.shelf .sa svg{display:block;width:100%;aspect-ratio:1/.8;height:auto}.shelf .later>.sa{position:relative;display:block}.shelf .sa img{display:block;width:100%;aspect-ratio:1/.8;height:auto;object-fit:cover}.shelf .sa .ribbon{position:absolute;inset:12px auto auto 12px;width:auto;height:auto;line-height:1.3;display:inline-block;background:#0f463c;color:#ffc72c;font:400 18px 'Lilita One',Figtree,sans-serif;padding:4px 12px;border-radius:8px;transform:rotate(-4deg)}.shelf .later h3{font-size:28px}
.soon{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:12px;padding:40px 28px;background:var(--pale);min-height:260px}.soon h3{font-size:26px}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:28px}.steps>div{background:#fff;padding:26px 24px 14px}.steps h3{font-size:28px;margin-bottom:8px;color:var(--mat)}
.why{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:24px clamp(24px,5vw,70px);align-items:start}.why ul{margin:0;padding:0;list-style:none}.why li{padding:14px 0;border-bottom:1px solid rgba(255,255,255,.3);font-size:19px}.why li:last-child{border:0}
@media(max-width:820px){.hero .w,.steps,.why{grid-template-columns:1fr}}""",TABJS)
FISH=[('redfish','Redfish'),('trout','Speckled trout'),('flounder','Flounder'),('snook','Snook'),('drum','Black drum'),('sheepshead','Sheepshead'),('mackerel','Spanish mackerel'),('bluefish','Bluefish'),('pompano','Pompano'),('jack','Jack crevalle'),('snapper','Red snapper'),('gag','Gag grouper'),('mahi','Mahi'),('kingfish','Kingfish'),('cobia','Cobia'),('wahoo','Wahoo')]
page('last-cast.html','Last Cast printable board game | Cut &amp; Deal','Last Cast is a print-at-home fishing tournament board game for 2 to 4 players, with 158 cards, 16 painted game fish and 10 fishing spots.',f'''
<section class="hero mat"><div class="w"><div><p class="crumb"><a href="index.html#games">All games</a></p><h1>Last Cast</h1><p>One more cast, or head for the weigh-in? Out-fish your friends from the marsh creeks to the weed line, and be back at the Marina by 2 PM.</p><ul class="facts"><li>2 to 4 players</li><li>Ages 10 and up</li><li>About 60 minutes</li></ul><div class="row" style="margin-top:26px"><a class="btn" data-buy="lastCast" href="#box">Buy the files</a><a class="btn two" href="files/Last_Cast_Rulebook.pdf">Read the rulebook (PDF)</a></div></div>
<div class="cv">{I('cover','Last Cast box art: an angler on a boat at sunrise with a big redfish chasing a shrimp below',1000,1000)}</div></div></section>
<section class="sec"><div class="w"><h2>Try a cast</h2><p style="margin-top:12px">It’s 6 AM at Old Bridge and the tide is rising. Pick a bait, then flip cards from the real inshore deck. The rising tide lets you ignore your first snag. After that, the second one breaks your line.</p>
<div class="play mat" id="play"><div class="pick" role="group" aria-label="Pick your bait"></div><div class="lay" aria-live="polite"></div><div class="bar"><p class="say" role="status"></p><div class="row"><button class="btn" id="flip" type="button">Cast</button><button class="btn two" id="stop" type="button">Stop and keep fish</button></div></div></div></div></section>
<section class="sec pale"><div class="w how"><div><h2>How a day on the water goes</h2><ol><li><b>Check the conditions.</b> Fog, a cold front or diving birds change each hour.</li><li><b>Pick bait in secret.</b> You only land fish that eat what you picked.</li><li><b>Run your boat.</b> Each spot only has room for one or two, and fuel is limited.</li><li><b>Cast.</b> Stop any time, or risk it all for one more fish.</li><li><b>Weigh in.</b> Your five heaviest fish count, but only one can come from offshore.</li></ol></div>{I('board','The Last Cast board with ten fishing spots, fuel routes, a tide track and an hour track',1600,1142)}</div></section>
<section class="sec"><div class="w"><h2>16 fish you’ll recognize</h2><p style="margin-top:12px">Each one is painted with the marks anglers look for, from the snook’s black line to the dip in a kingfish’s side.</p><div class="fish" tabindex="0" aria-label="All 16 fish cards, scroll sideways">{''.join(I(n,a+' card',460,660,'loading="lazy"') for n,a in FISH)}</div></div></section>
<section class="sec mat" id="box"><div class="w box"><div><h2>What you get</h2><ul class="list"><li><b>158 cards:</b> 110 catch cards plus bait, conditions and tackle</li><li><b>20 by 14 inch board,</b> on four Letter pages or as one poster for a print shop</li><li><b>4 captain’s mats</b> to track fuel</li><li><b>Boats, markers and weight tokens</b></li><li><b>7-page rulebook</b> with a worked example</li><li><b>Weigh-in sheets</b></li></ul><p>You get 7 PDF files in one download. It’s a digital product, so nothing is shipped.</p></div><div class="cta"><p class="pr" data-price="lastCast">$12</p><p>One payment. Print it as often as you like for your own table.</p><a class="btn" data-buy="lastCast" href="#box">Buy the files</a></div></div></section>
<section class="sec"><div class="w qa"><h2>Questions</h2><div><details><summary>What do I need to make it?</summary><p>A color printer, US Letter paper or cardstock, and scissors or a paper trimmer. Card sleeves and foam board for the board are optional.</p></details><details><summary>How many pages is it?</summary><p>About 35 if you print the card fronts only: 18 card sheets, 4 board pages, 4 mats, 2 pages of tokens and score sheets, and the 7-page rulebook.</p></details><details><summary>Do I need to know anything about fishing?</summary><p>No. Every card tells you what it does. Anglers will just enjoy the fish more.</p></details><details><summary>Can I make copies for friends?</summary><p>Print as many as you like for your own household. Please don’t share the files or sell copies. Send your friends here instead.</p></details><details><summary>How was the art made?</summary><p>The paintings were made with AI image tools. The game design, rules and layout were built around them.</p></details></div></div></section>''','last-cast.html','Product page for Last Cast, a print-at-home fishing tournament board game. It has a small playable demo of casting, all 16 fish cards, the game board, what is in the download and questions. Green cutting-mat look.',HERO+'''
.hero .crumb{font-size:16px;margin:0 0 12px}.cv img{border-radius:6px;box-shadow:0 14px 34px rgba(0,0,0,.4);transform:rotate(2deg);max-width:min(100%,520px);margin-inline:auto}.hero .facts{margin-top:0}
.play{border-radius:14px;padding:clamp(16px,3vw,30px);margin-top:24px}.pick{display:flex;flex-wrap:wrap;gap:10px}.pick button{min-height:48px;padding:8px 18px;border-radius:10px;border:2px solid #fff;background:transparent;color:#fff;font:700 17px Figtree,sans-serif;cursor:pointer}.pick button[aria-pressed=true]{background:#fff;color:var(--mat)}.pick button:disabled{cursor:default}.pick button:disabled[aria-pressed=false]{opacity:.5}
.lay{display:flex;gap:12px;overflow-x:auto;min-height:268px;align-items:center;padding-block:18px}.lay figure{margin:0;flex:0 0 150px;text-align:center;font-weight:700;font-size:15px}.lay img{border-radius:7px}.lay .no img{opacity:.45}.lay figcaption{margin-top:6px}.lay .back{width:150px;aspect-ratio:23/33;border:2px dashed rgba(255,255,255,.7);border-radius:8px;display:grid;place-items:center;text-align:center;padding:14px;font-weight:600}
.bar{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}.say{margin:0;font-size:19px;font-weight:700;flex:1 1 300px}.play .btn:disabled{opacity:.45;cursor:default}
.how{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,5vw,60px);align-items:center}.how ol{padding-left:22px;margin:20px 0 0}.how li{margin-bottom:12px}.how img{border-radius:6px;box-shadow:0 8px 26px rgba(15,70,60,.22)}
.fish{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x proximity;padding:20px 4px 22px}.fish img{flex:0 0 210px;width:210px;scroll-snap-align:start;border-radius:10px;box-shadow:0 5px 14px rgba(15,70,60,.22)}
.box{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(24px,5vw,70px);align-items:center}.list{padding-left:22px;margin:20px 0}.list li{margin-bottom:9px}.cta{background:#fff;color:var(--ink);border-radius:8px;padding:30px}.cta .btn{width:100%}.pr{font:400 64px/1 "Lilita One",sans-serif;margin-bottom:12px}
.qa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:24px clamp(24px,5vw,70px)}
@media(max-width:820px){.how,.box,.qa{grid-template-columns:1fr}}''','''<script>
{
  const F = { redfish: ['Redfish', 7, 'SM', 6], trout: ['Speckled trout', 5, 'SJ', 8], flounder: ['Flounder', 4, 'MJ', 7], snook: ['Snook', 9, 'SM', 4], drum: ['Black drum', 8, 'SC', 5], snag: ['Snag', 0, '', 8] };
  const B = { S: 'Shrimp', M: 'Mullet', J: 'Jig', C: 'Crab' };
  const $ = s => document.querySelector(s), lay = $('.lay'), say = $('.say'), flip = $('#flip'), stop = $('#stop');
  let deck, bait = 'S', fish, snags, free, over, started;
  const btns = Object.entries(B).map(([k, n]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.onclick = () => { bait = k; mark(); }; b.dataset.k = k; $('.pick').append(b); return b; });
  const mark = () => btns.forEach(b => { b.setAttribute('aria-pressed', b.dataset.k === bait); b.disabled = started && !over; });
  const lb = () => fish.reduce((a, b) => a + b, 0);
  function fresh() {
    deck = Object.entries(F).flatMap(([k, v]) => Array(v[3]).fill(k));
    for (let i = deck.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [deck[i], deck[j]] = [deck[j], deck[i]]; }
    fish = []; snags = 0; free = true; over = false; started = false;
    lay.innerHTML = '<div class="back">Your cards land here</div>'; say.textContent = 'Pick a bait and cast.'; flip.textContent = 'Cast'; flip.disabled = false; stop.disabled = true; mark();
  }
  function end(t) { over = true; say.textContent = t; flip.textContent = 'Fish again'; stop.disabled = true; mark(); }
  function snag() { if (free) { free = false; return 'The rising tide saves you. You ignore it.'; } snags++; return snags === 2 ? '' : 'One snag. The next one breaks your line.'; }
  flip.onclick = () => {
    if (over) return fresh();
    if (!started) { started = true; lay.innerHTML = ''; mark(); }
    const k = deck.pop(), [n, w0, eats] = F[k]; let cap, msg, no = false;
    if (k === 'snag') { msg = snag(); cap = 'Snag'; }
    else if (eats.includes(bait)) {
      const w = w0 + (k === 'trout' ? 1 : 0) + (k === 'drum' && bait === 'C' ? 2 : 0); fish.push(w); cap = `Landed, ${w} lb`; msg = `${n} on! You have ${lb()} lb.`;
      if (k === 'snook') { const s = snag(); msg += ' Its gill plates count as a snag. ' + s; }
    } else { no = true; cap = 'Not biting'; msg = `${n} won’t eat ${B[bait].toLowerCase()}. Keep going?`; }
    const f = document.createElement('figure'); if (no) f.className = 'no';
    f.innerHTML = `<img src="img/${k}.webp" alt="${n} card" width="150" height="215"><figcaption>${cap}</figcaption>`; lay.append(f); lay.scrollLeft = lay.scrollWidth;
    if (snags === 2) { const had = lb(); return end(had ? `Your line breaks! You lose all ${had} lb.` : 'Your line breaks, and you had nothing on it.'); }
    if (fish.length === 3) return end(`Three fish is the limit. You keep ${lb()} lb this hour!`);
    say.textContent = msg; stop.disabled = !fish.length;
  };
  stop.onclick = () => end(`You stop with ${lb()} lb in the livewell.`);
  fresh();
}
</script>''')
DHC=[('pottery','Pottery dry van load'),('green_chiles','Green chiles reefer load'),('strawberries','Strawberries reefer load'),('ice_cream','Ice cream reefer load'),('steel_beams','Steel beams flatbed load'),('lumber','Lumber flatbed load'),('hay_bales','Hay bales flatbed load'),('laptops','Laptops dry van load'),('blizzard','Blizzard road card'),('hot_market','Hot Market road card'),('pulled_over','Pulled Over inspection card'),('flatbed_trailer','Flatbed Trailer upgrade card'),('shortcut','Shortcut dispatch card')]
page('deadhead.html','Deadhead printable board game | Cut &amp; Deal','Deadhead is a print-at-home trucking board game for 2 to 4 players. Haul freight across the country for 12 days and never drive empty if you can help it.',f'''
<section class="hero mat"><div class="w"><div><p class="crumb"><a href="index.html#games">All games</a></p><h1>Deadhead</h1><p>Every empty mile costs you. Haul freight coast to coast for 12 days, line up your next load before you drop this one, and keep your tank full.</p><ul class="facts"><li>2 to 4 players</li><li>Ages 10 and up</li><li>About 60 minutes</li></ul><div class="row" style="margin-top:26px"><a class="btn" data-buy="deadhead" href="#box">Buy the files</a><a class="btn two" href="files/Deadhead_Rulebook.pdf">Read the rulebook (PDF)</a></div></div>
<div class="cv">{I('dh/cover','Deadhead box art: a red semi truck on a wet highway at sunset, with mountains behind',1000,1000)}</div></div></section>
<section class="sec"><div class="w"><h2>Plan a run</h2><p style="margin-top:12px">It’s day 4 and you’re in Kansas City with an empty dry van trailer. Fuel is $1 a block today, and you can drive 4 blocks a day. Book a load, then book the next one before you drop it off.</p>
<div class="play mat" id="play"><p class="step" id="step"></p><div class="lds" id="lds"></div><div class="bar"><p class="say" role="status" aria-live="polite" id="say"></p><button class="btn two" id="again" type="button" hidden>Plan another run</button></div></div></div></section>
<section class="sec pale"><div class="w how"><div><h2>How a day on the road goes</h2><ol><li><b>Flip a road card.</b> It sets the fuel price and brings blizzards, hot markets or road work.</li><li><b>Book a load.</b> Pick from the row before someone else grabs it.</li><li><b>Drive.</b> Every block costs fuel. Blocks with nothing on your trailer earn nothing.</li><li><b>Deliver on time.</b> Late loads lose pay every day.</li><li><b>Grow your fleet.</b> Buy reefer and flatbed trailers for the best-paying freight.</li></ol></div>{I('dh/board','The Deadhead board: a painted map of the United States with 18 cities joined by roads, and a 12-day track',1600,1144)}</div></section>
<section class="sec"><div class="w"><h2>60 loads to haul</h2><p style="margin-top:12px">Pottery out of Albuquerque, chiles to New York, steel beams out of Dallas. Every card is a painted scene.</p><div class="fish" tabindex="0" aria-label="Deadhead cards, scroll sideways">{''.join(I('dh/'+n,a,460,660,'loading="lazy"') for n,a in DHC)}</div></div></section>
<section class="sec mat" id="box"><div class="w box"><div><h2>What you get</h2><ul class="list"><li><b>108 cards:</b> 60 loads in three trailer types, plus road, inspection, upgrade and dispatch cards</li><li><b>20 by 14 inch board,</b> on four Letter pages or as one poster for a print shop</li><li><b>Driver mats</b> to track fuel, empty blocks and deliveries</li><li><b>Trucks, markers and play money</b></li><li><b>8-page rulebook</b> with a worked example</li><li><b>Score sheets</b></li></ul><p><b>Print only what you need.</b> Pick 2, 3 or 4 players and get one file with just the pieces your group uses: 22 to 25 sheets with card fronts only.</p><p>You get one download. It’s a digital product, so nothing is shipped.</p></div><div class="cta"><p class="pr" data-price="deadhead">$12</p><p>One payment. Print it as often as you like for your own table.</p><a class="btn" data-buy="deadhead" href="#box">Buy the files</a></div></div></section>
<section class="sec"><div class="w qa"><h2>Questions</h2><div><details><summary>What do I need to make it?</summary><p>A color printer, US Letter paper or cardstock, and scissors or a paper trimmer. Card sleeves and foam board for the board are optional.</p></details><details><summary>How many pages is it?</summary><p>22 sheets for 2 players, 24 for 3 and 25 for 4, with card fronts only. The 8-page rulebook is separate, and you can read it on a screen.</p></details><details><summary>How do I pick my number of players?</summary><p>Unzip the download and open Start Here. Pick your players and how you’ll print the cards, and it opens the right file. Page 1 lists every piece to cut out.</p></details><details><summary>Do I need to know anything about trucking?</summary><p>No. Every card tells you what it does. The rulebook explains the few trucking words, like reefer.</p></details><details><summary>Can I make copies for friends?</summary><p>Print as many as you like for your own household. Please don’t share the files or sell copies. Send your friends here instead.</p></details><details><summary>How was the art made?</summary><p>The paintings were made with AI image tools. The game design, rules and layout were built around them.</p></details></div></div></section>''','deadhead.html','Product page for Deadhead, a print-at-home trucking board game. It has a small playable demo of planning two loads, sample cards, the board, what is in the download and questions. Green cutting-mat look.',HERO+'''
.hero .crumb{font-size:16px;margin:0 0 12px}.cv img{border-radius:6px;box-shadow:0 14px 34px rgba(0,0,0,.4);transform:rotate(2deg);max-width:min(100%,520px);margin-inline:auto}.hero .facts{margin-top:0}
.play{border-radius:14px;padding:clamp(16px,3vw,30px);margin-top:24px}.step{margin:0 0 6px;font-size:20px;font-weight:700}
.lds{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px;padding-block:14px}
.ld{all:unset;box-sizing:border-box;cursor:pointer;background:#fff;color:#16251f;border-radius:10px;overflow:hidden;display:flex;flex-direction:column;min-height:170px;border:3px solid transparent}.ld:hover,.ld:focus-visible{border-color:#ffc72c}.ld:focus-visible{outline:3px solid #ffc72c;outline-offset:3px}
.ld .h{background:var(--t);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:7px 12px;font-weight:700}.ld .h b{font:400 26px/1 "Lilita One",sans-serif}.ld .b{padding:10px 12px;display:flex;flex-direction:column;gap:4px;font-size:16px}.ld .b strong{font-size:19px}.ld .e{margin-top:auto;font-weight:700;color:#7a2a22}.ld .e.z{color:#2c6e3f}
.ld[disabled]{cursor:default;opacity:.55}.ld[disabled]:hover{border-color:transparent}.ld.on{border-color:#ffc72c}
.tot{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:12px 0 4px}.tot div{background:rgba(255,255,255,.12);border-radius:10px;padding:12px 14px}.tot b{display:block;font:400 34px/1.1 "Lilita One",sans-serif}
.bar{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}.say{margin:0;font-size:19px;font-weight:700;flex:1 1 300px}
.how{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,5vw,60px);align-items:center}.how ol{padding-left:22px;margin:20px 0 0}.how li{margin-bottom:12px}.how img{border-radius:6px;box-shadow:0 8px 26px rgba(15,70,60,.22)}
.fish{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x proximity;padding:20px 4px 22px}.fish img{flex:0 0 210px;width:210px;scroll-snap-align:start;border-radius:10px;box-shadow:0 5px 14px rgba(15,70,60,.22)}
.box{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(24px,5vw,70px);align-items:center}.list{padding-left:22px;margin:20px 0}.list li{margin-bottom:9px}.cta{background:#fff;color:var(--ink);border-radius:8px;padding:30px}.cta .btn{width:100%}.pr{font:400 64px/1 "Lilita One",sans-serif;margin-bottom:12px}
.qa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:24px clamp(24px,5vw,70px)}
@media(max-width:820px){.how,.box,.qa{grid-template-columns:1fr}}''','''<script>
{
  const D = {"KC":{"KC":0,"MEM":2,"DAL":2,"SLC":4,"DEN":2,"CHI":2,"MSP":2,"COL":3,"PHX":6,"JAX":4},"MEM":{"KC":2,"MEM":0,"DAL":2,"SLC":6,"DEN":4,"CHI":2,"MSP":4,"COL":2,"PHX":6,"JAX":2},"DAL":{"KC":2,"MEM":2,"DAL":0,"SLC":6,"DEN":4,"CHI":4,"MSP":4,"COL":4,"PHX":4,"JAX":4},"SLC":{"KC":4,"MEM":6,"DAL":6,"SLC":0,"DEN":2,"CHI":6,"MSP":5,"COL":7,"PHX":4,"JAX":8},"DEN":{"KC":2,"MEM":4,"DAL":4,"SLC":2,"DEN":0,"CHI":4,"MSP":4,"COL":5,"PHX":4,"JAX":6},"CHI":{"KC":2,"MEM":2,"DAL":4,"SLC":6,"DEN":4,"CHI":0,"MSP":2,"COL":1,"PHX":8,"JAX":4},"MSP":{"KC":2,"MEM":4,"DAL":4,"SLC":5,"DEN":4,"CHI":2,"MSP":0,"COL":3,"PHX":8,"JAX":6},"COL":{"KC":3,"MEM":2,"DAL":4,"SLC":7,"DEN":5,"CHI":1,"MSP":3,"COL":0,"PHX":8,"JAX":3},"PHX":{"KC":6,"MEM":6,"DAL":4,"SLC":4,"DEN":4,"CHI":8,"MSP":8,"COL":8,"PHX":0,"JAX":8},"JAX":{"KC":4,"MEM":2,"DAL":4,"SLC":8,"DEN":6,"CHI":4,"MSP":6,"COL":3,"PHX":8,"JAX":0}}, N = { KC: 'Kansas City', MEM: 'Memphis', DAL: 'Dallas', SLC: 'Salt Lake City', DEN: 'Denver', CHI: 'Chicago', MSP: 'Minneapolis', COL: 'Columbus', PHX: 'Phoenix', JAX: 'Jacksonville' };
  const T = { V: ['Dry van', '#2f5d3a'], R: ['Reefer', '#1c6b88'] };
  const A = [['Greeting cards', 'V', 'KC', 'MEM', 2, 7, 2], ['Office chairs', 'V', 'DAL', 'SLC', 6, 16, 3], ['Parcels', 'V', 'MEM', 'SLC', 6, 15, 4], ['Barbecue meat', 'R', 'KC', 'CHI', 2, 8, 3]];
  const B = [['Parcels', 'V', 'MEM', 'COL', 2, 7, 3], ['Camping gear', 'V', 'DEN', 'PHX', 4, 12, 2], ['Popcorn', 'V', 'CHI', 'JAX', 4, 11, 2], ['Cereal', 'V', 'MSP', 'KC', 2, 7, 3]];
  const $ = i => document.getElementById(i), day = 4, cap = 4;
  let first;
  const s = n => n === 1 ? '' : 's';
  function show(row, at, pick) {
    $('lds').innerHTML = '';
    row.forEach(l => {
      const [n, t, a, b, bl, pay, due] = l, e = D[at][a], bt = document.createElement('button');
      bt.className = 'ld'; bt.type = 'button'; bt.style.setProperty('--t', T[t][1]);
      const lock = t === 'R';
      bt.innerHTML = `<span class="h"><span>${T[t][0]} load</span><b>$${pay}</b></span><span class="b"><strong>${n}</strong><span>${N[a]} to ${N[b]}</span><span>${bl} blocks · due in ${due} days</span><span class="e${e ? '' : ' z'}">${lock ? 'Needs a Reefer Trailer' : e ? `${e} empty block${s(e)} to get there` : 'Right here. No empty blocks.'}</span></span>`;
      if (lock) bt.disabled = true; else bt.onclick = () => pick(l);
      $('lds').append(bt);
    });
  }
  function start() {
    first = null; $('again').hidden = true;
    $('step').textContent = 'Step 1: book your first load';
    $('say').textContent = 'Pick a card. Watch the empty blocks.';
    show(A, 'KC', l => {
      first = l; const e = D.KC[l[2]];
      $('step').textContent = `Step 2: you booked ${l[0].toLowerCase()} for ${N[l[3]]}. Book your next load now.`;
      $('say').textContent = `Getting there and back takes ${e + l[4]} blocks. Now pick the load you’ll grab after ${N[l[3]]}.`;
      show(B, l[3], finish);
    });
  }
  function finish(l2) {
    const l1 = first, e1 = D.KC[l1[2]], e2 = D[l1[3]][l2[2]], t1 = e1 + l1[4], tot = t1 + e2 + l2[4];
    const late = (bl, due) => Math.max(0, day + Math.ceil(bl / cap) - 1 - (day + due));
    const p1 = Math.max(0, l1[5] - 3 * late(t1, l1[6])), p2 = Math.max(0, l2[5] - 3 * late(tot, l2[6])), lt = late(t1, l1[6]) + late(tot, l2[6]);
    const days = Math.ceil(tot / cap), net = p1 + p2 - tot, empty = e1 + e2;
    $('step').textContent = `Your run: ${l1[0].toLowerCase()} to ${N[l1[3]]}, then ${l2[0].toLowerCase()} to ${N[l2[3]]}`;
    $('lds').innerHTML = `<div class="tot" style="grid-column:1/-1"><div><b>${empty}</b>empty block${s(empty)}</div><div><b>${days}</b>day${s(days)} on the road</div><div><b>$${net}</b>after $${tot} of fuel${lt ? `, and $${3 * lt} late` : ''}</div><div><b>$${(net / days).toFixed(net % days ? 1 : 0)}</b>a day</div></div>`;
    $('say').textContent = empty === 0 && days === 1 ? 'No empty blocks, and done in a day. That’s how pros run.' : lt ? 'A load came in late, and that cost you. Short runs that start where the last one ends beat big paydays.' : net / days >= 4 ? 'Solid run, but those empty blocks still burned fuel. Look for a load that starts where your last one ends.' : 'Those empty blocks ate your profit. Look for a load that starts where your last one ends.';
    $('again').hidden = false; $('again').focus();
  }
  $('again').onclick = start; start();
}
</script>''','dh/og.jpg')
page('print-guide.html','How to print a board game | Cut &amp; Deal','How to print, cut and build a print-at-home board game: paper, printer settings, cards, board and tokens.',f'''
<section class="mat"><div class="w sec"><h1>How to print a board game</h1><p style="font-size:20px;margin:18px 0 0">You need a color printer, something to cut with, and an evening. Here’s how to get clean cards and a flat board.</p></div></section>
<section class="sec"><div class="w g"><div class="t"><h2>Get your supplies</h2><ul><li><b>Cardstock:</b> 65 to 110 lb cover, US Letter. Check your printer’s limit first.</li><li><b>Plain paper:</b> fine for the rulebook and mats.</li><li><b>A paper trimmer:</b> faster and straighter than scissors.</li><li><b>Optional:</b> card sleeves (2.5 by 3.5 inches), foam board and a glue stick.</li></ul></div><div>{I('net','Landing Net tackle card')}{I('finder','Fish Finder tackle card')}</div></div></section>
<section class="sec pale"><div class="w"><h2>Set up your printer</h2><div class="set"><div class="cut"><h3>Scale: 100%</h3><p>Choose 100% or Actual size. Fit to page shrinks the pieces.</p></div><div class="cut"><h3>Quality: best</h3><p>Use your printer’s best or photo setting for the cards and board.</p></div><div class="cut"><h3>Test one page</h3><p>Each rulebook has a test bar. Print that page and check that the bar measures 3 inches.</p></div></div></div></section>
<section class="sec"><div class="w g"><div class="t"><h2>Make the cards</h2><p><b>The easy way:</b> print the fronts only, cut them out and slip them into sleeves. Put a piece of colored paper behind each deck so you can tell them apart.</p><p><b>The fancy way:</b> print fronts and backs on both sides of cardstock. Choose to flip on the long edge, and test one sheet first.</p><p>Cut the long lines first, then the short ones. You’ll make fewer cuts and the cards will match.</p></div><div>{I('shrimp','Shrimp bait card')}{I('birds','Birds Diving conditions card')}</div></div></section>
<section class="sec pale"><div class="w g"><div class="t"><h2>Build the board</h2><ol><li>Trim each board page to its corner marks.</li><li>Lay the pages out and line up the edges.</li><li>Tape them together on the back, or glue them to foam board.</li></ol><p>Want it in one piece? Take the game’s one-page board file to a print shop and ask for a poster.</p></div><div class="one">{I('board','A finished game board, from Last Cast',1600,1142)}</div></div></section>
<section class="sec mat"><div class="w row" style="justify-content:space-between"><h2>Ready to print one?</h2><a class="btn" href="index.html#games">Browse the games</a></div></section>''','print-guide.html','Guide to printing and building a print-at-home board game: supplies, printer settings, cutting cards, and assembling the board. Green cutting-mat look with sample cards.','''
.g{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(24px,5vw,70px);align-items:center}.g>div:last-child{display:flex;gap:16px;justify-content:center}.g img{width:210px;border-radius:10px;box-shadow:0 6px 18px rgba(15,70,60,.25)}.g img+img{transform:translateY(22px) rotate(4deg)}.g .one img{width:100%;border-radius:6px}
.t h2{margin-bottom:16px}.t li{margin-bottom:9px}.t ul,.t ol{padding-left:22px}.set{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:26px}.set>div{background:#fff;padding:24px 22px 10px}.set h3{margin-bottom:8px;color:var(--mat)}
@media(max-width:820px){.g,.set{grid-template-columns:1fr}.g>div:last-child{padding-bottom:22px}.g img{width:44%}}''')
page('terms.html','Terms and refunds | Cut &amp; Deal','License, refund and privacy terms for Cut &amp; Deal.','''
<section class="mat"><div class="w sec" style="padding-block:48px"><h1>Terms and refunds</h1></div></section><section class="sec"><div class="w tm"><h2>What you’re buying</h2><p>You’re buying digital PDF files. We don’t ship a printed game. You’ll get a download link after you pay.</p><h2>How you can use the files</h2><p>Print as many copies as you like for yourself and your household. You can’t share, post or resell the files, or sell printed copies, without our written permission.</p><h2>Refunds</h2><p>If the files won’t open or print correctly, tell us within 14 days of buying. We’ll fix the problem or refund you.</p><h2>Privacy</h2><p>This website doesn’t use tracking cookies or collect personal information. The fonts load from Google. When you buy, our checkout provider collects what it needs to take your payment and send your files, under its own privacy policy.</p><p>When you follow an Amazon link, Amazon may collect information and set cookies under its own privacy notice.</p><h2>Contact</h2><p data-email>Reply to your order email and we’ll help.</p></div></section>''','terms.html','Terms page for a shop that sells print-at-home board games: what the download is, personal use license, refunds and privacy.','.tm h2{font-size:28px;margin:34px 0 10px}.tm h2:first-child{margin-top:0}')
open(OUT+'/404.html','w').write(open(OUT+'/terms.html').read().split('<main>')[0].replace('Terms and refunds | Cut &amp; Deal</title>','Page not found</title>').replace('href="site.css','href="/site.css').replace('<head>','<head><base href="/">')+'<main><section class="mat"><div class="w sec"><h1>That page isn’t here</h1><p style="margin:18px 0 26px">It may have moved. Start from the games page.</p><a class="btn" href="/">See the games</a></div></section></main></body></html>')
open(OUT+'/CNAME','w').write('printableboardgame.com\n');open(OUT+'/.nojekyll','w').write('')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DOM}{p}</loc></url>' for p in ['']+[g['page'] for g in GAMES]+['rules.html','paper.html','print-guide.html','terms.html'])+'</urlset>\n')

import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_rules.py')).read())
