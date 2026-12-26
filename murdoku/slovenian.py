"""The Slovenian for every English text on the page, looked up by the English text."""

SLOVENIAN = {
    # The story
    "Murdoku at Rathochstraße": "Murdoku na Rathochstraße",
    "The Case of the Lifeless Cat": "Primer negibne mačke",
    "The housewarming is in full swing when a scream cuts through the music: "
    "Manouche is lying motionless, and nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with her.": (
        "Vselitvena zabava je na vrhuncu, ko glasbo preseka krik: "
        "Manouche leži negibno in nihče ničesar ne prizna. "
        "Ugotovi, kje je bil kdo v tistem trenutku in kdo je bil z njo sam v sobi."
    ),
    # The rules
    "Place all nine characters on the plan: exactly one in every row and one in every column.": (
        "Postavi vseh devet likov na tloris: v vsaki vrstici in v vsakem stolpcu natanko eden."
    ),
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, toilet, bath).": (
        "Ljudje stojijo na praznih tleh ali sedijo na sedežu (kavč, postelja, jedilni stol, stranišče, kad)."
    ),
    "Cats can be wherever people can, and also on a cat spot (paw mark).": (
        "Mačke so lahko povsod, kjer so lahko ljudje, in tudi na mačjem mestu (odtis tačke)."
    ),
    "Nobody can be on a blocked piece (red no-entry mark).": (
        "Na zaprtem kosu pohištva (rdeč znak prepovedi) ne more biti nihče."
    ),
    "\"Beside\" means on a cell sharing an edge with it, in the same room. North is up.": (
        "»Ob« pomeni na polju, ki ima z njim skupen rob, v isti sobi. Sever je zgoraj."
    ),
    "The culprit is the one character who was alone in a room with Manouche.": (
        "Krivec je edini lik, ki je bil z Manouche sam v sobi."
    ),
    # The statements
    "Alex was in a room with a sideboard, further north than Urška.": (
        "Alex je bil v sobi s komodo, severneje od Urške."
    ),
    "Urška was in a room with a sideboard.": "Urška je bila v sobi s komodo.",
    "Berlioz was beside the bookshelf, further south than Mina.": (
        "Berlioz je bil ob knjižni polici, južneje od Mine."
    ),
    "Mathias was in the room with the Lego.": "Mathias je bil v sobi z lego kockami.",
    "Sarah was sitting on a dining chair.": "Sarah je sedela na jedilnem stolu.",
    "Simon was beside a wardrobe.": "Simon je bil ob omari.",
    "Mina was in a room with a cat.": "Mina je bila v sobi z mačko.",
    "Ole was sitting on a toilet.": "Ole je sedel na stranišču.",
    "{name} was found motionless. No statement.": "{name} leži negibno. Brez izjave.",
    # The reveal, in the present tense so that it fits whoever the culprit turns out to be
    "Manouche was {where}, and the only other one in the room was {culprit}. "
    "But nobody was murdered. {culprit} had been slipping her smoked salmon, slice after "
    "slice, to keep her paws off the Lego, until the entire plate was gone. "
    "Manouche is not dead. She is in a food coma, and an hour later she woke up and asked for more. "
    "{hosts} were in the {hosts_room} the whole time. Giggling around, noticing nothing.": (
        "Manouche leži {where}, z njo v sobi pa je samo {culprit}. "
        "A umora ni. {culprit} ji rezino za rezino podtika dimljenega lososa, "
        "da bi njene tačke ostale stran od lego kock, dokler krožnik ni prazen. "
        "Manouche ni mrtva. Je v prehranski komi, čez eno uro se zbudi in zahteva še. "
        "{hosts} sta ves čas {hosts_room}. Hihitata se in ne opazita ničesar."
    ),
    # The page
    "WHO\nDID IT?!": "KDO JE\nBIL?!",
    "Case closed!": "Primer rešen!",
    "NOT A\nMURDER!": "NI BIL\nUMOR!",
    "The rules": "Pravila",
    "Notes": "Zapiski",
    "Check": "Preveri",
    "Start over": "Začni znova",
    "Play again": "Igraj znova",
    "Seats: people and cats": "Sedeži: ljudje in mačke",
    "Cat spot: cats only": "Mačje mesto: samo mačke",
    "Blocked: nobody": "Zaprto: nihče",
    "N": "S",
    # The rooms
    "Study": "Kabinet",
    "Bedroom": "Spalnica",
    "Corridor": "Hodnik",
    "Bathroom": "Kopalnica",
    "Kitchen": "Kuhinja",
    "Hallway": "Predsoba",
    "Guest WC & cloakroom": "WC in garderoba",
    "Office": "Pisarna",
    "Living room": "Dnevna soba",
    # The furniture
    "Lego": "Lego",
    "Wardrobe": "Omara",
    "Desk": "Pisalna miza",
    "Chest of drawers": "Predalnik",
    "Bed": "Postelja",
    "Toilet": "Stranišče",
    "Bath": "Kad",
    "Kitchen counter": "Kuhinjski pult",
    "Sideboard": "Komoda",
    "Dining chair": "Jedilni stol",
    "Dining table": "Jedilna miza",
    "Fireplace": "Kamin",
    "Standing desk": "Stoječa miza",
    "TV": "TV",
    "Coffee table": "Klubska mizica",
    "Sofa": "Kavč",
    "Bookshelf": "Knjižna polica",
    "Cat tree": "Mačje drevo",
}

AND = "in"
ON_THE_FLOOR = "na tleh"

# Slovenian declines its nouns, so "in the kitchen" and "on the sofa" are spelled out.
IN_ROOM = {
    "Study": "v kabinetu",
    "Bedroom": "v spalnici",
    "Corridor": "na hodniku",
    "Bathroom": "v kopalnici",
    "Kitchen": "v kuhinji",
    "Hallway": "v predsobi",
    "Guest WC & cloakroom": "v WC-ju z garderobo",
    "Office": "v pisarni",
    "Living room": "v dnevni sobi",
}

ON_FURNITURE = {
    "Desk": "na pisalni mizi",
    "Chest of drawers": "na predalniku",
    "Bed": "na postelji",
    "Toilet": "na stranišču",
    "Bath": "v kadi",
    "Sideboard": "na komodi",
    "Dining chair": "na jedilnem stolu",
    "Dining table": "na jedilni mizi",
    "Standing desk": "na stoječi mizi",
    "Coffee table": "na klubski mizici",
    "Sofa": "na kavču",
    "Bookshelf": "na knjižni polici",
    "Cat tree": "na mačjem drevesu",
}
