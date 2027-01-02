"""The languages the page speaks, in the order the switcher offers them. Every text is written in English."""

from murdoku import english, german, slovenian

LANGUAGE_NAMES = {"en": "English", "de": "Deutsch", "sl": "Slovenščina"}
TRANSLATIONS = {"de": german.GERMAN, "sl": slovenian.SLOVENIAN}
PHRASES = {"en": english, "de": german, "sl": slovenian}

# What the game says while it is played, by the key the script asks for. The script fills in the {placeholders}.
MESSAGES = {
    "welcome": (
        "Pick a character above, then click a square. Turn on Notes to mark every square a character could be on."
    ),
    "blocked": "Nobody can be there.",
    "catsOnly": "Only a cat fits there.",
    "keepNoting": "Keep clicking: mark every square {name} could be on.",
    "allPlaced": "Everyone is on the plan. Press Check!",
    "placedCount": "{count} of {total} placed.",
    "pickedUp": "Picked up {name}. Click a square to put {name} down.",
    "solved": "Everyone is where they really were, so it was {name}! Case closed. Read on below.",
    "wherePlace": "Where was {name}? Click a square.",
    "whereNote": "Where could {name} be? Click every possible square.",
    "notesOn": "Notes on: pick a character, then click every square they could be on.",
    "placeFirst": "{count} of {total} placed. Put everyone on the plan first.",
    "clash": "Some characters share a row or a column. Look for the red rings.",
    "notQuite": "Not quite: a statement does not hold yet, or nobody was alone in a room with {victim}.",
    "confirmClear": "Clear the whole plan and start over?",
    "closed": "Case closed. Scroll down for the solution.",
}


def in_every_language(english, **values):
    """An English text and its translations by language code, with any {placeholders} filled in."""
    texts = {"en": english} | {language: texts[english] for language, texts in TRANSLATIONS.items()}
    return {language: text.format(**values) if values else text for language, text in texts.items()}


def messages_in_every_language():
    """The game's messages by language code and then by key, their {placeholders} left for the script."""
    told = {key: in_every_language(english) for key, english in MESSAGES.items()}
    return {language: {key: texts[language] for key, texts in told.items()} for language in LANGUAGE_NAMES}


def reveal_in_every_language(reveal, spot, room, culprit, hosts, hosts_room):
    """A case's reveal by language code, saying where the victim lay: on spot, or on the floor when it is None."""
    texts = in_every_language(reveal)
    return {
        language: texts[language].format(
            where=phrases.where(spot, room),
            culprit=culprit,
            hosts=f" {phrases.AND} ".join(hosts),
            hosts_room=phrases.hosts_room(hosts_room),
        )
        for language, phrases in PHRASES.items()
    }
