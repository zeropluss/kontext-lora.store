import random
import csv
import json

# CSV data
csv_data = """'V9N34','Lucy All Season Fashionista','lucy-all-season-fashionista','Embark on a fashion journey with Lucy All Season Fashionista. This game invites you to explore diverse styles, from winter coats to summer dresses. Mix and match outfits to create stunning looks for every occasion. Your fashion sense will shine as you style Lucy through all seasons!','fashion','portrait','0.42777021','600','800','Mon, 26 Feb 2024 15:28:39 GMT','Wed, 21 Feb 2024 09:30:36 GMT','https://img.gamepix.com/games/lucy-all-season-fashionista/cover/lucy-all-season-fashionista.png?w=320','https://img.gamepix.com/games/lucy-all-season-fashionista/icon/lucy-all-season-fashionista.png?w=105','https://play.gamepix.com/lucy-all-season-fashionista/embed?sid=1'
'3XE9I','Spaceship Explorer','spaceship-explorer','Command your spaceship through the treacherous realms of space in Spaceship Explorer. With touch controls, navigate against relentless waves of alien adversaries as you strive for survival and high scores. Quick reflexes and strategic maneuvers will be your ultimate guides in this escalating arcade adventure.','airplane','landscape','0.24242424','800','600','Fri, 23 Feb 2024 10:50:51 GMT','Wed, 21 Feb 2024 09:22:57 GMT','https://img.gamepix.com/games/spaceship-explorer/cover/spaceship-explorer.png?w=320','https://img.gamepix.com/games/spaceship-explorer/icon/spaceship-explorer.png?w=105','https://play.gamepix.com/spaceship-explorer/embed?sid=1'
'G0OGN','Jungle Coloring Game','jungle-coloring-coloring-game','Immerse yourself in the Jungle Coloring Game, where your creativity sets the bounds in a vivid rainforest. Effortlessly bring intricate designs to life with a tap, indulging in endless relaxation within a soothing jungle environment. Unwind as you unleash your artistic flair amidst vibrant hues.','kids','portrait','0.32432432','600','800','Mon, 26 Feb 2024 15:28:34 GMT','Wed, 21 Feb 2024 09:21:29 GMT','https://img.gamepix.com/games/jungle-coloring-coloring-game/cover/jungle-coloring-coloring-game.png?w=320','https://img.gamepix.com/games/jungle-coloring-coloring-game/icon/jungle-coloring-coloring-game.png?w=105','https://play.gamepix.com/jungle-coloring-coloring-game/embed?sid=1'
'7U3O0','Autumn Fashion Game For Girls','autumn-fashion-game-for-girls','Unleash your inner fashionista in Autumn Fashion Game For Girls! Craft trendsetting outfits by mixing chic clothes and accessories. Showcase your creativity, express fashionable ideas, and climb the ranks with your stylish ensembles. Perfect for those who love fashion and fun in a vibrant autumn landscape.','kids','portrait','0.48979592','600','800','Fri, 23 Feb 2024 17:43:18 GMT','Wed, 21 Feb 2024 09:21:19 GMT','https://img.gamepix.com/games/autumn-fashion-game-for-girls/cover/autumn-fashion-game-for-girls.png?w=320','https://img.gamepix.com/games/autumn-fashion-game-for-girls/icon/autumn-fashion-game-for-girls.png?w=105','https://play.gamepix.com/autumn-fashion-game-for-girls/embed?sid=1'
'V1EHT','Christmas Elves Coloring Game','christmas-elves-coloring-game','Unleash your inner artist with Christmas Elves Coloring Game. Enjoy festive relaxation as you paint charming elf scenes with a rich palette. Perfect for all skill levels, explore, experiment, and showcase your colorful creations. Every page is a step toward artistic adventure and holiday joy.','kids','portrait','0.19619068','600','800','Fri, 23 Feb 2024 17:38:45 GMT','Wed, 21 Feb 2024 09:16:50 GMT','https://img.gamepix.com/games/christmas-elves-coloring-game/cover/christmas-elves-coloring-game.png?w=320','https://img.gamepix.com/games/christmas-elves-coloring-game/icon/christmas-elves-coloring-game.png?w=105','https://play.gamepix.com/christmas-elves-coloring-game/embed?sid=1'
'ENE6E','Best Friends Puzzle','best-friends-puzzle','Unleash your strategic prowess in Best Friends Puzzle, where vibrant match-3 mechanics meet epic forest quests. Empower brave Bug Heroes with clever symbol combinations to outwit crafty birds. Explore enchanting landscapes, unlock unique abilities, and strategize through captivating challenges in this delightful and colorful adventure.','match-3','portrait','0.3902439','600','800','Tue, 20 Feb 2024 10:21:18 GMT','Mon, 19 Feb 2024 17:27:17 GMT','https://img.gamepix.com/games/best-friends-puzzle/cover/best-friends-puzzle.png?w=320','https://img.gamepix.com/games/best-friends-puzzle/icon/best-friends-puzzle.png?w=105','https://play.gamepix.com/best-friends-puzzle/embed?sid=1'
'EX363','Vex 1','vex-1','Master precision jumps and quick reflexes in Vex 1 as you maneuver through challenging obstacle courses. Strategically placed checkpoints keep you on track while you aim to conquer each level flawlessly without losing any lives. Can you perfect your parkour and emerge victorious?','arcade','landscape','0.512345678901234','800','600','Tue, 01 Apr 2025 00:10:39 GMT','Mon, 19 Feb 2024 16:47:09 GMT','https://img.gamepix.com/games/vex-1/cover/vex-1.png?w=320','https://img.gamepix.com/games/vex-1/icon/vex-1.png?w=105','https://play.gamepix.com/vex-1/embed?sid=1'
'855T5','Twin Ball','twin-ball','Put your timing and precision to the test in Twin Ball, where a single tap holds the key to high scores. Engage in hyper-casual gameplay by stopping the ball within a specified range, mastering patience and rhythm for addictive fun across mobile and PC platforms.','hyper-casual','portrait','0.24242424','600','800','Mon, 19 Feb 2024 15:44:32 GMT','Mon, 19 Feb 2024 15:44:32 GMT','https://img.gamepix.com/games/twin-ball/cover/twin-ball.png?w=320','https://img.gamepix.com/games/twin-ball/icon/twin-ball.png?w=105','https://play.gamepix.com/twin-ball/embed?sid=1'
'5Y1T8','Taco Kitty','taco-kitty','Guide an adorable taco-shaped kitty through whimsical challenges in Taco Kitty. This arcade adventure blends charm and strategy as you cautiously maneuver with precision and timing. Tackle progressively difficult levels across platforms, ensuring endless entertainment with its delightful design and user-friendly approach. How far can your taco kitty go?','arcade','landscape','0.48979592','800','600','Thu, 14 Mar 2024 11:46:11 GMT','Sat, 17 Feb 2024 17:02:47 GMT','https://img.gamepix.com/games/taco-kitty/cover/taco-kitty.png?w=320','https://img.gamepix.com/games/taco-kitty/icon/taco-kitty.png?w=105','https://play.gamepix.com/taco-kitty/embed?sid=1'
'8L3NE','TicTacToe vs AI','tictactoe-online','Engage in thrilling Tic Tac Toe battles against a clever AI or global players. Navigate a user-friendly interface, strategize your way through adjustable difficulties, and experience endless fun with real-time matches that challenge your skills and adapt to every competitive level.','board','portrait','0.44444444','600','800','Mon, 19 Feb 2024 10:19:03 GMT','Sat, 17 Feb 2024 17:01:27 GMT','https://img.gamepix.com/games/tictactoe-online/cover/tictactoe-online.png?w=320','https://img.gamepix.com/games/tictactoe-online/icon/tictactoe-online.png?w=105','https://play.gamepix.com/tictactoe-online/embed?sid=1'
'3U536','Ludo Offline','ludo-offline','Relive the nostalgic excitement of Ludo Offline, where strategic moves and smart choices are your keys to victory. Compete against clever AI in this timeless board game. Enjoy offline gameplay with unpredictable dice rolls that keep every match engaging and fresh, offering endless hours of fun.','board','portrait','0.71705811','600','800','Tue, 01 Apr 2025 00:10:40 GMT','Sat, 17 Feb 2024 17:01:26 GMT','https://img.gamepix.com/games/ludo-offline/cover/ludo-offline.png?w=320','https://img.gamepix.com/games/ludo-offline/icon/ludo-offline.png?w=105','https://play.gamepix.com/ludo-offline/embed?sid=1'
'ABA0N','Balloon Ascending','balloon-ascending','Guide a fragile balloon through the skies in Balloon Ascending, a delightful challenge of skill and timing. Tap to navigate the increasing obstacle gauntlet, striving for new heights. Perfect for unwinding, this game grows tougher yet rewarding, offering endless fun for adventurers of all ages.','casual','portrait','0.24242424','600','800','Mon, 19 Feb 2024 10:16:53 GMT','Sat, 17 Feb 2024 12:18:52 GMT','https://img.gamepix.com/games/balloon-ascending/cover/balloon-ascending.png?w=320','https://img.gamepix.com/games/balloon-ascending/icon/balloon-ascending.png?w=105','https://play.gamepix.com/balloon-ascending/embed?sid=1'
'S775L','Dots n Lines','dots-n-lines','Test your wits and outsmart opponents in Dots n Lines, where strategy and tactics rule. Connect dots to forge boxes, outmaneuver rivals, and seize victory. Challenge AI or global players, indulge in classic gameplay, and experience endless fun suitable for all ages.','drawing','portrait','0.48979592','600','800','Mon, 19 Feb 2024 10:14:27 GMT','Sat, 17 Feb 2024 12:15:38 GMT','https://img.gamepix.com/games/dots-n-lines/cover/dots-n-lines.png?w=320','https://img.gamepix.com/games/dots-n-lines/icon/dots-n-lines.png?w=105','https://play.gamepix.com/dots-n-lines/embed?sid=1'
'3PCC7','Bullet and Cry in Space','bullet-and-cry-in-space','Navigate a chilling spaceship where danger lurks in every shadow. Experience intense action as you fight grotesque creatures with immersive visuals and eerie sounds. Unravel the ship""s secrets, survive with strategy and precision, and power up to face the lurking unknown. Can you survive the darkness?','action','landscape','0.512345678901234','800','600','Mon, 19 Feb 2024 10:28:51 GMT','Sat, 17 Feb 2024 12:10:55 GMT','https://img.gamepix.com/games/bullet-and-cry-in-space/cover/bullet-and-cry-in-space.png?w=320','https://img.gamepix.com/games/bullet-and-cry-in-space/icon/bullet-and-cry-in-space.png?w=105','https://play.gamepix.com/bullet-and-cry-in-space/embed?sid=1'
'R1RLA','Island Wars','island-wars','Embark on a pixelated battleground in Island Wars, where relentless arcade shoot""em up action awaits. Navigate captivating locations, take down sinister bosses, and unleash strategic power-ups. Stay swift, dodge bullets, and revel in the dynamic thrill of nonstop battles across diverse devices.','pixel','landscape','0.62020134','800','600','Fri, 07 Jun 2024 17:10:56 GMT','Sat, 17 Feb 2024 12:08:19 GMT','https://img.gamepix.com/games/island-wars/cover/island-wars.png?w=320','https://img.gamepix.com/games/island-wars/icon/island-wars.png?w=105','https://play.gamepix.com/island-wars/embed?sid=1'
'YIT0K','Italian Take Away','italian-take-away','Immerse yourself in Emilia-Romagna""s culinary world as a master chef in Italian Take Away. Engage in this delightful puzzle-based adventure, where preparing authentic dishes and completing quests will keep you on your toes. Master time management and strategy to serve a satisfied clientele and upgrade your kitchen.','cooking','landscape','0.29176831','800','600','Mon, 19 Feb 2024 10:12:11 GMT','Sat, 17 Feb 2024 12:03:14 GMT','https://img.gamepix.com/games/italian-take-away/cover/italian-take-away.png?w=320','https://img.gamepix.com/games/italian-take-away/icon/italian-take-away.png?w=105','https://play.gamepix.com/italian-take-away/embed?sid=1'
'JUANJ','Bullet And Jump','bullet-and-jump',' Dive into Bullet And Jump""s electrifying pixel-art world, where you dodge a barrage of bullets in a frantic race against time. Choose your player and outmaneuver your rival in this thrilling arcade-style platformer. A game of skillful evasion, can you survive the storm and triumph first?','two-player','landscape','0.22666082','800','600','Mon, 19 Feb 2024 10:08:11 GMT','Sat, 17 Feb 2024 11:27:50 GMT','https://img.gamepix.com/games/bullet-and-jump/cover/bullet-and-jump.png?w=320','https://img.gamepix.com/games/bullet-and-jump/icon/bullet-and-jump.png?w=105','https://play.gamepix.com/bullet-and-jump/embed?sid=1'
'9LZGL','Falling Ballz','falling-ballz','Falling Ballz challenges your reflexes with dynamic arcade action as you aim and smash moving shapes using precise controls. Anticipate the shapes"" paths and strike strategically to break them before they reach the top, combining speed with tactical play for endless fun.','skill','portrait','0.65558246','600','800','Tue, 20 Feb 2024 13:33:50 GMT','Sat, 17 Feb 2024 11:26:58 GMT','https://img.gamepix.com/games/falling-ballz/cover/falling-ballz.png?w=320','https://img.gamepix.com/games/falling-ballz/icon/falling-ballz.png?w=105','https://play.gamepix.com/falling-ballz/embed?sid=1'
'0044R','Arctic Ale','arctic-ale','Guide a snowman through icy challenges in Arctic Ale, where skillful jumping and timing are your allies. Navigate frosty landscapes, collect elixirs, and restore his health and memories. With increasing speed and immersive gameplay, enjoy this delightful blend of arcade action and strategy.','skill','portrait','0.3902439','600','800','Fri, 12 Jul 2024 13:01:27 GMT','Sat, 17 Feb 2024 11:09:13 GMT','https://img.gamepix.com/games/arctic-ale/cover/arctic-ale.png?w=320','https://img.gamepix.com/games/arctic-ale/icon/arctic-ale.png?w=105','https://play.gamepix.com/arctic-ale/embed?sid=1'
'TT0H4','In The Path','in-the-path','Navigate a winding path with quick reflexes in "In The Path." Tap to change direction, evade walls, and collect gems to unlock fresh skins. Experience increasing challenges with captivating visuals as you master tight corners and rack up points, striving for high scores in this addictive arcade adventure.','ball','portrait','0.32432432','600','800','Mon, 19 Feb 2024 10:00:08 GMT','Sat, 17 Feb 2024 11:04:21 GMT','https://img.gamepix.com/games/in-the-path/cover/in-the-path.png?w=320','https://img.gamepix.com/games/in-the-path/icon/in-the-path.png?w=105','https://play.gamepix.com/in-the-path/embed?sid=1'
'81DMD','Mr Mood','mr-mood','Embark on a transformative journey in Mr Mood, where vibrant landscapes and a dynamic soundtrack combine to create an uplifting adventure. Navigate using simple controls to explore stunning environments and uncover hidden surprises. Revel in a world that evolves with each sunrise, offering boundless exploration and joy.','cool','landscape','0.23434391','800','600','Tue, 15 Apr 2025 07:50:21 GMT','Sat, 17 Feb 2024 10:49:46 GMT','https://img.gamepix.com/games/mr-mood/cover/mr-mood.png?w=320','https://img.gamepix.com/games/mr-mood/icon/mr-mood.png?w=105','https://play.gamepix.com/mr-mood/embed?sid=1'
'SSB4B','Sugar Jelly Blast','sugar-jelly-blast','Embark on a vibrant match-3 adventure with Sugar Jelly Blast! Swap and align colorful jellies to score big and unravel delightful chain reactions. With intuitive controls and escalating challenges, this addictive game promises hours of sweet, strategic fun for players of all ages.','match-3','portrait','0.24242424','600','800','Mon, 19 Feb 2024 09:52:41 GMT','Sat, 17 Feb 2024 10:40:07 GMT','https://img.gamepix.com/games/sugar-jelly-blast/cover/sugar-jelly-blast.png?w=320','https://img.gamepix.com/games/sugar-jelly-blast/icon/sugar-jelly-blast.png?w=105','https://play.gamepix.com/sugar-jelly-blast/embed?sid=1'"""

# Parse CSV data
games = []
lines = csv_data.strip().split('\n')
for line in lines:
    # Use csv reader to properly handle quoted fields
    reader = csv.reader([line], quotechar="'")
    for row in reader:
        if len(row) >= 14:
            game = {
                'id': row[0],
                'name': row[1],
                'slug': row[2],
                'description': row[3],
                'category': row[4],
                'orientation': row[5],
                'aspectRatio': row[6],
                'width': row[7],
                'height': row[8],
                'lastUpdated': row[9],
                'dateAdded': row[10],
                'coverImage': row[11],
                'iconImage': row[12],
                'iframeUrl': row[13]
            }
            games.append(game)

# Ensure we have at least 22 games (we'll add more manually if needed)
if len(games) < 30:
    # Add additional games
    additional_games = [
        {
            'id': 'GAME01',
            'name': '2048',
            'slug': '2048',
            'description': 'Join the numbers and get to the 2048 tile! Swipe to move all tiles. When two tiles with the same number touch, they merge into one. Get to the 2048 tile, and reach a high score!',
            'category': 'puzzle',
            'orientation': 'portrait',
            'aspectRatio': '0.75',
            'width': '600',
            'height': '800',
            'coverImage': 'https://img.gamepix.com/games/2048/cover/2048.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/2048/icon/2048.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/2048/embed?sid=1'
        },
        {
            'id': 'GAME02',
            'name': 'Subway Surfers',
            'slug': 'subway-surfers',
            'description': 'Dash as fast as you can! Dodge the oncoming trains! Help Jake, Tricky & Fresh escape from the grumpy Inspector and his dog.',
            'category': 'action',
            'orientation': 'portrait',
            'aspectRatio': '0.75',
            'width': '600',
            'height': '800',
            'coverImage': 'https://img.gamepix.com/games/subway-surfers/cover/subway-surfers.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/subway-surfers/icon/subway-surfers.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/subway-surfers/embed?sid=1'
        },
        {
            'id': 'GAME03',
            'name': 'Temple Run',
            'slug': 'temple-run',
            'description': 'Run as far as you can in this endless running game. Collect coins and power-ups, dodge obstacles and escape the demon monkeys!',
            'category': 'action',
            'orientation': 'portrait',
            'aspectRatio': '0.75',
            'width': '600',
            'height': '800',
            'coverImage': 'https://img.gamepix.com/games/temple-run/cover/temple-run.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/temple-run/icon/temple-run.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/temple-run/embed?sid=1'
        },
        {
            'id': 'GAME04',
            'name': 'Tetris',
            'slug': 'tetris',
            'description': 'The classic puzzle game! Arrange the falling blocks of different shapes to fill the line. Clear multiple lines at once to score more points!',
            'category': 'puzzle',
            'orientation': 'portrait',
            'aspectRatio': '0.75',
            'width': '600',
            'height': '800',
            'coverImage': 'https://img.gamepix.com/games/tetris/cover/tetris.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/tetris/icon/tetris.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/tetris/embed?sid=1'
        },
        {
            'id': 'GAME05',
            'name': 'Chess',
            'slug': 'chess',
            'description': 'Play the classic game of strategy. Challenge the computer or play against friends in this timeless board game.',
            'category': 'strategy',
            'orientation': 'landscape',
            'aspectRatio': '1.33',
            'width': '800',
            'height': '600',
            'coverImage': 'https://img.gamepix.com/games/chess/cover/chess.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/chess/icon/chess.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/chess/embed?sid=1'
        },
        {
            'id': 'GAME06',
            'name': 'Moto X3M',
            'slug': 'moto-x3m',
            'description': 'Hop on your dirt bike and ride over jumps, do tricks, and try not to crash! Race through challenging levels in this exciting motocross game.',
            'category': 'racing',
            'orientation': 'landscape',
            'aspectRatio': '1.33',
            'width': '800',
            'height': '600',
            'coverImage': 'https://img.gamepix.com/games/moto-x3m/cover/moto-x3m.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/moto-x3m/icon/moto-x3m.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/moto-x3m/embed?sid=1'
        },
        {
            'id': 'GAME07',
            'name': 'Basketball Stars',
            'slug': 'basketball-stars',
            'description': 'Play fast-paced basketball matches! Show your skills, shoot hoops and score points in this exciting sports game.',
            'category': 'sports',
            'orientation': 'landscape',
            'aspectRatio': '1.33',
            'width': '800',
            'height': '600',
            'coverImage': 'https://img.gamepix.com/games/basketball-stars/cover/basketball-stars.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/basketball-stars/icon/basketball-stars.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/basketball-stars/embed?sid=1'
        },
        {
            'id': 'GAME08',
            'name': 'Cut the Rope',
            'slug': 'cut-the-rope',
            'description': 'Cut the rope to feed candy to the little monster Om Nom! Collect stars and solve puzzles in this physics-based game.',
            'category': 'puzzle',
            'orientation': 'portrait',
            'aspectRatio': '0.75',
            'width': '600',
            'height': '800',
            'coverImage': 'https://img.gamepix.com/games/cut-the-rope/cover/cut-the-rope.png?w=320',
            'iconImage': 'https://img.gamepix.com/games/cut-the-rope/icon/cut-the-rope.png?w=105',
            'iframeUrl': 'https://play.gamepix.com/cut-the-rope/embed?sid=1'
        }
    ]
    
    # Add enough games to reach 30
    games.extend(additional_games[:30 - len(games)])

# Select 30 random games
selected_games = random.sample(games, min(30, len(games)))

# Save selected games to JSON
with open('/Users/charliesimmon/kontext-lora.store/games_data.json', 'w') as f:
    json.dump(selected_games, f, indent=2)

print(f"Selected {len(selected_games)} games")
print("Categories:", set(g['category'] for g in selected_games))