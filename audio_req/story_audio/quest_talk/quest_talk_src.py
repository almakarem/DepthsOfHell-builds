"""Writes data/quest_talk.json: the talk before each keeper step and Merchant quest
(AMSA 2026-12-16: quests come out of a conversation with choices, then a pop-up to accept)."""
import json, os

P, A = "player", None  # A = the quest giver (filled per keeper)


def L(sp, t):
    return {"speaker": sp, "text": t}


def offer(giver, talk, ask, title, objective, accept="I'll do it.", decline="Not now."):
    """talk: list of (who, text) with who 'g' = giver, 'p' = Ajvar.
    ask: list of (option label, [(who, text), ...]) extra questions before accepting."""
    f = lambda arr: [L(giver if w == "g" else P, t) for w, t in arr]
    return {"talk": f(talk), "ask": [{"label": lab, "lines": f(ls)} for lab, ls in ask],
            "popup": {"title": title, "objective": objective}, "accept": accept, "decline": decline}


Q = {"_comment": "The conversation before each keeper step and Merchant quest (AMSA 2026-12-16). A keeper with a step to give opens with 'talk'; the player may pick each 'ask' option (more lore) any number of times, then 'accept' (opens the quest pop-up: title, objective, reward from story_systems.json, Accept / Not now) or 'decline'. 'chatter' = general talk from the keeper's 'Talk' option when nothing is due (one at random, not repeating the last). Speakers as in story.json.",
     "keepers": {}, "merchant": {}, "chatter": {}}

S = "solomon"
Q["keepers"][S] = [
    offer(S, [("g", "You kill them and you never look at them. A Lurker, a Wretch, a Hound. Do you know how many kinds of damned there are?"),
              ("p", "Enough."),
              ("g", "There are exactly as many as there are sins, multiplied by every way a man can be sorry. I am cataloguing them. I need specimens.")],
          [("Why catalogue the damned?", [("g", "I was given wisdom once. Wisdom is a hunger that never closes. Down here, the only thing left to know is them."),
                                          ("g", "If I can name every one, perhaps I can forget one. Just one. That would be a mercy.")]),
           ("What do you need from me?", [("g", "Kill a hundred of a single kind. The same kind, over and over, until the pattern shows. Then come back and tell me what you saw.")])],
          "Solomon's Catalogue", "Slay 100 of one kind of the damned."),
    offer(S, [("g", "A hundred showed me the shape of them. The shape is not enough."),
              ("g", "When you kill one, does it look surprised? I need to know if they still expect anything.")],
          [("They don't look surprised.", [("g", "No. Neither did I, when it was my turn. Two hundred and fifty, then. The numbers are beginning to mean something.")]),
           ("What do the numbers mean?", [("g", "Every soul here is a sum. What it did, minus what it regretted. I am trying to find the remainder.")])],
          "The Remainder", "Slay 250 of one kind of the damned."),
    offer(S, [("g", "Last night I woke and could not remember the name of a Wretch I studied for forty years."),
              ("p", "That sounds like a loss."),
              ("g", "It was the happiest hour I have had in a thousand years. Four hundred more. I think I am close.")],
          [("Why do you want to forget?", [("g", "I asked God for wisdom and He gave it. He did not say it could never be put down. Every face I have ever read is still in here.")])],
          "Close to Forgetting", "Slay 400 of one kind of the damned."),
    offer(S, [("g", "I have started losing count. Not of them. Of me. Which day it is. Which book I was reading."),
              ("g", "Seven hundred. Count them for me; I can't any more.")],
          [("Are you all right?", [("g", "For the first time since the Temple, I am not certain of something. You cannot imagine how light that feels.")])],
          "Count Them For Me", "Slay 700 of one kind of the damned."),
    offer(S, [("g", "One thousand. That is the number I asked for, in the dream at Gibeon. A thousand offerings for a single gift."),
              ("p", "And then?"),
              ("g", "And then I may forget them all. Every face. Even the ones I loved. Bring me the thousandth, and I will give you the seal I wore as a king.")],
          [("Are you sure you want this?", [("g", "No. That is how I know I am ready.")])],
          "The Thousandth Offering", "Slay 1000 of one kind of the damned.", accept="A thousand, then."),
]

M = "morgrim"
Q["keepers"][M] = [
    offer(M, [("g", "That blade. Who sharpened it, a cow?"),
              ("p", "It works."),
              ("g", "Works. A door 'works'. Bring it to +3 and show me, then we will talk about work.")],
          [("What do you forge down here?", [("g", "Chains, mostly. Hell orders chains the way a tavern orders ale. I have not made a thing I liked in a thousand years.")]),
           ("Why help me?", [("g", "Because you come back. Everyone else I forge for, I only see once.")])],
          "Show Me", "Raise any gear to +3 at the forge."),
    offer(M, [("g", "+3 holds. Barely. To go further the steel needs iron that has been under strain."),
              ("g", "The Second Circle hangs its sinners in chains that never rest. Bring me that iron, and take your gear to +6.")],
          [("Why chain iron?", [("g", "Iron that has held a soul learns patience. It does not crack when you ask too much of it. Neither will your sword.")])],
          "Iron That Held", "Raise gear to +6 and bring chain iron from the Second Circle."),
    offer(M, [("g", "You smell of rain. Good. The Third Circle's sleet freezes into glass if it falls on the dead long enough."),
              ("g", "I need it to temper past +9. Nothing else cools fast enough.")],
          [("Have you been down there?", [("g", "Once, to fetch a hammer someone threw. Never again. The rain talks.")])],
          "Sleet Glass", "Raise gear to +9 and bring sleet glass from the Third Circle."),
    offer(M, [("g", "Gold that was never spent. The misers in the Fourth Circle hoard it until it forgets it was ever money."),
              ("p", "And that makes it good for steel?"),
              ("g", "It makes it heavy with want. Fold it into a blade and the blade wants too. +12.")],
          [("Is that safe?", [("g", "Nothing I make is safe. That is why it works.")])],
          "Unspent Gold", "Raise gear to +12 and bring miser's gold from the Fourth Circle."),
    offer(M, [("g", "..."),
              ("g", "+15. Nobody has ever brought me +15. If you do, I will forge you one thing. Mine. Not Hell's."),
              ("p", "Why now?")],
          [("What will you make?", [("g", "I won't know until it is done. That is the point. Every other thing I have made, I knew before I lit the fire.")])],
          "Forged From Every Circle", "Raise gear to +15.", accept="Light the fire."),
]

K = "kara"
Q["keepers"][K] = [
    offer(K, [("g", "Twelfth. You look at me like you're trying to place me."),
              ("p", "Have we met?"),
              ("g", "Once. A long time ago, at a door. Never mind. I need crystals, five hundred. I'm building something, and I don't take loans.")],
          [("What are you building?", [("g", "A room. Somewhere in this Hall that's mine. Not a cell. Not a bank. Mine.")]),
           ("What do I get?", [("g", "A better rate. I don't do charity either.")])],
          "Kara's Room", "Donate 500 crystals at the bank."),
    offer(K, [("g", "When they locked me up, they took my comb. Bone, with a crack down the middle. Stupid thing to miss."),
              ("g", "It went down to the Second Circle with the rest of what they took. Find it?")],
          [("Who locked you up?", [("g", "The same ones who locked up everybody. I let someone through a door I was meant to hold. They made me sit in a cell longer than he was gone.")]),
           ("Why the comb?", [("g", "My mother made it. I don't remember her face. I remember the comb.")])],
          "The Cracked Comb", "Find Kara's comb in the Second Circle."),
    offer(K, [("g", "There are cells like mine all over the circles. Somebody in one of them is still counting the bars."),
              ("g", "Open one. Just one. I'll open a back room for you in return.")],
          [("Why does it matter to you?", [("g", "Because nobody opened mine.")])],
          "Count the Bars", "Free a prisoner from a cell."),
    offer(K, [("g", "Two thousand more."),
              ("p", "For what?"),
              ("g", "Don't ask what for.")],
          [("I'm asking.", [("g", "...A bed. A real one. And a window, painted on the wall. Laugh and I'll double it.")])],
          "Don't Ask", "Donate 2000 more crystals at the bank."),
    offer(K, [("g", "There's one thing left. The key to my old cell. It never left Hell; keys down here don't."),
              ("g", "Bring it to me. I want to lock that door from the outside, once.")],
          [("And then?", [("g", "And then, when you go again, Twelfth... take me with you.")])],
          "The Key to My Cell", "Find the key to Kara's old cell.", accept="I'll find it."),
]

N = "nyx"
Q["keepers"][N] = [
    offer(N, [("g", "Do you hear them? The grey ones, in the corners where nobody walks."),
              ("p", "I hear a lot of things down here."),
              ("g", "These are quieter. Souls nobody wept for. They fade if no one listens. Find one. Listen to it. Then tell me.")],
          [("What happens when they fade?", [("g", "Nothing. That is the worst of it. Not pain, not punishment. Just less of them, until there is none.")]),
           ("Why do you weep for them?", [("g", "Someone has to. It used to be my work, before. Now it is only my habit.")])],
          "Someone Has to Listen", "Find one unwept soul and hear its last memory."),
    offer(N, [("g", "The baker. I wept for him all night. I think he heard."),
              ("g", "Five more. Bring me their tokens, and I will weep for each of them, and give you a charm that brings you back once.")],
          [("Does weeping help them?", [("g", "It lets them go somewhere. I do not know where. Further than here.")])],
          "Five Tokens", "Hear five unwept souls."),
    offer(N, [("g", "There is a voice in the Third Circle I can't place. A child's. It doesn't sound dead."),
              ("p", "A child? Down here?"),
              ("g", "Ten souls, and keep your ears open in the rain. Tell me if you hear her.")],
          [("What did the voice say?", [("g", "Only one word. The same one, over and over. I won't say it. I think it was meant for you.")])],
          "A Voice in the Rain", "Hear ten unwept souls."),
    offer(N, [("g", "Eighteen. My eyes are tired. I have wept more this year than in a century."),
              ("g", "Keep going. I would rather be tired than empty.")],
          [("Rest, Nyx.", [("g", "Banshees don't rest. We only get quieter.")])],
          "Eighteen", "Hear eighteen unwept souls."),
    offer(N, [("g", "Twenty-five. And then I want to tell you about the first soul I ever wept for."),
              ("p", "Who was it?"),
              ("g", "Bring me twenty-five first. Some things are only said once.")],
          [("Is it hard to say?", [("g", "It was easy to forget. That is why it's hard to say.")])],
          "The First Soul", "Hear twenty-five unwept souls.", accept="Twenty-five."),
]

W = "warden"
Q["keepers"][W] = [
    offer(W, [("g", "You fight like a man who was taught by someone who hated him."),
              ("p", "I taught myself."),
              ("g", "Then you hated yourself. Good. That can be used. Beat five Guardians and show me you can hold a door, not just break one.")],
          [("What is the Pit?", [("g", "Where I put things that won't stay down. Win my trust and it opens to you.")]),
           ("Who are you?", [("g", "The Warden. That is all the name I need. The other one I left at a door, years ago.")])],
          "Hold a Door", "Defeat five Guardians."),
    offer(W, [("g", "Five. Fine. Guardians are guards. Princes are something else."),
              ("g", "Two Princes, and the Pit opens wider. You'll want the room.")],
          [("You've fought Princes?", [("g", "I've buried one. Under a name that wasn't his.")])],
          "Two Seats", "Defeat two Princes."),
    offer(W, [("g", "Anyone can win once. Win three rematches. Beat them when they know you're coming."),
              ("g", "Do it, and I'll tell you where a certain sun-marked door can be found.")],
          [("A sun-marked door?", [("g", "A knight left it. He walks where he likes. I don't.")])],
          "When They Know", "Win three rematches."),
    offer(W, [("g", "Now bleed for it. Two cursed rematches, the altar's full fury."),
              ("p", "Why do you want me hurt?"),
              ("g", "I don't. I want you able to take it. Those are different men.")],
          [("Did someone do this to you?", [("g", "Someone with a holy sword. He was gentle about it. That was worse.")])],
          "Bleed For It", "Win two cursed rematches."),
    offer(W, [("g", "You're ready. And then me."),
              ("p", "You want to fight me?"),
              ("g", "I want to see what you are when nobody is watching. The Pit, Twelfth. You and I.")],
          [("What if I win?", [("g", "Then I'll tell you my name. The real one. You won't like it.")])],
          "And Then Me", "Defeat the Warden in the Pit.", accept="The Pit, then."),
]

G = "merchant"
MQ = {
    "kitchen_coin": offer(G, [("g", "Ah, my favourite customer! My only customer, but still."),
                              ("g", "I've lost something. A coin. Old, worn, worth nothing. It rolled under the Cook's stove, last time I delivered his knives."),
                              ("p", "You want me to go into Behemoth's kitchen for a coin that's worth nothing?")],
                          [("Why does it matter?", [("g", "Sentiment. Terrible for business. It was the first coin I ever earned honestly. Which, down here, makes it a curiosity.")]),
                           ("What's in it for me?", [("g", "My gratitude, which is rarer than crystals. And a story, maybe, one day.")])],
                          "A Worn Coin", "Find the Merchant's worn coin in Behemoth's kitchen (floor 1-5)."),
    "sealed_letter": offer(G, [("g", "I need a courier. Someone who doesn't read other people's letters."),
                               ("g", "Carry this to a Guardian's door in the Second Circle and leave it there. Unopened. Can you do that?")],
                           [("Who is it for?", [("g", "For whoever opens that door one day. Not you. Not yet.")]),
                            ("What if I read it?", [("g", "Then I'll know. I always know. And you'll be a little worse off for it. Your choice.")])],
                           "The Sealed Letter", "Leave the Merchant's letter, unopened, at a Guardian's door in the Second Circle.",
                           accept="I won't open it."),
    "wooden_toy": offer(G, [("g", "Somewhere in the rain of the Third Circle there's a toy. Wooden. A little horse."),
                            ("p", "A child's toy? Down here?"),
                            ("g", "Things fall through. Little things. Bring it to me before the rain wears it smooth.")],
                        [("Whose is it?", [("g", "A girl's. Somebody carved it for her, badly, with too much love. ...I'm guessing. Merchants guess.")])],
                        "A Little Horse", "Find the wooden toy in the Third Circle."),
    "buy_debt": offer(G, [("g", "The Counting House keeps every soul's debt on paper. Paper can be bought."),
                          ("g", "Buy one back. Any soul. Four hundred crystals, and somebody down there stops owing.")],
                      [("Why would you pay for a stranger?", [("g", "I'm not paying. You are. I'm only telling you it can be done. The rest is between you and your pockets.")]),
                       ("Do you owe anyone?", [("g", "Everyone owes someone. My account is... complicated. Old. Family.")])],
                      "Paid in Full", "Buy back a soul's debt note in the Fourth Circle (400 crystals)."),
    "q5": offer(G, [("g", "There are wings in the Fifth Circle that fell from very high up."),
                    ("g", "Bring me one feather. Just one. For my collection.")],
                [("You collect feathers?", [("g", "I collect things I used to have. Ahem. Things I used to SELL. Stock. Inventory.")])],
                "A Fallen Feather", "Bring a feather from a fallen wing in the Fifth Circle."),
    "q6": offer(G, [("g", "The Sixth Circle is all temper and no light. Take this candle stub."),
                    ("g", "Light it somewhere in the wrathful dark and leave it burning. Don't look back at it.")],
                [("Why a candle?", [("g", "Somebody waiting at home used to keep one in the window. I thought the dark down there could use one.")])],
                "A Candle in the Dark", "Light the candle stub in the Sixth Circle and leave it burning."),
    "q7": offer(G, [("g", "In the Seventh Circle they write down every broken promise. Whole libraries of them."),
                    ("g", "Find one. Any one. Bring it to me.")],
                [("Why a broken promise?", [("g", "I made one, once. To someone I loved. I want to see if mine is in there.")])],
                "A Promise Broken", "Find a written broken promise in the Seventh Circle."),
    "q8": offer(G, [("g", "Liars keep diaries. Did you know? They have to, to keep their stories straight."),
                    ("g", "Bring me the last page of one, from the Eighth Circle. The last page is where they finally write the truth.")],
                [("Are you a liar?", [("g", "I'm a merchant. It's a sort of cousin.")])],
                "The Last Page", "Bring the last page of a liar's diary from the Eighth Circle."),
    "q9": offer(G, [("g", "The Ninth Circle. The bottom. The King's own floor."),
                    ("g", "My last errand is the simplest one. Come back alive."),
                    ("p", "That's not an errand.")],
                [("Why do you care?", [("g", "...Bad for business, a dead customer. That's all. That's all it is.")])],
                "Come Back Alive", "Return from the Ninth Circle alive.", accept="I'll come back."),
}
Q["merchant"] = MQ

Q["chatter"] = {
    "solomon": ["I read a soul's whole life once and could not find the moment it went wrong. I think there wasn't one. That frightens me more than the alternative.",
                "Seven hundred wives, they wrote. It was not seven hundred. Historians cannot count, and I could not stop them.",
                "If you find a book down there, bring it. Even a bad one. Especially a bad one. Bad books are honest about what people wanted."],
    "morgrim": ["Every chain in this Hall, I made. Every one. Don't touch them. They remember.",
                "Hell doesn't want good steel. It wants steel that lasts. Those are different things.",
                "Your gear's talking. It says you drop it when you die. Stop dying."],
    "kara": ["I counted the coins three times. They're all there. I'm told that makes me trustworthy. I think it makes me bored.",
             "You look tired, Twelfth. Tired looks expensive on you.",
             "Some doors you let people through. Some you don't. I've done both. I only regret one of them, and it isn't yours."],
    "nyx": ["Sit a moment. The Hall is quiet tonight. Quiet is rare.",
            "The grey ones don't scream. That's how you know they've been forgotten.",
            "I used to sing at deaths, up there. Now I only hum. Nobody here wants a song."],
    "warden": ["The Pit is quiet when you're gone. I don't like it quiet.",
               "Light hurts you. I've seen you flinch at torches. Interesting.",
               "Keep your guard higher on the left. Someone taught you badly, or taught you to lose."],
    "merchant": ["Business is slow. Business is always slow. You're my only customer, and you keep dying.",
                 "Did you eat? You never eat. Not that it's my business. Everything's my business. I'm a merchant.",
                 "That look on your face. Your... someone used to make that face. Never mind. Potions?"],
}

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json.dump(Q, open(os.path.join(root, "data/quest_talk.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n = sum(len(o["talk"]) + sum(len(a["lines"]) for a in o["ask"]) for v in Q["keepers"].values() for o in v)
    n += sum(len(o["talk"]) + sum(len(a["lines"]) for a in o["ask"]) for o in Q["merchant"].values())
    n += sum(len(v) for v in Q["chatter"].values())
    print("lines", n)
