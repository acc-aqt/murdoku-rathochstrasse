"""The German for every English text on the page, looked up by the English text."""

GERMAN = {
    # The story
    "Murdoku at Rathochstraße": "Murdoku in der Rathochstraße",
    "The Case of the Lifeless Cat": "Der Fall der leblosen Katze",
    "The housewarming is in full swing when a scream cuts through the music: "
    "Manouche is lying motionless, and nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with her.": (
        "Die Einweihungsparty ist in vollem Gange, als ein Schrei die Musik durchschneidet: "
        "Manouche liegt regungslos da, und niemand gibt etwas zu. "
        "Finde heraus, wo alle in diesem Moment waren und wer mit ihr allein in einem Raum war."
    ),
    # The rules
    "Place all nine characters on the plan: exactly one in every row and one in every column.": (
        "Setze alle neun Figuren auf den Plan: genau eine in jede Zeile und eine in jede Spalte."
    ),
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, toilet, bath).": (
        "Menschen stehen auf freiem Boden oder sitzen auf einem Sitzplatz "
        "(Sofa, Bett, Esszimmerstuhl, Toilette, Badewanne)."
    ),
    "Cats can be wherever people can, and also on a cat spot (paw mark).": (
        "Katzen können überall sein, wo Menschen sein können, und außerdem auf einem Katzenplatz (Pfotenabdruck)."
    ),
    "Nobody can be on a blocked piece (red no-entry mark).": (
        "Auf einem gesperrten Möbelstück (rotes Verbotszeichen) kann niemand sein."
    ),
    "\"Beside\" means on a cell sharing an edge with it, in the same room. North is up.": (
        "„Neben“ heißt: auf einem Feld, das eine Kante mit ihm teilt, im selben Raum. Norden ist oben."
    ),
    "The culprit is the one character who was alone in a room with Manouche.": (
        "Schuldig ist die eine Figur, die mit Manouche allein in einem Raum war."
    ),
    # The statements
    "Alex was in a room with a sideboard, further north than Urška.": (
        "Alex war in einem Raum mit einem Sideboard, weiter nördlich als Urška."
    ),
    "Urška was in a room with a sideboard.": "Urška war in einem Raum mit einem Sideboard.",
    "Berlioz was beside the bookshelf, further south than Brin.": (
        "Berlioz war neben dem Bücherregal, weiter südlich als Brin."
    ),
    "Mathias was in the room with the Lego.": "Mathias war im Raum mit dem Lego.",
    "Sarah was sitting on a dining chair.": "Sarah saß auf einem Esszimmerstuhl.",
    "Žana was beside a wardrobe.": "Žana war neben einem Kleiderschrank.",
    "Brin was in a room with a cat.": "Brin war in einem Raum mit einer Katze.",
    "Ole was sitting on a toilet.": "Ole saß auf einer Toilette.",
    "{name} was found motionless. No statement.": "{name} wurde regungslos aufgefunden. Keine Aussage.",
    # The reveal, worded so that nothing depends on whether the culprit is a he or a she
    "Manouche was {where}, and the only other one in the room was {culprit}. "
    "But nobody was murdered. {culprit} had been slipping her smoked salmon, slice after "
    "slice, to keep her paws off the Lego, until the entire plate was gone. "
    "Manouche is not dead. She is in a food coma, and an hour later she woke up and asked for more. "
    "{hosts} were in the {hosts_room} the whole time. Giggling around, noticing nothing.": (
        "Manouche lag {where}, und außer ihr war nur {culprit} im Raum. "
        "Aber ermordet wurde niemand. {culprit} hatte ihr Räucherlachs zugesteckt, Scheibe um "
        "Scheibe, damit sie die Pfoten vom Lego lässt, bis der ganze Teller leer war. "
        "Manouche ist nicht tot. Sie lag nur im Fresskoma, wachte eine Stunde später auf und verlangte Nachschub. "
        "{hosts} waren die ganze Zeit {hosts_room}. Kicherten herum und merkten nichts."
    ),
    # The case of the petrified tomcat
    "The Case of the Petrified Tomcat": "Der Fall des versteinerten Katers",
    "It is New Year's Eve. At the stroke of midnight the fireworks go off, half the party is "
    "out on the terrace, and Berlioz is found lying stiff as a board. Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with him.": (
        "Es ist Silvester. Punkt Mitternacht geht das Feuerwerk los, die halbe Party steht "
        "draußen auf der Terrasse, und Berlioz liegt da, steif wie ein Brett. Niemand gibt etwas zu. "
        "Finde heraus, wo alle in diesem Moment waren und wer mit ihm allein in einem Raum war."
    ),
    "Place all eleven characters on the plan: exactly one in every row and one in every column.": (
        "Setze alle elf Figuren auf den Plan: genau eine in jede Zeile und eine in jede Spalte."
    ),
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, garden chair, toilet, bath).": (
        "Menschen stehen auf freiem Boden oder sitzen auf einem Sitzplatz "
        "(Sofa, Bett, Esszimmerstuhl, Gartenstuhl, Toilette, Badewanne)."
    ),
    "The terrace is one single room, all the way around the flat.": (
        "Die Terrasse ist ein einziger Raum, einmal rund um die Wohnung."
    ),
    "The culprit is the one character who was alone in a room with Berlioz.": (
        "Schuldig ist die eine Figur, die mit Berlioz allein in einem Raum war."
    ),
    "Alex was out on the terrace, further east than Urška.": (
        "Alex war draußen auf der Terrasse, weiter östlich als Urška."
    ),
    "Urška was out on the terrace.": "Urška war draußen auf der Terrasse.",
    "Manouche was on the cat tree or on a sideboard.": "Manouche war auf dem Kratzbaum oder auf einem Sideboard.",
    "Mathias was in the room with the bed, further east than Mina.": (
        "Mathias war im Raum mit dem Bett, weiter östlich als Mina."
    ),
    "Žana was beside a wardrobe, further north than Ole.": (
        "Žana war neben einem Kleiderschrank, weiter nördlich als Ole."
    ),
    "Sarah was sitting on a garden chair.": "Sarah saß auf einem Gartenstuhl.",
    "Brin was further west than everybody else.": "Brin war weiter westlich als alle anderen.",
    "Ole was sitting on a toilet, further south than Mina.": "Ole saß auf einer Toilette, weiter südlich als Mina.",
    "Mina was not on the terrace but alone in her room, further east than Berlioz.": (
        "Mina war nicht auf der Terrasse, sondern allein in ihrem Raum, weiter östlich als Berlioz."
    ),
    "Simon was beside the bookshelf.": "Simon war neben dem Bücherregal.",
    "Berlioz was {where}, and the only other one in the room was {culprit}. "
    "But nobody harmed him. At the stroke of midnight {culprit} popped the champagne cork just "
    "a few steps from him, and Berlioz, scared stiff, played dead until the last rocket had fizzled out. "
    "Then he got up, yawned, and walked off as if nothing had happened. "
    "{hosts} were out on the terrace the whole time, kissing the new year in and noticing nothing.": (
        "Berlioz lag {where}, und außer ihm war nur {culprit} im Raum. "
        "Aber niemand hat ihm etwas getan. Punkt Mitternacht ließ {culprit} nur ein paar Schritte "
        "neben ihm den Sektkorken knallen, und Berlioz stellte sich vor Schreck tot, bis die letzte Rakete verglüht war. "
        "Dann stand er auf, gähnte und spazierte davon, als wäre nichts gewesen. "
        "{hosts} waren die ganze Zeit draußen auf der Terrasse, küssten das neue Jahr herbei und merkten nichts."
    ),
    # The case of the horizontal host
    "The Case of the Horizontal Host": "Der Fall des waagerechten Gastgebers",
    "It is the hottest Saturday of the summer and the barbecue is in full swing. "
    "The grill is smoking, the drinks are on ice, and Alex is found lying motionless. "
    "Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with him.": (
        "Es ist der heißeste Samstag des Sommers, und die Grillparty ist in vollem Gange. "
        "Der Grill qualmt, die Getränke liegen auf Eis, und Alex liegt regungslos da. "
        "Niemand gibt etwas zu. "
        "Finde heraus, wo alle in diesem Moment waren und wer mit ihm allein in einem Raum war."
    ),
    "People stand on empty floor or sit on a seat "
    "(sofa, bed, dining chair, garden chair, sun lounger, toilet, bath).": (
        "Menschen stehen auf freiem Boden oder sitzen auf einem Sitzplatz "
        "(Sofa, Bett, Esszimmerstuhl, Gartenstuhl, Sonnenliege, Toilette, Badewanne)."
    ),
    "\"Diagonally next to\" means on a cell touching it at a corner, even through a wall.": (
        "„Schräg neben“ heißt: auf einem Feld, das es an einer Ecke berührt, auch durch eine Wand hindurch."
    ),
    "\"People\" never includes the cats.": "Mit „Menschen“ sind nie die Katzen gemeint.",
    "The culprit is the one character who was alone in a room with Alex.": (
        "Schuldig ist die eine Figur, die mit Alex allein in einem Raum war."
    ),
    "Urška was in the kitchen, exactly three columns west of Sarah.": (
        "Urška war in der Küche, genau drei Spalten westlich von Sarah."
    ),
    "Berlioz was out on the terrace, exactly two columns west of Mathias.": (
        "Berlioz war draußen auf der Terrasse, genau zwei Spalten westlich von Mathias."
    ),
    "Manouche was diagonally next to Sarah.": "Manouche war schräg neben Sarah.",
    "Mathias was beside the grill.": "Mathias war neben dem Grill.",
    "Sarah was lying on a sun lounger.": "Sarah lag auf einer Sonnenliege.",
    "Žana was alone in her room, with not even a cat, in the row directly south of Urška.": (
        "Žana war allein in ihrem Raum, ohne auch nur eine Katze, in der Zeile direkt südlich von Urška."
    ),
    "Brin was one of exactly three people out on the terrace.": (
        "Brin war einer von genau drei Menschen draußen auf der Terrasse."
    ),
    "Ole was in a room with a wardrobe, further north than Mina.": (
        "Ole war in einem Raum mit einem Kleiderschrank, weiter nördlich als Mina."
    ),
    "Mina was exactly two columns east of Ole.": "Mina war genau zwei Spalten östlich von Ole.",
    "Simon was exactly two columns east of Alex.": "Simon war genau zwei Spalten östlich von Alex.",
    "Alex was {where}, and the only other one in the room was {culprit}. "
    "But nobody laid a finger on him. {culprit} had cornered him with the holiday photos, "
    "all four hundred of them, one by one, and somewhere around the third sunset Alex fell asleep "
    "mid-sentence in the afternoon heat. He woke up the moment the sausages were done. "
    "Urška saw it all from the kitchen and, for once, noticed everything. She let him sleep.": (
        "Alex lag {where}, und außer ihm war nur {culprit} im Raum. "
        "Aber niemand hat ihm ein Haar gekrümmt. {culprit} hatte ihn mit den Urlaubsfotos in die Enge getrieben, "
        "allen vierhundert, eins nach dem anderen, und irgendwo beim dritten Sonnenuntergang schlief Alex "
        "in der Nachmittagshitze mitten im Satz ein. Er wachte genau in dem Moment auf, als die Würstchen fertig waren. "
        "Urška sah alles von der Küche aus und bekam ausnahmsweise alles mit. Sie ließ ihn schlafen."
    ),
    # The case of the silent spritz
    "The Case of the Silent Spritz": "Der Fall des stillen Spritz",
    "Franzi and Steffi are visiting, and the first round of Aperol spritz is already on the table. "
    "Then somebody notices that Urška has not said a word for a suspiciously long time: she is lying "
    "motionless. Nobody admits to anything. Work out where everyone was at that moment, and who was "
    "alone in a room with her.": (
        "Franzi und Steffi sind zu Besuch, und die erste Runde Aperol Spritz steht schon auf dem Tisch. "
        "Dann fällt jemandem auf, dass Urška verdächtig lange kein Wort gesagt hat: Sie liegt regungslos "
        "da. Niemand gibt etwas zu. Finde heraus, wo alle in diesem Moment waren und wer mit ihr allein "
        "in einem Raum war."
    ),
    "Place all thirteen characters on the plan: exactly one in every column and at most one in every "
    "row. Two rows stay empty.": (
        "Setze alle dreizehn Figuren auf den Plan: genau eine in jede Spalte und höchstens eine in jede "
        "Zeile. Zwei Zeilen bleiben leer."
    ),
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, garden chair, sun "
    "lounger, toilet, shower).": (
        "Menschen stehen auf freiem Boden oder sitzen auf einem Sitzplatz (Sofa, Bett, Esszimmerstuhl, "
        "Gartenstuhl, Sonnenliege, Toilette, Dusche)."
    ),
    "The culprit is the one character who was alone in a room with Urška.": (
        "Schuldig ist die eine Figur, die mit Urška allein in einem Raum war."
    ),
    "Alex was beside the drinks cooler, exactly one column west of Urška.": (
        "Alex war neben der Kühlbox, genau eine Spalte westlich von Urška."
    ),
    "Berlioz was on the coat rack or on a sideboard.": (
        "Berlioz war auf der Garderobe oder auf einem Sideboard."
    ),
    "Manouche was on the desk or on the standing desk.": (
        "Manouche war auf dem Schreibtisch oder auf dem Stehschreibtisch."
    ),
    "Mathias was in the kitchen.": "Mathias war in der Küche.",
    "Sarah was in the bathroom, further east than Mathias.": "Sarah war im Bad, weiter östlich als Mathias.",
    "Žana was in a room with a wardrobe, exactly two rows south of Berlioz.": (
        "Žana war in einem Raum mit einem Kleiderschrank, genau zwei Zeilen südlich von Berlioz."
    ),
    "Brin was alone in his room, with not even a cat, exactly one column east of Ole.": (
        "Brin war allein in seinem Raum, ohne auch nur eine Katze, genau eine Spalte östlich von Ole."
    ),
    "Ole was out on the terrace, in the row directly north of Manouche.": (
        "Ole war draußen auf der Terrasse, in der Zeile direkt nördlich von Manouche."
    ),
    "Mina was one of exactly five people out on the terrace, further north than Sarah.": (
        "Mina war eine von genau fünf Menschen draußen auf der Terrasse, weiter nördlich als Sarah."
    ),
    "Simon was further east than everybody else, and further north than Mathias.": (
        "Simon war weiter östlich als alle anderen und weiter nördlich als Mathias."
    ),
    "Franzi was lying on a sun lounger.": "Franzi lag auf einer Sonnenliege.",
    "Steffi was exactly three rows north and two columns east of Urška.": (
        "Steffi war genau drei Zeilen nördlich und zwei Spalten östlich von Urška."
    ),
    "Urška was {where}, and the only other one in the room was {culprit}. But nobody harmed her. The "
    "two had made a bet: whoever speaks first mixes the next round of spritz. Urška lay down, shut "
    "her eyes and did not move a muscle, so as not to laugh. {culprit} cracked first, burst out "
    "laughing, and went off to mix the next round. Alex noticed nothing. He was out at the drinks "
    "cooler, looking for the ice.": (
        "Urška lag {where}, und außer ihr war nur {culprit} im Raum. Aber niemand hat ihr etwas getan. "
        "Die beiden hatten gewettet: Wer zuerst etwas sagt, mixt die nächste Runde Spritz. Urška legte "
        "sich hin, schloss die Augen und rührte sich nicht, um nicht lachen zu müssen. {culprit} hielt es "
        "als Erste nicht mehr aus, prustete los und ging die nächste Runde mixen. Alex merkte nichts. Er "
        "war draußen an der Kühlbox und suchte das Eis."
    ),
    # The case of the false coffee
    "The Case of the False Coffee": "Der Fall des falschen Kaffees",
    "It is coffee and cake at Rathochstraße, and the espresso machine has been hissing all afternoon. "
    "Caro, who never says no to a coffee, has only just emptied her cup when she is found lying motionless. "
    "Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with her.": (
        "In der Rathochstraße gibt es Kaffee und Kuchen, und die Siebträgermaschine zischt schon den ganzen Nachmittag. "
        "Caro, die zu einem Kaffee nie Nein sagt, hat ihre Tasse gerade erst geleert, da liegt sie regungslos da. "
        "Niemand gibt etwas zu. "
        "Finde heraus, wo alle in diesem Moment waren und wer mit ihr allein in einem Raum war."
    ),
    "The culprit is the one character who was alone in a room with Caro.": (
        "Schuldig ist die eine Figur, die mit Caro allein in einem Raum war."
    ),
    "Alex was beside the fireplace, exactly three rows north of Caro.": (
        "Alex war neben dem Kamin, genau drei Zeilen nördlich von Caro."
    ),
    "Urška was in the row directly south of Steffi.": (
        "Urška war in der Zeile direkt südlich von Steffi."
    ),
    "Berlioz was on a garden table.": (
        "Berlioz war auf einem Gartentisch."
    ),
    "Mathias was sitting on a toilet, exactly one column west of Caro.": (
        "Mathias saß auf einer Toilette, genau eine Spalte westlich von Caro."
    ),
    "Sarah was in the row directly north of Mathias, exactly two columns west of him.": (
        "Sarah war in der Zeile direkt nördlich von Mathias, genau zwei Spalten westlich von ihm."
    ),
    "Žana was not in a room with Ole.": (
        "Žana war nicht in einem Raum mit Ole."
    ),
    "Brin was alone in his room, with not even a cat, in the row directly south of Alex.": (
        "Brin war allein in seinem Raum, ohne auch nur eine Katze, in der Zeile direkt südlich von Alex."
    ),
    "Ole was exactly two rows south of Franzi.": (
        "Ole war genau zwei Zeilen südlich von Franzi."
    ),
    "Mina was in the row directly south of Franzi.": (
        "Mina war in der Zeile direkt südlich von Franzi."
    ),
    "Franzi was beside the parasol.": (
        "Franzi war neben dem Sonnenschirm."
    ),
    "Steffi was exactly three columns east of Urška.": (
        "Steffi war genau drei Spalten östlich von Urška."
    ),
    "Caro was {where}, and the only other one in the room was {culprit}. "
    "But nobody harmed her. {culprit} had pulled her a double espresso at the portafilter machine "
    "and reached for the wrong tin: decaf. Caro, who runs on coffee, drank it, waited for a kick "
    "that never came, and dozed off in the middle of a sentence. "
    "An hour later she woke up and asked for a real one. "
    "Urška had seen the tin from the kitchen and, for once, said nothing.": (
        "Caro lag {where}, und außer ihr war nur {culprit} im Raum. "
        "Aber niemand hat ihr etwas getan. {culprit} hatte ihr an der Siebträgermaschine einen doppelten Espresso gezogen "
        "und dabei zur falschen Dose gegriffen: entkoffeiniert. Caro, die ohne Kaffee nicht läuft, trank ihn, wartete auf einen Kick, "
        "der nie kam, und nickte mitten im Satz ein. "
        "Eine Stunde später wachte sie auf und verlangte einen richtigen. "
        "Urška hatte die Dose von der Küche aus gesehen und ausnahmsweise nichts gesagt."
    ),
    # The case of the vanished sausage
    "The Case of the Vanished Sausage": "Der Fall der verschwundenen Wurst",
    "Berlioz was saving a sausage for after his nap. Now his bowl is empty, "
    "and Berlioz is still snoring. Nobody admits to anything. "
    "Work out where everyone was, and who was alone in a room with him.": (
        "Berlioz hatte sich eine Wurst für nach dem Nickerchen aufgehoben. Jetzt ist sein Napf leer, "
        "und Berlioz schnarcht immer noch. Niemand gibt etwas zu. "
        "Finde heraus, wo alle waren und wer mit ihm allein in einem Raum war."
    ),
    "Place all six characters on the plan: exactly one in every row and one in every column.": (
        "Setze alle sechs Figuren auf den Plan: genau eine in jede Zeile und eine in jede Spalte."
    ),
    "Everyone stands on empty floor or sits on a seat (sofa, dining chair, toilet, bath).": (
        "Alle stehen auf freiem Boden oder sitzen auf einem Sitzplatz (Sofa, Esszimmerstuhl, Toilette, Badewanne)."
    ),
    "Žana was sitting on a dining chair.": "Žana saß auf einem Esszimmerstuhl.",
    "Brin was beside the kitchen counter.": "Brin war neben der Küchenzeile.",
    "Berlioz was napping on the sofa.": "Berlioz döste auf dem Sofa.",
    "Manouche was beside the bookshelf.": "Manouche war neben dem Bücherregal.",
    "Alex was sitting on the toilet.": "Alex saß auf der Toilette.",
    "Urška was in the hallway.": "Urška war in der Diele.",
    "Berlioz was {where}, and the only other one in the room was {culprit}. "
    "But {culprit} never touched the sausage. Berlioz ate it himself, just before his nap, "
    "and slept so well that he forgot all about it. When he woke up, he looked into the empty bowl "
    "and glared at everybody. Žana and Brin had it worked out long before the grown-ups.": (
        "Berlioz lag {where}, und außer ihm war nur {culprit} im Raum. "
        "Aber {culprit} hat die Wurst nie angerührt. Berlioz hatte sie selbst gefressen, kurz vor seinem Nickerchen, "
        "und so gut geschlafen, dass er es völlig vergessen hatte. Als er aufwachte, schaute er in den leeren Napf "
        "und funkelte alle böse an. Žana und Brin hatten das längst durchschaut, lange vor den Erwachsenen."
    ),
    "NOT A\nTHEFT!": "KEIN\nKLAU!",
    "Warm-up": "Zum Aufwärmen",
    # The page
    "WHO\nDID IT?!": "WER\nWAR'S?!",
    "Case closed!": "Fall gelöst!",
    "Case {number}": "Fall {number}",
    "NOT A\nMURDER!": "KEIN\nMORD!",
    "The rules": "Die Regeln",
    "Notes": "Notizen",
    "Check": "Prüfen",
    "Start over": "Neu anfangen",
    "Play again": "Noch mal spielen",
    "Seats: people and cats": "Sitzplätze: Menschen und Katzen",
    "Cat spot: cats only": "Katzenplatz: nur Katzen",
    "Blocked: nobody": "Gesperrt: niemand",
    "N": "N",
    # The rooms
    "Study": "Arbeitszimmer",
    "Bedroom": "Schlafzimmer",
    "Corridor": "Flur",
    "Bathroom": "Bad",
    "Kitchen": "Küche",
    "Hallway": "Diele",
    "Guest WC & cloakroom": "Gäste-WC & Garderobe",
    "Guest WC": "Gäste-WC",
    "Storage room": "Abstellraum",
    "Office": "Büro",
    "Living room": "Wohnzimmer",
    "Terrace": "Terrasse",
    # The furniture
    "Lego": "Lego",
    "Wardrobe": "Kleiderschrank",
    "Desk": "Schreibtisch",
    "Chest of drawers": "Kommode",
    "Bed": "Bett",
    "Toilet": "Toilette",
    "Bath": "Badewanne",
    "Shower": "Dusche",
    "Coat rack": "Garderobe",
    "Glass cabinet": "Vitrine",
    "Kitchen counter": "Küchenzeile",
    "Sideboard": "Sideboard",
    "Dining chair": "Esszimmerstuhl",
    "Dining table": "Esstisch",
    "Fireplace": "Kamin",
    "Standing desk": "Stehschreibtisch",
    "TV": "Fernseher",
    "Coffee table": "Couchtisch",
    "Sofa": "Sofa",
    "Bookshelf": "Bücherregal",
    "Cat tree": "Kratzbaum",
    "Garden chair": "Gartenstuhl",
    "Garden table": "Gartentisch",
    "Plant": "Pflanze",
    "Sun lounger": "Sonnenliege",
    "Parasol": "Sonnenschirm",
    "Drinks cooler": "Kühlbox",
    "Grill": "Grill",
    # What the game says while it is played
    "Pick a character above, then click a square. Turn on Notes to mark every square a character could be on.": (
        "Wähle oben eine Figur, dann klicke auf ein Feld. Schalte Notizen ein und markiere jedes Feld, auf dem eine Figur sein könnte."
    ),
    "Nobody can be there.": "Dort kann niemand sein.",
    "Only a cat fits there.": "Dort passt nur eine Katze hin.",
    "Keep clicking: mark every square {name} could be on.": (
        "Klick weiter: Markiere jedes Feld, auf dem {name} sein könnte."
    ),
    "Everyone is on the plan. Press Check!": "Alle sind auf dem Plan. Drück auf Prüfen!",
    "{count} of {total} placed.": "{count} von {total} gesetzt.",
    "Picked up {name}. Click a square to put {name} down.": (
        "{name} ist wieder in der Hand. Klicke auf ein Feld für den neuen Platz."
    ),
    "Everyone is where they really were, so it was {name}! Case closed. Read on below.": (
        "Alle sind dort, wo sie wirklich waren, also war es {name}! Fall gelöst. Lies unten weiter."
    ),
    "Where was {name}? Click a square.": "Wo war {name}? Klicke auf ein Feld.",
    "Where could {name} be? Click every possible square.": (
        "Wo könnte {name} sein? Klicke auf jedes mögliche Feld."
    ),
    "Notes on: pick a character, then click every square they could be on.": (
        "Notizen an: Wähle eine Figur, dann klicke auf jedes Feld, auf dem sie sein könnte."
    ),
    "{count} of {total} placed. Put everyone on the plan first.": (
        "{count} von {total} gesetzt. Setze erst alle auf den Plan."
    ),
    "Some characters share a row or a column. Look for the red rings.": (
        "Einige Figuren teilen sich eine Zeile oder eine Spalte. Achte auf die roten Ringe."
    ),
    "Not quite: a statement does not hold yet, or nobody was alone in a room with {victim}.": (
        "Noch nicht ganz: Eine Aussage stimmt noch nicht, oder niemand war mit {victim} allein in einem Raum."
    ),
    "Clear the whole plan and start over?": "Den ganzen Plan leeren und neu anfangen?",
    "Case closed. Scroll down for the solution.": "Fall gelöst. Die Lösung steht weiter unten.",
}

AND = "und"
ON_THE_FLOOR = "auf dem Boden"

# German puts an article and a case on its nouns, so "in the kitchen" and "on the sofa" are spelled out.
IN_ROOM = {
    "Study": "im Arbeitszimmer",
    "Bedroom": "im Schlafzimmer",
    "Corridor": "im Flur",
    "Bathroom": "im Bad",
    "Kitchen": "in der Küche",
    "Hallway": "in der Diele",
    "Guest WC & cloakroom": "im Gäste-WC mit Garderobe",
    "Guest WC": "im Gäste-WC",
    "Storage room": "im Abstellraum",
    "Office": "im Büro",
    "Living room": "im Wohnzimmer",
    "Terrace": "auf der Terrasse",
}

ON_FURNITURE = {
    "Desk": "auf dem Schreibtisch",
    "Chest of drawers": "auf der Kommode",
    "Bed": "auf dem Bett",
    "Toilet": "auf der Toilette",
    "Bath": "in der Badewanne",
    "Shower": "unter der Dusche",
    "Coat rack": "auf der Garderobe",
    "Sideboard": "auf dem Sideboard",
    "Dining chair": "auf dem Esszimmerstuhl",
    "Dining table": "auf dem Esstisch",
    "Standing desk": "auf dem Stehschreibtisch",
    "Coffee table": "auf dem Couchtisch",
    "Sofa": "auf dem Sofa",
    "Bookshelf": "auf dem Bücherregal",
    "Cat tree": "auf dem Kratzbaum",
    "Garden chair": "auf dem Gartenstuhl",
    "Garden table": "auf dem Gartentisch",
    "Sun lounger": "auf der Sonnenliege",
    "Drinks cooler": "auf der Kühlbox",
}


def where(spot, room):
    """Where someone lay in a room: on a piece of furniture, or on the floor when spot is None."""
    return f"{ON_FURNITURE[spot] if spot else ON_THE_FLOOR} {IN_ROOM[room]}"


def hosts_room(room):
    return IN_ROOM[room]
