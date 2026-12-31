"""The languages the page speaks, in the order the switcher offers them. Every text is written in English."""

from murdoku import german, slovenian

LANGUAGE_NAMES = {"en": "English", "de": "Deutsch", "sl": "Slovenščina"}
TRANSLATIONS = {"de": german.GERMAN, "sl": slovenian.SLOVENIAN}
PHRASES = {"de": german, "sl": slovenian}


def in_every_language(english, **values):
    """An English text and its translations by language code, with any {placeholders} filled in."""
    texts = {"en": english} | {language: texts[english] for language, texts in TRANSLATIONS.items()}
    return {language: text.format(**values) if values else text for language, text in texts.items()}
