"""Hand-authored practice items for the Power Up Units 4, 5 and 6 test.

From the school notice:
- Vocabulary: the weather (U6 pp. 68-69), parts of the house (U4 p. 48),
  animals (U5 p. 57).
- Grammar: comparatives (older, smaller, nicer, bigger, newer), superlatives
  (oldest, youngest, shortest, longest, smallest, biggest), possessive
  pronouns (mine, his, hers, ours, theirs, yours), prepositions (above,
  below, near, opposite).

All questions are original. Objective formats only, auto-graded.
"""

SECTIONS = ["listening", "vocabulary", "grammar", "reading", "writing"]
COUNTS = {"listening": 4, "vocabulary": 6, "grammar": 8, "reading": 1, "writing": 3}


def _listen(audio, options, answer):
    return {"section": "listening", "format": "listen_pick", "prompt": "Listen and choose.",
            "payload": {"audio": audio, "options": options, "answer": answer}}


def _mcq(section, prompt, options, answer):
    return {"section": section, "format": "mcq", "prompt": prompt,
            "payload": {"options": options, "answer": answer}}


def _spell(emoji, word):
    return {"section": "vocabulary", "format": "spell_letters",
            "prompt": "Look at the picture. Put the letters in order.",
            "payload": {"emoji": emoji, "answer": word}}


def _order(sentence):
    return {"section": "writing", "format": "order", "prompt": "Put the words in order.",
            "payload": {"tokens": sentence.split(" "), "answer": sentence}}


ITEMS = [
    # ================================================= 1. LISTENING
    _listen("It's sunny and hot today.", ["sunny", "rainy", "snowy"], "sunny"),
    _listen("Take your umbrella. It's raining.", ["raining", "snowing", "windy"], "raining"),
    _listen("It's very windy. Hold your hat!", ["windy", "cloudy", "foggy"], "windy"),
    _listen("It's snowing and it's very cold.", ["cold and snowy", "hot and sunny", "warm and cloudy"],
            "cold and snowy"),
    _listen("My bedroom is on the second floor.", ["first floor", "second floor", "third floor"],
            "second floor"),
    _listen("We keep our bikes in the basement.", ["in the basement", "on the roof", "on the balcony"],
            "in the basement"),
    _listen("The cat is on the roof!", ["on the roof", "in the lift", "upstairs"], "on the roof"),
    _listen("The whale is the biggest animal.", ["the whale", "the elephant", "the giraffe"], "the whale"),
    _listen("The giraffe has got the longest neck.", ["the giraffe", "the snake", "the zebra"],
            "the giraffe"),
    _listen("Look! There's a rainbow in the sky.", ["a rainbow", "a cloud", "the snow"], "a rainbow"),
    _listen("The cow and the sheep live on the farm.", ["on the farm", "in the sea", "in the town centre"],
            "on the farm"),
    _listen("The bird is above the tree.", ["above", "below", "opposite"], "above"),
    _listen("The bank is opposite the park.", ["opposite", "near", "below"], "opposite"),
    _listen("This pencil is mine.", ["mine", "yours", "hers"], "mine"),

    # ================================================= 2. VOCABULARY
    # Weather
    _mcq("vocabulary", "☀️ It's ___.", ["sunny", "cloudy", "snowy"], "sunny"),
    _mcq("vocabulary", "☁️ It's ___.", ["cloudy", "sunny", "windy"], "cloudy"),
    _mcq("vocabulary", "🌧️ It's ___.", ["raining", "snowing", "hot"], "raining"),
    _mcq("vocabulary", "❄️ It's ___.", ["snowing", "raining", "sunny"], "snowing"),
    _mcq("vocabulary", "💨 It's ___.", ["windy", "foggy", "hot"], "windy"),
    _mcq("vocabulary", "🥵 In summer it's ___.", ["hot", "cold", "snowy"], "hot"),
    _mcq("vocabulary", "🥶 In winter it's ___.", ["cold", "hot", "sunny"], "cold"),
    {"section": "vocabulary", "format": "match", "prompt": "Match the weather.",
     "payload": {"pairs": [
         {"left": "☀️", "right": "sunny"},
         {"left": "🌧️", "right": "rainy"},
         {"left": "❄️", "right": "snowy"},
         {"left": "💨", "right": "windy"},
         {"left": "☁️", "right": "cloudy"}]}},
    _mcq("vocabulary", "🌈 Look! It's a ___.", ["rainbow", "cloud", "snow"], "rainbow"),
    _mcq("vocabulary", "⛈️ Rain, wind and clouds. The weather is ___!", ["terrible", "sunny", "hot"], "terrible"),
    _mcq("vocabulary", "☁️ There's a big ___ in the sky.", ["cloud", "rainbow", "sun"], "cloud"),
    {"section": "vocabulary", "format": "match", "prompt": "Match the words.",
     "payload": {"pairs": [
         {"left": "sun", "right": "sunny"},
         {"left": "rain", "right": "rainy"},
         {"left": "wind", "right": "windy"},
         {"left": "cloud", "right": "cloudy"},
         {"left": "snow", "right": "snowy"}]}},
    _spell("☀️", "sunny"),
    _spell("💨", "windy"),
    _spell("☁️", "cloudy"),

    # Parts of the house
    _mcq("vocabulary", "The top of a house is the ___.", ["roof", "basement", "stairs"], "roof"),
    _mcq("vocabulary", "The room under the ground is the ___.", ["basement", "balcony", "roof"],
         "basement"),
    _mcq("vocabulary", "You go up and down the ___.", ["stairs", "roof", "village"], "stairs"),
    _mcq("vocabulary", "In a tall building you can take the ___.", ["lift", "basement", "garden"],
         "lift"),
    _mcq("vocabulary", "A small town in the country is a ___.", ["village", "town centre", "lift"],
         "village"),
    {"section": "vocabulary", "format": "gap_bank", "prompt": "Complete with the words in the box.",
     "payload": {"bank": ["upstairs", "downstairs", "inside", "outside", "balcony", "town centre", "roof"],
                 "sentences": [
                     {"text": "The bedrooms are ___. Go up the stairs!", "answer": "upstairs"},
                     {"text": "The kitchen is ___, on the ground floor.", "answer": "downstairs"},
                     {"text": "It's raining. Let's play ___ the house.", "answer": "inside"},
                     {"text": "It's sunny! Let's play ___ in the garden.", "answer": "outside"},
                     {"text": "I can see the street from the ___.", "answer": "balcony"},
                     {"text": "There are lots of shops in the ___.", "answer": "town centre"}]}},
    {"section": "vocabulary", "format": "match", "prompt": "Match each word to its meaning.",
     "payload": {"pairs": [
         {"left": "lift", "right": "takes you to another floor"},
         {"left": "basement", "right": "below the ground floor"},
         {"left": "roof", "right": "the top of a house"},
         {"left": "stairs", "right": "you walk up and down them"}]}},
    _spell("🏠", "roof"),

    # Animals
    _mcq("vocabulary", "🐘 This is an ___.", ["elephant", "giraffe", "hippo"], "elephant"),
    _mcq("vocabulary", "🦒 This is a ___.", ["giraffe", "zebra", "camel"], "giraffe"),
    _mcq("vocabulary", "🐍 This is a ___.", ["snake", "lizard", "crocodile"], "snake"),
    _mcq("vocabulary", "🐋 This is a ___.", ["whale", "shark", "dolphin"], "whale"),
    _mcq("vocabulary", "🐊 This is a ___.", ["crocodile", "snake", "lizard"], "crocodile"),
    {"section": "vocabulary", "format": "match", "prompt": "Match the animals.",
     "payload": {"pairs": [
         {"left": "🦁", "right": "lion"},
         {"left": "🐒", "right": "monkey"},
         {"left": "🦓", "right": "zebra"},
         {"left": "🐻", "right": "bear"},
         {"left": "🐧", "right": "penguin"}]}},
    _mcq("vocabulary", "🐄 This is a ___.", ["cow", "horse", "sheep"], "cow"),
    _mcq("vocabulary", "🐑 This is a ___.", ["sheep", "goat", "cow"], "sheep"),
    _mcq("vocabulary", "🐇 This is a ___.", ["rabbit", "mouse", "cat"], "rabbit"),
    _mcq("vocabulary", "A cow lives on a farm. It's a ___ animal.", ["farm", "wild", "sea"], "farm"),
    _mcq("vocabulary", "A lion lives in Africa. It's a ___ animal.", ["wild", "farm", "pet"], "wild"),
    _mcq("vocabulary", "My dog lives in my house. It's my ___.", ["pet", "farm", "zoo"], "pet"),
    _spell("🦁", "lion"),
    _spell("🐒", "monkey"),
    _spell("🦓", "zebra"),
    _spell("🐍", "snake"),

    # ================================================= 3. GRAMMAR
    # Comparatives
    _mcq("grammar", "old → ___", ["older", "oldest", "more old"], "older"),
    _mcq("grammar", "small → ___", ["smaller", "smallest", "more small"], "smaller"),
    _mcq("grammar", "nice → ___", ["nicer", "niceer", "more nice"], "nicer"),
    _mcq("grammar", "big → ___", ["bigger", "biger", "more big"], "bigger"),
    _mcq("grammar", "new → ___", ["newer", "newest", "more new"], "newer"),
    _mcq("grammar", "An elephant is ___ than a mouse.", ["bigger", "smaller", "biggest"], "bigger"),
    _mcq("grammar", "My grandpa is ___ than my dad.", ["older", "oldest", "newer"], "older"),
    _mcq("grammar", "A cat is ___ than a horse.", ["smaller", "bigger", "smallest"], "smaller"),
    _mcq("grammar", "My phone is ___ than yours. I got it yesterday!", ["newer", "older", "newest"],
         "newer"),
    _mcq("grammar", "Sunny days are ___ than rainy days.", ["nicer", "nice", "nicest"], "nicer"),
    # Superlatives
    _mcq("grammar", "old → the ___", ["oldest", "older", "most old"], "oldest"),
    _mcq("grammar", "young → the ___", ["youngest", "younger", "most young"], "youngest"),
    _mcq("grammar", "short → the ___", ["shortest", "shorter", "most short"], "shortest"),
    _mcq("grammar", "long → the ___", ["longest", "longer", "most long"], "longest"),
    _mcq("grammar", "small → the ___", ["smallest", "smaller", "most small"], "smallest"),
    _mcq("grammar", "big → the ___", ["biggest", "bigest", "most big"], "biggest"),
    _mcq("grammar", "The blue whale is the ___ animal in the world.", ["biggest", "bigger", "smallest"],
         "biggest"),
    _mcq("grammar", "The giraffe has got the ___ neck.", ["longest", "longer", "shortest"], "longest"),
    _mcq("grammar", "The baby is the ___ in my family.", ["youngest", "oldest", "younger"], "youngest"),
    _mcq("grammar", "Grandma is the ___ person in my family.", ["oldest", "older", "youngest"], "oldest"),
    _mcq("grammar", "The mouse is the ___ animal here.", ["smallest", "biggest", "smaller"], "smallest"),
    # Possessive pronouns
    _mcq("grammar", "This is my bag. It's ___.", ["mine", "yours", "hers"], "mine"),
    _mcq("grammar", "This is Tom's bike. It's ___.", ["his", "hers", "mine"], "his"),
    _mcq("grammar", "This is Anna's dog. It's ___.", ["hers", "his", "theirs"], "hers"),
    _mcq("grammar", "This is our house. It's ___.", ["ours", "theirs", "yours"], "ours"),
    _mcq("grammar", "These are their books. They're ___.", ["theirs", "ours", "his"], "theirs"),
    _mcq("grammar", "Is this your pencil? Yes, it's ___.", ["mine", "yours", "his"], "mine"),
    _mcq("grammar", "Here is your coat. It's ___.", ["yours", "mine", "ours"], "yours"),
    # Prepositions
    _mcq("grammar", "The clouds are ___ the house. ☁️🏠", ["above", "below", "opposite"], "above"),
    _mcq("grammar", "The basement is ___ the kitchen.", ["below", "above", "near"], "below"),
    _mcq("grammar", "My school is ___ my house. It's only two minutes!", ["near", "below", "above"],
         "near"),
    _mcq("grammar", "The shop is ___ the park, on the other side of the street.",
         ["opposite", "above", "below"], "opposite"),
    _mcq("grammar", "The fish are ___ the water. 🐟🌊", ["below", "above", "opposite"], "below"),
    _mcq("grammar", "The bird is flying ___ the trees. 🐦🌳", ["above", "below", "near"], "above"),
    {"section": "grammar", "format": "gap_bank", "prompt": "Complete with the words in the box.",
     "payload": {"bank": ["mine", "hers", "older", "biggest", "opposite", "his", "below"],
                 "sentences": [
                     {"text": "This red pencil is ___. It's not yours!", "answer": "mine"},
                     {"text": "That is Mia's coat. It's ___.", "answer": "hers"},
                     {"text": "My brother is 10. I'm 8. He's ___ than me.", "answer": "older"},
                     {"text": "The elephant is the ___ animal in the zoo.", "answer": "biggest"},
                     {"text": "The café is ___ the school.", "answer": "opposite"}]}},

    # ================================================= 4. READING
    {"section": "reading", "format": "reading", "prompt": "Read and answer.",
     "payload": {"passage": "Hi! I'm Lucas. I live in a flat in the town centre. Our flat is on "
                            "the third floor, so we take the lift. My grandparents live in a "
                            "village. Their house is older than our flat, and it's got a big "
                            "basement. Today it's cold and windy, so we're playing inside.",
                 "questions": [
                     {"q": "Where does Lucas live?",
                      "options": ["In the town centre", "In a village", "In a basement"],
                      "answer": "In the town centre"},
                     {"q": "Which floor is his flat on?",
                      "options": ["The third floor", "The first floor", "The second floor"],
                      "answer": "The third floor"},
                     {"q": "What's the weather like today?",
                      "options": ["Cold and windy", "Hot and sunny", "Snowy"],
                      "answer": "Cold and windy"}]}},
    {"section": "reading", "format": "reading", "prompt": "Read and answer.",
     "payload": {"passage": "Welcome to the zoo! The elephant is the biggest animal here. The "
                            "giraffe is the tallest and it has got the longest neck. The mouse "
                            "is the smallest animal. The monkeys are near the lions, and the "
                            "penguins are opposite the snakes.",
                 "questions": [
                     {"q": "Which is the biggest animal in the zoo?",
                      "options": ["The elephant", "The giraffe", "The lion"],
                      "answer": "The elephant"},
                     {"q": "Which animal is the smallest?",
                      "options": ["The mouse", "The monkey", "The penguin"],
                      "answer": "The mouse"},
                     {"q": "Where are the penguins?",
                      "options": ["Opposite the snakes", "Near the lions", "Above the monkeys"],
                      "answer": "Opposite the snakes"}]}},
    {"section": "reading", "format": "reading", "prompt": "Read and answer.",
     "payload": {"passage": "My name is Sofia. I've got two brothers, Leo and Max. Leo is 12 and "
                            "Max is 9. I'm 7, so I'm the youngest. Our house has got two floors. "
                            "My bedroom is upstairs and it's smaller than Leo's. The bike in the "
                            "garden is Max's. It's his. The ball is mine!",
                 "questions": [
                     {"q": "Who is the youngest?",
                      "options": ["Sofia", "Max", "Leo"],
                      "answer": "Sofia"},
                     {"q": "Whose bedroom is bigger?",
                      "options": ["Leo's", "Sofia's", "Max's"],
                      "answer": "Leo's"},
                     {"q": "Whose is the bike?",
                      "options": ["It's Max's", "It's Sofia's", "It's Leo's"],
                      "answer": "It's Max's"}]}},
    {"section": "reading", "format": "reading", "prompt": "Read and answer.",
     "payload": {"passage": "Today the weather is very nice. It's sunny and warm, so we are "
                            "outside in the garden. Yesterday it was cloudy and it was raining "
                            "all day. Tomorrow it's snowing in the mountains! My dog is sleeping "
                            "below the table and a bird is singing above the house.",
                 "questions": [
                     {"q": "What's the weather like today?",
                      "options": ["Sunny and warm", "Cloudy and rainy", "Snowy"],
                      "answer": "Sunny and warm"},
                     {"q": "Where is the dog?",
                      "options": ["Below the table", "Above the house", "On the roof"],
                      "answer": "Below the table"},
                     {"q": "Where is the bird?",
                      "options": ["Above the house", "Below the table", "In the basement"],
                      "answer": "Above the house"}]}},

    # ================================================= 5. WRITING
    _order("The elephant is bigger than the dog"),
    _order("The whale is the biggest animal"),
    _order("My grandpa is the oldest in my family"),
    _order("This book is mine"),
    _order("The park is opposite my house"),
    _order("It is sunny and hot today"),
    _order("My bedroom is upstairs"),
    _order("The snake is the longest animal here"),
    {"section": "writing", "format": "gap_bank", "prompt": "Complete with the words in the box.",
     "payload": {"bank": ["smaller", "youngest", "ours", "near", "raining", "oldest", "snowing"],
                 "sentences": [
                     {"text": "A mouse is ___ than a cat.", "answer": "smaller"},
                     {"text": "My baby sister is the ___ in my family.", "answer": "youngest"},
                     {"text": "This is our car. It's ___.", "answer": "ours"},
                     {"text": "The shop is ___ my house. I can walk there.", "answer": "near"},
                     {"text": "Take an umbrella. It's ___.", "answer": "raining"}]}},
    {"section": "writing", "format": "gap_bank", "prompt": "Complete with the words in the box.",
     "payload": {"bank": ["newer", "theirs", "below", "shortest", "windy", "yours", "above"],
                 "sentences": [
                     {"text": "My bike is ___ than yours. I got it last week.", "answer": "newer"},
                     {"text": "That is Ana and Pedro's house. It's ___.", "answer": "theirs"},
                     {"text": "The basement is ___ the house.", "answer": "below"},
                     {"text": "Tom is the ___ boy in the class.", "answer": "shortest"},
                     {"text": "It's very ___. Hold your kite!", "answer": "windy"}]}},
]

UNITS456 = {
    "title": "Prueba · Units 4, 5 & 6",
    "emoji": "🎯",
    "minutes": 10,
    "sections": SECTIONS,
    "counts": COUNTS,
    "items": ITEMS,
}
