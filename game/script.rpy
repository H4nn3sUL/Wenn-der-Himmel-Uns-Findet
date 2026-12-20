label start:
    $ affection_hana = 0
    $ affection_miki = 0
    $ affection_sumi = 0
    $ chosen_route = ""
    scene bg classroom with fade
    play music "audio/bgm/PerituneMaterial_Breeze_loop.ogg" fadein 1.5
    play sound "audio/sfx/daily/door_chime1.mp3"
    $ quick_menu = True

    "Shiomi, Kanagawa. Der Aprilwind roch nach Salz und den ersten Kirschblüten."
    "Ich war seit drei Jahren nicht mehr auf dem Dach der alten Sternwarte gewesen. Seit dem Tag, an dem meine Mutter nicht mehr nach Hause kam."
    "Nun stand ich wieder vor dem Schaukasten des Astronomieclubs. Ein vergilbter Zettel klebte dahinter: {i}Letzte Sitzung vor der Schließung.{/i}"
    n "Wenn ich sie nicht rette, wird das Observatorium im Sommer abgerissen."
    "Ein Windstoß löste den Zettel. Eine Hand fing ihn, ehe er den Flur entlangsegeln konnte."
    show hana neutral at heroine_hana
    a "Du bist Naoto, oder? Der, der jeden Abend hier vorbeigeht und so tut, als würde er den Aushang nicht lesen."
    n "Ich lese ihn nicht. Ich kenne ihn auswendig."
    show hana happy
    a "Dann sind wir schon zwei. Hana Fujimori. Ich bin neu im Astronomieclub. Und ich finde, ein Ort mit so vielen Sternkarten verdient mehr als einen Abrissbescheid."
    "Sie sagte es, als sei die Entscheidung längst gefallen. Draußen antwortete das Meer mit seinem geduldigen Rauschen."
    show hana neutral
    a "Herr Miyake gibt uns bis zum Sommerfest. Wenn wir dort genug Leute für eine öffentliche Nachtbeobachtung gewinnen, bleibt das Dach. Hilfst du mir?"

    menu:
        "Ich kenne jeden Winkel der Sternwarte. Ich helfe dir.":
            $ affection_hana += 1
            show hana happy
            a "Gut. Dann zeigst du mir, wo ich anfangen soll."
        "Ich will helfen. Aber versprich mir, dass wir es richtig angehen.":
            $ affection_sumi += 1
            show hana shy
            a "Das klingt nach jemandem, den ich gern im Team hätte."
        "Vielleicht kann der Astronomieclub selbst entscheiden, ob er weiterbesteht.":
            $ affection_miki += 1
            show hana happy
            a "Dann brauchen wir wohl erst einmal einen Club."

    scene bg hallway with dissolve
    hide hana
    "In der Mittagspause fand ich drei Anmeldungen im Briefkasten des Clubs. Die erste roch nach Papier und Zitrusbonbons."
    show miki happy at heroine_miki_center
    e "Naoto! Ich bin Miki Tachibana. Ich habe mich eingetragen, bevor ich mich's anders überlege. Ein Dach mit Meerblick ist ein fantastischer Ort für ein Picknick, oder?"
    "Sie hielt einen Karton voller selbstgemachter Sternkekse hoch. Einer war zu einem kleinen, schiefen Kometen gebacken."
    e "Der da ist misslungen. Den bekommst du."
    n "Der sieht aus, als hätte er sich sehr bemüht."
    e "Das sage ich über mich auch immer."
    show sumi neutral at heroine_sumi_left
    r "Das ist eine erstaunlich offene Vorstellung. Sumi Kisaragi. Ich verwalte das Schularchiv. Ohne Sicherheitskonzept und Nutzungsplan wird die Direktion keinen einzigen Antrag lesen."
    e "Und du bist trotzdem hier."
    show sumi shy
    r "Jemand muss aufpassen, dass ihr euch nicht von einer guten Aussicht ablenken lasst."
    "Hana sah zu mir. Miki auch. Sumi tat, als läse sie schon die leere Akte. Für einen Augenblick fühlte sich der Flur heller an."
    show sora neutral at heroine_sora_right
    s "Und jemand muss dafür sorgen, dass ihr den Antrag rechtzeitig abgebt. Ich bin Sora, dritte Klasse. Ich war letztes Jahr im Astronomieclub."
    n "Warum bist du wieder hier?"
    s "Weil ich nicht will, dass das Dach verschwindet, bevor die neuen Mitglieder es überhaupt gesehen haben."
    hide sora
    hide miki
    hide sumi
    scene bg classroom with dissolve
    "Eine Woche blieb bis zur ersten Besichtigung. Es gab drei Wege, unsere kleine Sternwarte lebendig zu machen."
    "Mit wem sollte ich heute anfangen?"
    menu:
        "Hana bei den alten Sternkarten helfen.":
            $ chosen_route = "hana"
            $ affection_hana += 1
        "Miki beim Vorbereiten des Club-Picknicks helfen.":
            $ chosen_route = "miki"
            $ affection_miki += 1
        "Sumi beim Antrag und den Unterlagen helfen.":
            $ chosen_route = "sumi"
            $ affection_sumi += 1

    call chapter_first_light
    call chapter_rainy_night
    call chapter_open_roof

    if chosen_route == "hana":
        jump route_hana
    elif chosen_route == "miki":
        jump route_miki
    else:
        jump route_sumi

label chapter_first_light:
    scene bg classroom with dissolve
    play music "audio/bgm/PerituneMaterial_Soft_Day_loop.ogg" fadein 1.0
    "Am Montag nach der ersten Besichtigung klebte Sora einen Kalender an die Tür des Clubraums. Noch sechs Wochen bis zur Entscheidung der Direktorin."
    s "Wir brauchen mehr als Unterschriften. Wenn wir zeigen, dass die Sternwarte regelmäßig genutzt wird, kann sie nicht als leerer Raum aus dem Plan gestrichen werden."
    show miki neutral at heroine_miki
    e "Also machen wir jede Woche etwas, zu dem Leute wirklich kommen wollen. Snacks helfen. Ich habe das wissenschaftlich geprüft."
    show sumi neutral at heroine_sumi_left
    r "Mit einer Stichprobe von dir selbst?"
    e "Eine sehr zuverlässige Stichprobe."
    show hana neutral at heroine_hana
    a "Und wir sollten herausfinden, warum der Club damals aufgehört hat. Vielleicht ist da etwas, das wir besser machen können."
    "Sora legte ein altes, ledergebundenes Buch auf den Tisch. Staub lag in den Falzen. Auf dem Deckel stand in der Handschrift meiner Mutter: {i}Beobachtungsbuch, Frühling.{/i}"
    n "Das hat ihr gehört."
    s "Ich wusste nicht, dass ihr verwandt seid. Es lag ganz hinten im Schrank. Ich dachte, du solltest es zuerst sehen."
    "Zwischen zwei Tabellen steckte eine Notiz: {i}Wenn das Dach wieder voll ist, lasst die Tür offen. Nicht jeder kommt wegen der Sterne.{/i}"
    menu:
        "Das Buch gemeinsam mit den anderen lesen.":
            "Ich wollte die Handschrift für mich behalten. Aber wenn wir es teilen, gehört die Erinnerung vielleicht nicht nur mir."
            a "Wir lesen es zusammen. Eine Seite nach der anderen."
        "Die Notiz als Motto für die öffentliche Nacht verwenden.":
            $ affection_hana += 1
            "Miki schrieb die Worte auf eine Karte und stellte sie in die Mitte des Tisches."
            e "Das klingt, als würde der alte Club uns die Tür aufhalten."
    "Am Ende des Treffens hatte jede Person eine Aufgabe. Sumi übernahm den Antrag, Hana die Sternkarten, Miki die Einladungen. Sora versprach, die Kuppel wieder gängig zu machen."
    "Ich steckte das Beobachtungsbuch in meine Tasche. Zum ersten Mal seit drei Jahren trug ich etwas von meiner Mutter zurück zu den Menschen, mit denen sie es geteilt hatte."
    return

label chapter_rainy_night:
    scene bg city with dissolve
    play music "audio/bgm/PerituneMaterial_Memories6_Piano_loop.ogg" fadein 1.0
    play sound "audio/sfx/ambience/raining.mp3"
    "Die erste Probe fiel in den Regen. Wasser rann an den Fenstern des Clubraums hinab, während draußen die Wolken jede Sicht auf den Himmel verschluckten."
    show sora neutral at heroine_sora_right
    s "Die Besucherzahlen für eine Nachtbeobachtung bei Regen werden überschaubar sein."
    show miki happy at heroine_miki_center
    e "Dann wird es eben eine Nacht der Geschichten. Ich kann Kekse backen, die wie Wolken aussehen."
    show sumi neutral at heroine_sumi_left
    r "Der Antrag braucht einen Plan für schlechtes Wetter. Sonst kann ich ihn gleich neu schreiben."
    hide sora
    hide miki
    hide sumi
    "Zwischen Sternkarten, Papiermodellen und dem gleichmäßigen Ticken des Regens musste der Club zum ersten Mal beweisen, dass er auch ohne klaren Himmel etwas zu geben hatte."
    menu:
        "Die Sternkarten in eine kleine Ausstellung verwandeln.":
            $ affection_hana += 1
            show hana happy at heroine_hana
            a "Wir können zeigen, wie sich der Himmel über Shiomi verändert hat. Nicht nur, was gerade über uns steht."
            "Hana spannte eine Leine quer durch den Raum. Die alten Karten wurden zu einer Zeitreise über dreißig Jahre."
        "Eine Geschichte zu jedem Sternbild sammeln.":
            $ affection_miki += 1
            show miki shy at heroine_miki
            e "Nicht die perfekte Geschichte. Die, die jemand als Kind erfunden hat, weil er sich im Dunkeln nicht allein fühlen wollte."
            "Miki bat jede Person, eine eigene Geschichte aufzuschreiben. Auf den Zetteln standen Drachen, verlorene Katzen und ein sehr müder Hase."
        "Aus der Ausstellung einen nachvollziehbaren Sicherheitsplan machen.":
            $ affection_sumi += 1
            show sumi happy at heroine_sumi
            r "Du hast gerade freiwillig einen Ablaufplan vorgeschlagen. Ich notiere das als historischen Moment."
            "Sumi teilte den Raum in Stationen ein und ließ Besucher selbst entscheiden, wo sie beginnen wollten."
    "Als wir fertig waren, sah der Clubraum nicht mehr nach einem Ort aus, der auf bessere Tage wartete."
    s "Meine Schwester war früher hier. Sie kam nie wegen der Planeten. Sie sagte, auf dem Dach durfte sie Fragen stellen, auf die niemand sofort eine Antwort hatte."
    n "Warum bist du gegangen?"
    s "Weil ich dachte, wenn ich nicht die Letzte bin, die den Schlüssel hat, muss ich den Abschied nicht erleben. War eine schlechte Theorie."
    "Sora lächelte kurz. Auch sie wollte diesen Ort nicht retten, um alles beim Alten zu lassen."
    return

label chapter_open_roof:
    scene bg rooftop with dissolve
    play sound "audio/sfx/daily/large_glass_window_O.mp3"
    "Am Freitag riss der Himmel auf. Wir durften die Kuppel für eine Stunde öffnen, bevor der Hausmeister abschloss."
    show hana neutral at heroine_hana
    "Hana richtete das Teleskop aus, Miki zählte die Besucher auf den Stufen, und Sumi prüfte die Liste ein letztes Mal."
    a "Eine Stunde ist nicht viel."
    n "Es ist länger als gar nicht."
    "Eine Familie mit einem kleinen Kind kam als Erste. Dann zwei Schüler, die behaupteten, nur zufällig vorbeizugehen. Bald standen alle dicht an der Kuppel."
    show miki happy at heroine_miki_center
    e "Der kleine Wagen da ist Jupiter. Ich habe ihn selbst entdeckt. Also, auf der Karte. Vor fünf Minuten."
    show sumi shy at heroine_sumi_left
    r "Ich hätte nie gedacht, dass ich einmal erklären würde, warum man nicht durchs Okular schubst."
    "Das Kind lachte und sah trotzdem noch einmal hin. Als die Besucher gingen, blieben ihre Fragen auf einem Zettel zurück."
    n "Wir haben ihnen keine perfekte Nacht versprochen. Trotzdem sind sie gekommen."
    s "Dann sollten wir ihnen einen Grund geben, wiederzukommen. Das Sommerfest ist noch weit genug entfernt, dass wir etwas aufbauen können."
    "Auf der Treppe meinte ich für einen Augenblick, die Stimme meiner Mutter zwischen dem Wind zu hören. Es war nur das Metall der Kuppel, das sich abkühlte."
    "Aber das alte Buch in meiner Tasche war echt. Und die Menschen, die mit mir auf dem Dach gewesen waren, auch."
    return

label route_hana:
    scene bg coast with dissolve
    play music "audio/bgm/PerituneMaterial_Hanagoyomi2_Piano.ogg" fadein 1.5
    play sound "audio/sfx/ambience/wind_and_trees1.mp3"
    show hana neutral at heroine_hana
    "Hana hatte eine Kiste mit Sternkarten an den Küstenweg geschleppt. Der Wind bog die Ecken hoch, als wolle er selbst mitlesen."
    a "Die Karte ist von 1978. Damals konnte man die Milchstraße hier noch sehen."
    n "Meine Mutter hat sie gezeichnet. Die blauen Striche markieren den Weg, den sie mir als Kind gezeigt hat."
    show hana shy
    a "Du hast sie vermisst, bevor du überhaupt wusstest, wie man Sterne benennt."
    n "Und ich dachte, wenn ich nicht mehr nach oben sehe, tut es weniger weh."
    a "Vielleicht schauen wir nicht nach oben, um wegzulaufen. Vielleicht, um zu merken, wie viel noch da ist."
    "Sie hielt die Karte gegen das Abendlicht. Für einen Moment lagen ihre Fingerspitzen neben den Schriftzügen meiner Mutter."
    menu:
        "Hana die Karte anvertrauen und ihr von deiner Mutter erzählen.":
            $ affection_hana += 2
            n "Sie hätte sich gefreut, dass jemand wie du diese Karte liest."
            show hana happy
            a "Dann passe ich gut auf sie auf. Auf die Karte — und auf die Geschichte darin."
        "Vorschlagen, die Karte beim Sommerfest auszustellen.":
            $ affection_hana += 1
            a "Eine Sternkarte als Einladung. Das ist eine schöne Idee, Naoto."
    scene bg cafe with dissolve
    show hana casual at heroine_hana
    "Am Rückweg erzählte Hana, dass sie aus Yokohama hergezogen war, weil ihr Vater das kleine Familiencafé am Hafen übernommen hatte."
    a "Ich kenne hier noch niemanden. Aber mit dir ist die Stille nicht unangenehm."
    "Im Café roch es nach gerösteten Bohnen und warmer Butter. Hanas Vater stellte zwei Tassen auf den Tresen und fragte, ob sie sich schon an Shiomi gewöhnt habe."
    a "Papa überlegt, das Café im Herbst wieder zu verlegen. Er sagt, es wäre für uns beide leichter."
    n "Und wäre es das?"
    show hana shy
    a "Ich weiß es nicht. Ein Teil von mir will, dass er glücklich ist. Ein anderer möchte zum ersten Mal selbst entscheiden, wo Zuhause ist."
    n "Vielleicht musst du nicht heute entscheiden. Aber du darfst ihm sagen, dass du bleiben möchtest."
    a "Ich versuche es. Bei dir klingt sogar ein schwieriges Gespräch wie etwas, das man anfangen kann."
    scene bg observatory with dissolve
    play sound "audio/sfx/daily/large_glass_window_O.mp3"
    "Zwei Abende später knarrte die Kuppel, als wir das Teleskop von Staub befreiten. Über uns zog der erste klare Himmel der Woche auf."
    show hana neutral at heroine_hana
    a "Es geht nicht mehr. Die Montierung klemmt."
    n "Doch. Ein Stück nach links. Ganz langsam."
    "Ihre Hand lag auf meiner, vorsichtig genug, um mir Zeit zum Zurückziehen zu lassen. Ich blieb. Das Teleskop schwenkte frei."
    show hana shy
    a "Da. Jupiter. Man kann sogar die Monde sehen."
    n "Ich glaube, ich sehe sie."
    a "Du musst nicht so tun, als wüsstest du, welcher welcher ist."
    n "Ich mag es, wenn du mir Dinge erklärst."
    show hana surprised
    a "Auch wenn ich bei den Sternbildern ständig die Namen verwechsle?"
    n "Gerade dann."
    n "Ich meinte nicht Jupiter."
    "Hana sah mich an. Das Sternenlicht brach sich in ihren Augen und machte ihr Lächeln ganz leise."
    "Hana erzählte mir vom ersten Mal, als sie in die alte Kuppel gestiegen war: Ihre kleine Schwester hatte Angst vor einem Gewitter, und Hana hatte die Sternbilder erfunden, die hinter den Wolken warteten."
    a "Sie hat mir geglaubt. Vielleicht wollte ich deshalb unbedingt zum Astronomieclub."
    n "Manchmal reicht es, wenn eine Person einem glaubt."
    scene bg rooftop with dissolve
    show hana shy at heroine_hana
    "Wir saßen auf der Kuppelstufe, die alte Karte zwischen uns. Zum ersten Mal erzählte ich jemandem, wie meine Mutter mir den Himmel gezeigt hatte."
    a "Du darfst sie vermissen und trotzdem wieder nach vorn schauen, Naoto. Beides passt in denselben Himmel."
    "Als unsere Schultern sich berührten, rückte keiner von uns weg."
    "Am nächsten Abend legten wir im Clubraum die Pläne für die Beobachtungsnacht aus. Sora zählte Stühle, Miki malte Kometen auf die Einladungen, und Sumi prüfte jede Zeile des Sicherheitsplans."
    a "Wenn es bewölkt ist, sehen die Besucher gar nichts."
    n "Dann zeigen wir ihnen die Sternkarten."
    a "Und wenn niemand kommt?"
    n "Dann haben wir den Himmel wenigstens für uns gerettet."
    "Hana sah auf die handgeschriebenen Einladungen. Zum ersten Mal wirkte sie nicht, als müsste sie allein für alle hoffen."
    a "Ich glaube, genau deshalb möchte ich diesen Ort behalten. Weil hier niemand so tun muss, als wäre er allein."
    scene bg cafe with dissolve
    play music "audio/bgm/PerituneMaterial_Gentle Theme_Guitar.ogg" fadein 1.0
    "Am folgenden Samstag half ich im Café. Hanas Vater stellte eine Kiste neben den Tresen: eine alte Umzugsanzeige, schon zweimal gefaltet."
    p "Hana hat dir bestimmt erzählt, dass ich über einen Neustart nachdenke. Ich möchte nicht, dass sie aus Rücksicht auf mich hierbleibt."
    show hana sad at heroine_hana
    a "Ich möchte auch nicht, dass du wegen mir auf etwas verzichtest. Aber ich will, dass du mich fragst, bevor du für mich entscheidest."
    "Ihr Vater legte die Anzeige beiseite. Das Gespräch löste nicht alle Sorgen, aber zum ersten Mal sprachen beide über dieselbe Zukunft."
    a "Ich will den Sommer hier erleben. Danach reden wir weiter."
    "Sie bat ihren Vater, das Café bis zum Ende des Sommers in Shiomi zu lassen. Er versprach, es zu versuchen."
    scene bg coast with dissolve
    play sound "audio/sfx/ambience/wind_at_night1.mp3"
    show hana shy at heroine_hana
    "Später gingen wir am Wasser entlang. Hana erzählte von dem Abend, an dem ihre kleine Schwester im Sturm nicht schlafen konnte."
    a "Ich hatte selbst Angst. Aber ich erfand Sterne hinter den Wolken, bis sie eingeschlafen war."
    n "Du musstest nicht so tun, als hättest du keine Angst."
    a "Ich weiß. Bei dir kann ich es vielleicht lernen."
    menu:
        "Hana sagen, dass du neben ihr bleibst, auch wenn der Plan sich ändert.":
            $ affection_hana += 1
            a "Das ist besser als ein Versprechen, das der Himmel für uns entscheiden müsste."
        "Hana fragen, ob sie dir beim nächsten Mal auch von sich aus etwas erzählt.":
            a "Ja. Ich möchte nicht immer warten, bis du die richtige Frage stellst."
    "Über dem Hafen riss ein schmaler Streifen Wolken auf. Hana zeigte mir die Stelle, an der der Himmel wieder klar werden würde."
    scene bg classroom with dissolve
    play music "audio/bgm/PerituneMaterial_Breeze_loop.ogg" fadein 1.0
    "In der folgenden Woche sollte Hana vor der Schülerversammlung für die Sternwarte werben. Sie hatte drei Seiten vorbereitet und strich am Rand jedes Wort an, das nach Bitte klang."
    show hana sad at heroine_hana
    a "Wenn ich nervös werde, rede ich zu schnell. Und wenn sie Nein sagen, klingt alles, was ich vorhatte, plötzlich albern."
    n "Du musst nicht so klingen, als hättest du keine Angst. Sag ihnen, was dir wichtig ist."
    a "Das ist schwerer als ein auswendig gelernter Text."
    "Am nächsten Morgen wartete ich vor dem Versammlungsraum. Hana ging hinein, die Rede zusammengefaltet in ihrer Hand. Ich blieb draußen, bis die Tür wieder aufging."
    a "Ich habe nicht alles gesagt. Aber ich habe ihnen erzählt, wie es ist, auf dem Dach neben jemandem still sein zu dürfen."
    n "Und was haben sie gesagt?"
    a "Sie haben gefragt, wann die nächste Beobachtung ist."
    "Für die erste öffentliche Probe meldeten sich vier neue Helfer. Hana lächelte nicht triumphierend. Sie sah nur aus, als könnte sie endlich einmal ausatmen."
    scene bg observatory with dissolve
    "Als wir die Kuppel für den Sommerabend vorbereiteten, klemmte das Teleskop erneut. Hana hielt inne, statt sofort die Schuld bei sich zu suchen."
    show hana neutral at heroine_hana
    a "Wir brauchen einen Reparaturplan. Und wenn es nicht klappt, brauchen wir einen Plan für die Karten."
    n "Wir haben beides. Zusammen."
    "Sie rief Sora dazu. Gemeinsam fanden wir den lockeren Verschluss, den keiner von uns allein bemerkt hatte."
    a "Früher dachte ich, ich müsste zuerst mutig sein, bevor ich um Hilfe bitten darf."
    n "Vielleicht fängt Mut damit an, dass du es trotzdem tust."
    "Hana lehnte ihre Stirn an meine Schulter. Das Teleskop war wieder frei beweglich. Auf der Liste für den Sommerabend standen inzwischen mehr Namen, als wir Stühle hatten."
    scene bg festival with dissolve
    play music "audio/bgm/PerituneMaterial_Sakuya4.ogg" fadein 1.5
    play sound "audio/sfx/ambience/fireworks_festival1.mp3"
    show hana happy at heroine_hana
    "Am Sommerfest standen zwölf Besucher vor der Sternwarte. Zwölf waren genug: Die Direktion bewilligte den Club für ein weiteres Jahr."
    a "Sie haben Ja gesagt!"
    "Hanas Vater hatte einen kleinen Café-Stand am Rand des Festes aufgebaut. Hana half dort in einem fröhlichen Maid-Kleid aus und winkte mich herüber, sobald der letzte Kuchen verkauft war."
    scene cg hana with dissolve
    "Zwischen Laternen und Kirschblüten sah sie mich an, als wären wir beide für einen Augenblick aus dem Lärm herausgetreten."
    scene bg festival with dissolve
    show hana shy at heroine_hana
    "Hana lachte, dann verstummte sie, als die letzten Besucher zum Feuerwerk liefen."
    a "Im Herbst zieht das Café vielleicht wieder um. Ich habe Angst, dass alles Schöne hier nur geliehen ist."
    menu:
        "Ihr sagen, dass du mit ihr gemeinsam weiter nach den Sternen suchen willst.":
            $ affection_hana += 1
            if affection_hana >= 3:
                jump ending_hana
            else:
                jump ending_goodbye
        "Ihr sagen, dass du dankbar für diesen gemeinsamen Sommer bist.":
            jump ending_goodbye

label route_miki:
    scene bg coast with dissolve
    play music "audio/bgm/PerituneMaterial_Gentle Theme_MusicBox.ogg" fadein 1.5
    play sound "audio/sfx/ambience/wind_and_trees2.mp3"
    show miki happy at heroine_miki
    "Miki erklärte die Wiese am Hafen zum Picknickplatz. Sie hatte zwei Decken, fünf Saftflaschen und zwölf Kometenkekse dabei."
    e "Ich habe zu viele gemacht. Also müssen wir wohl sehr viele essen. Schrecklich, ich weiß."
    n "Ich werde mich für das Clubwohl opfern."
    show miki shy
    e "Ich rede viel, wenn ich nervös bin. Zuhause war ich immer die, die alle zum Lachen bringt. Hier möchte ich nicht nur die Lustige sein."
    n "Du musst mich nicht unterhalten. Ich bleibe auch, wenn es still ist."
    "Miki sah aufs Meer. Für einen seltenen Moment suchte sie nicht nach dem nächsten Lächeln."
    menu:
        "Ihr anbieten, die Ruhe mit ihr auszuhalten.":
            $ affection_miki += 2
            show miki happy
            e "Das ist vielleicht das netteste Picknick, zu dem ich je eingeladen wurde."
        "Vorschlagen, die Kekse als Clubspenden zu verkaufen.":
            $ affection_miki += 1
            e "Ein Sternenkeksstand! Ich zeichne sofort ein Schild."
    "Am Ende des Nachmittags waren die Kekse weg. Einer hatte die Form eines winzigen Herzens. Miki sagte, der sei zufällig so geraten."
    n "Und wenn niemand lacht, was machst du dann?"
    show miki surprised
    e "Dann warte ich erst einmal. Irgendwer fängt meistens wieder an."
    n "Und wenn nicht?"
    show miki sad
    e "Dann frage ich, ob ich helfen kann. Das funktioniert besser, als zu fragen, ob es mir gut geht."
    "Ich ließ die Stille stehen, ohne sie zu reparieren. Nach einer Weile lehnte sie sich zurück und atmete aus."
    show miki shy
    e "Danke, dass du nicht gleich einen Witz daraus gemacht hast."
    scene bg observatory with dissolve
    show miki casual at heroine_miki
    "Für die öffentliche Beobachtungsnacht bastelte Miki Leuchtsterne aus Papier. Sie klebte einen an die Innenseite der Kuppel."
    show miki neutral at heroine_miki
    e "So sieht man ihn erst, wenn alle Lichter aus sind. Für jemanden, der sich traut, kurz still zu sein."
    n "Dann ist er für mich."
    show miki shy
    e "Du merkst dir wirklich, was ich sage."
    "Sie legte mir einen Stern in die Hand. Auf die Rückseite hatte sie mit feiner Schrift geschrieben: {i}Du musst nicht strahlen, um dazuzugehören.{/i}"
    "Miki zog ihr Handy hervor. Auf dem Display stand eine Nachricht, die sie begonnen, aber noch nicht abgeschickt hatte."
    n "Willst du ihr schreiben?"
    e "Ich habe dreimal angefangen. Jedes Mal klingt es entweder zu fröhlich oder so, als würde ich ihr Vorwürfe machen."
    n "Was würdest du sagen, wenn du nicht überlegen müsstest, wie es klingt?"
    show miki sad
    e "Dass ich sie vermisse. Und dass ich hoffe, sie hat in ihrer neuen Stadt jemanden gefunden, mit dem sie über dumme Sternkekse lachen kann."
    n "Das klingt nach dir."
    show miki shy
    e "Vielleicht schicke ich es genau so. Nicht, um eine Antwort zu bekommen. Nur damit sie weiß, dass ich noch an sie denke."
    "Sie erzählte mir von der Freundin, die fortgezogen war. Nicht von der großen Abschiedsszene, sondern von der letzten ganz normalen Nachricht, auf die sie zu lange gewartet hatte."
    n "Du musst nicht immer diejenige sein, die zuerst schreibt."
    e "Ich weiß. Ich will es nur nicht bereuen, wenn ich es nicht tue."
    scene bg sakura with dissolve
    "Nach dem Aufräumen schlug Miki vor, über den Frühlingsweg am Schrein nach Hause zu gehen. Die ersten Kirschblüten hatten sich geöffnet."
    scene cg miki with dissolve
    "Als es dunkel wurde, saßen wir unter ihrem Stern. Miki erzählte vom Abschied ihrer besten Freundin und davon, wie viel Kraft es kostete, immer unbeschwert zu wirken."
    n "Bei mir darfst du auch einfach Miki sein."
    e "Dann darfst du bei mir auch einfach Naoto sein."
    "Sie legte ihren Kopf an meine Schulter. Das war die stillste und zugleich mutigste Geste des ganzen Abends."
    scene bg classroom with dissolve
    play music "audio/bgm/PerituneMaterial_Memories_loop.ogg" fadein 1.0
    "Am Dienstag fand Miki einen Brief in ihrem Spind. Die Handschrift gehörte ihrer früheren besten Freundin. Sie las ihn nicht sofort."
    show miki sad at heroine_miki
    e "Sie schreibt, dass sie mich vermisst. Ein Teil von mir ist glücklich. Der andere ist wütend, dass ich so lange auf diese Worte warten musste."
    n "Beides kann gleichzeitig stimmen."
    e "Ich weiß nur nicht, ob ich ihr antworten soll. Wenn ich nett bin, klingt es, als wäre nichts gewesen. Wenn ich ehrlich bin, könnte ich sie verlieren."
    "Miki faltete den Brief und steckte ihn nicht weg. Sie bat mich, mit ihr zum Bahnhof zu gehen, während sie nach einer Antwort suchte."
    scene bg city with dissolve
    show miki casual at heroine_miki
    "Wir saßen auf einer Bank am Busbahnhof. Die Anzeigetafel sprang von einer Minute auf die nächste."
    e "Ich könnte schreiben: Ich vermisse dich auch. Aber ich möchte nicht wieder so tun, als wäre alles leicht."
    menu:
        "Ihr raten, genau das zu schreiben.":
            $ affection_miki += 1
            n "Du musst sie nicht bestrafen. Du musst dich aber auch nicht kleiner machen, damit sie bleibt."
            e "Dann schreibe ich die ganze Wahrheit. Mit einem Satz, der nicht weglächelt."
        "Miki den Raum lassen, selbst zu entscheiden.":
            n "Ich sitze hier. Du musst keine Antwort fertig haben, bevor der Bus kommt."
            e "Das hilft. Vielleicht ist Warten nicht dasselbe wie Weglaufen."
    "Als der Bus einfuhr, schickte Miki keine perfekte Nachricht. Nur eine echte. Danach schob sie das Handy in die Tasche und atmete durch."
    e "Ich glaube, ich habe gerade aufgehört, auf ein altes Gespräch zu warten. Das nächste kann trotzdem noch kommen."
    "Sie sah mich an und lächelte, ohne den Blick gleich wieder abzuwenden."
    scene bg observatory with dissolve
    play music "audio/bgm/PerituneMaterial_Soft_Day_loop.ogg" fadein 1.0
    "Miki wollte die Geschichten aus der Regenprobe auf kleine Karten schreiben und bei der Beobachtungsnacht auslegen. Als wir die ersten Zettel sortierten, zog sie einen heraus und steckte ihn sofort wieder ein."
    show miki shy at heroine_miki
    e "Der ist von mir. Ich habe geschrieben, dass ich manchmal Witze mache, damit niemand merkt, wenn ich nicht weiß, wie ich um Gesellschaft bitten soll."
    n "Du musst ihn nicht auslegen."
    e "Ich weiß. Aber wenn er nur in meiner Tasche bleibt, kann ich so tun, als wäre ich die Einzige, die so denkt."
    "Sie entschied sich, den Zettel anonym an die Wand zu hängen. Eine Stunde später stand darunter eine Antwort: {i}Ich dachte, nur mir geht es so.{/i}"
    e "Vielleicht muss ich gar nicht für alle fröhlich sein. Vielleicht kann ich einfach sagen, wenn ich bleiben möchte."
    "Sie nahm meine Hand. Nicht als Pointe und nicht, um eine Reaktion zu bekommen. Nur weil sie es wollte."
    scene bg coast with dissolve
    play sound "audio/sfx/ambience/wind_and_trees1.mp3"
    "Einige Tage später kam eine Nachricht von ihrer früheren Freundin: ein Foto von zwei Tassen im neuen Zuhause. Miki sah lange darauf."
    e "Ich freue mich, dass es ihr gut geht. Und ich bin traurig, dass wir nicht mehr denselben Alltag teilen. Ich dachte, wenn ich das sage, macht es alles schlimmer."
    n "Es macht nur wahr, was ohnehin schon da ist."
    e "Ich will ihr antworten, aber nicht so, als könnte ein Text die alte Freundschaft einfach wieder einsetzen."
    "Sie schrieb, dass sie sich über das Foto freue, dass sie die Freundin vermisse und dass sie nicht sofort wieder so tun wolle, als sei nichts passiert. Dann legte sie das Handy weg."
    e "Ich kann sie liebhaben und trotzdem neue Menschen in mein Leben lassen. Das ist komisch. Und irgendwie erleichternd."
    "Der Wind roch nach Salz. Miki erzählte mir von einer Zeichnung, die sie für die Einladungen machte, und fragte, ob ich die erste unterschreiben würde."
    scene bg festival with dissolve
    play music "audio/bgm/PerituneMaterial_Sakuya4.ogg" fadein 1.5
    play sound "audio/sfx/ambience/fireworks_festival1.mp3"
    show miki happy at heroine_miki
    "Am Sommerfest war der Keksstand ausverkauft. Zwölf Besucher unterschrieben für den Club. Die Direktion ließ die Sternwarte stehen."
    e "Ich hatte Angst, dass alle nur wegen der Kekse kommen. Aber sie sind geblieben, bis Saturn zu sehen war."
    "Unter den Laternen sah sie plötzlich aus, als wäre ihr jedes Wort wichtig."
    e "Wenn ich dich mag, darf ich dann auch mal ernst sein?"
    menu:
        "Ihr sagen, dass genau das der Grund ist, warum du sie magst.":
            $ affection_miki += 1
            if affection_miki >= 3:
                jump ending_miki
            else:
                jump ending_goodbye
        "Ihr sagen, dass du diesen Sommer nicht vergessen wirst.":
            jump ending_goodbye

label route_sumi:
    scene bg classroom with dissolve
    play music "audio/bgm/PerituneMaterial_Memories6_Piano_loop.ogg" fadein 1.5
    show sumi neutral at heroine_sumi
    "Sumi legte den Nutzungsantrag auf meinen Tisch. Dreißig Seiten, akkurat sortiert, mit einem roten Klebezettel: {i}Unterschrift des Clubleiters.{/i}"
    r "Die Direktorin wird ihn ablehnen, wenn wir nur um ein Dach bitten. Wir müssen erklären, warum die Schule diesen Ort braucht."
    n "Was brauchst du?"
    show sumi shy
    r "Dass du nicht nach fünf Minuten aufgibst. Und einen Bleistift. Dieser ist stumpf."
    "Ich spitzte ihren Bleistift. Sie nahm ihn, als wäre das eine offizielle Hilfestellung."
    menu:
        "Sumi bitten, dir ihre Lieblingsstelle im Archiv zu zeigen.":
            $ affection_sumi += 2
            r "Sie ist nicht besonders spannend. Aber … ich kann sie dir zeigen."
        "Vorschlagen, die alten Clubfotos als Beleg anzuhängen.":
            $ affection_sumi += 1
            show sumi happy
            r "Das ist tatsächlich ein guter Einfall. Sag es bitte niemandem."
    "Zwischen den vergilbten Clubprotokollen fand Sumi einen Brief ihrer Großmutter, einst selbst Mitglied. Ihre Handschrift war dieselbe wie auf der alten Sternkarte."
    r "Sie schrieb, die Sternwarte sei der erste Ort gewesen, an dem sie sich nicht fehl am Platz fühlte. Ich wusste das nicht."
    n "Vielleicht fängt ein Ort manchmal damit an, dass jemand zuhört."
    "Sumi strich mit dem Finger über die letzte Zeile. Ihre Großmutter hatte den Brief mit einer Einladung beendet: {i}Wenn du dich einmal verloren fühlst, komm hinauf. Der Himmel verlangt keine Erklärung.{/i}"
    r "Sie hat mir nie davon erzählt. Vielleicht dachte sie, ich würde es schon selbst herausfinden."
    n "Oder sie wollte, dass du den Ort auf deine eigene Weise entdeckst."
    r "Das wäre eine sehr unpraktische Art, etwas Wichtiges zu sagen."
    n "Aber eine, an die man sich erinnert."
    r "Ja. Das werde ich wohl."
    scene bg hallway with dissolve
    "Nach dem Unterricht saßen wir auf den Treppenstufen und verglichen die Briefe mit den Clubbüchern. Sumi lockerte ihre Krawatte und legte den Kopf an die Wand."
    play sound "audio/sfx/daily/knocking_a_wooden_door1.mp3"
    "Als wir das Archiv wieder aufschlossen, klopfte Sumi zweimal an den alten Türrahmen. Das Holz antwortete mit einem trockenen Echo, als wäre der Raum lange nicht um Erlaubnis gefragt worden."
    show sumi neutral at heroine_sumi
    r "Ich wirke wahrscheinlich wie jemand, der alles unter Kontrolle hat. Meine Familie erwartet, dass ich nach dem Abschluss die Kanzlei meines Vaters unterstütze."
    n "Und was möchtest du?"
    show sumi shy
    r "Ich weiß es nicht. Zum ersten Mal möchte ich herausfinden, was ich selbst möchte."
    "Ihr Handy vibrierte. Auf dem Display stand {i}Vater{/i}. Sumi las die Nachricht zweimal, ohne den Bildschirm zu entsperren."
    n "Musst du rangehen?"
    r "Ich sollte. Er fragt, ob ich am Wochenende bei einem Empfang helfe. Ich sage immer Ja, bevor ich überhaupt weiß, was ich selbst vorhabe."
    n "Was würdest du antworten, wenn du dir eine Minute Zeit nehmen dürftest?"
    r "Dass ich am Samstag die Sternwarte öffne. Dass es mir wichtig ist. Und dass ich am Sonntag über die Kanzlei sprechen kann, aber nicht so tun werde, als wäre die Entscheidung schon gefallen."
    n "Das klingt nach einer Antwort, die dir gehört."
    r "Dann schreibe ich sie wohl genau so. Kurz, klar und ohne Fußnoten."
    "Sie tippte langsam. Als die Nachricht abgeschickt war, legte sie das Handy weg und atmete aus, als hätte sie gerade einen langen Absatz beendet."
    "Ich nahm ihr die Akten ab. Es war wenig. Sie wirkte trotzdem erleichtert."
    r "Ich habe immer Angst, dass eine eigene Entscheidung jemanden enttäuscht."
    n "Wenn sie wirklich deine ist, verdient sie wenigstens, ausgesprochen zu werden."
    show sumi shy
    r "Du machst es mir schwer, deine Sätze in eine Tabelle einzuordnen."
    n "Ich kann mich bemühen, unübersichtlich zu bleiben."
    show sumi happy
    r "Bitte tu das."
    scene bg rooftop with dissolve
    show sumi shy at heroine_sumi
    "In der Dämmerung schrieb Sumi die Begründung für den Antrag: nicht für bessere Noten, sondern für einen Ort, an dem man staunen und gemeinsam still sein durfte."
    r "Ich glaube, ich habe jemanden gefunden, dessen Nähe ich nicht mehr hinter einem Antrag verstecken möchte."
    n "Gut. Denn ich wollte dich auch ohne Akten wiedersehen."
    "Sie lächelte so offen, dass ich beinahe vergaß zu atmen."
    scene bg cafe with dissolve
    play music "audio/bgm/PerituneMaterial_Gentle Theme_MusicBox.ogg" fadein 1.0
    "Am Samstag bat Sumi mich, sie zu einem Empfang ihres Vaters zu begleiten. Nicht als Unterstützung für seine Kanzlei, sagte sie, sondern weil sie dort ein Gespräch führen wollte."
    show sumi neutral at heroine_sumi
    r "Wenn ich wieder klein beigebe, merke ich es wahrscheinlich erst hinterher. Bleibst du in der Nähe? Du musst nichts für mich sagen."
    n "Ich bleibe."
    "Sie begrüßte ihren Vater höflich, aber diesmal ohne sich hinter fertigen Antworten zu verstecken. Sie erklärte, dass sie die Sternwarte öffnen und ihre eigenen Pläne erst danach entscheiden würde."
    r "Ich weiß noch nicht, was ich werden möchte. Aber ich weiß, was ich diesen Sommer nicht verpassen will."
    "Ihr Vater fragte nach dem Antrag. Sumi zeigte ihm die unterschriebenen Seiten und erzählte von den Besuchern auf dem Dach."
    "Als wir hinausgingen, wirkte sie nicht siegreich. Nur erleichtert, dass sie ihre eigene Stimme benutzt hatte."
    scene bg rooftop with dissolve
    show sumi shy at heroine_sumi
    "Später saßen wir auf den Stufen der Kuppel. Sumi hatte ihre Notizen mitgebracht, ließ das Heft aber geschlossen."
    r "Ich dachte, Nähe bedeutet, dass man vorher einen Plan hat. Bei dir fühle ich mich sicher, obwohl ich nicht weiß, was als Nächstes kommt."
    n "Dann müssen wir es nicht heute festlegen."
    menu:
        "Sumi sagen, dass du sie auch ohne fertigen Plan wiedersehen willst.":
            $ affection_sumi += 1
            r "Das ist eine überraschend gute Formulierung. Ich werde sie nicht in die Akte schreiben."
        "Sumi fragen, was sie gern täte, wenn niemand etwas von ihr erwartet.":
            r "Heute? Hier sitzen. Und danach mit dir nach Hause gehen. Das ist Antwort genug."
    "Sie legte das Notizbuch zwischen uns. Zum ersten Mal war auf der Seite kein einziger Stichpunkt."
    scene bg classroom with dissolve
    play music "audio/bgm/PerituneMaterial_Memories6_loop.ogg" fadein 1.0
    "Am Montag bekam Sumi den Entwurf des Antrags zurück. Die Direktorin hatte am Rand notiert: {i}Der Nutzen für die Schule bleibt unklar.{/i}"
    show sumi sad at heroine_sumi
    r "Ich habe fünf Seiten über Sicherheit und Verantwortung geschrieben. Kein einziges Wort darüber, was die Sternwarte den Schülern bedeutet."
    n "Vielleicht hast du versucht, eine Ablehnung unmöglich zu machen, statt ihnen zu zeigen, was sie verlieren würden."
    r "Das ist eine unangenehm treffende Unterscheidung."
    "Wir gingen die Aussagen der Besucher durch. Ein Erstklässler schrieb, dass er auf dem Dach zum ersten Mal eine Frage stellen durfte, ohne ausgelacht zu werden. Eine Lehrerin erinnerte sich an ihre erste klare Nacht in Shiomi."
    r "Das ist kein messbarer Nutzen."
    n "Es ist trotzdem ein Grund."
    "Sumi legte die Tabellen beiseite. Sie begann den Antrag neu, diesmal mit einer Seite, auf der keine einzige Zahl stand."
    r "Ich möchte nicht, dass sie den Raum behalten, weil ich jede mögliche Kritik vorher beantwortet habe. Ich möchte, dass sie verstehen, warum er offen bleiben sollte."
    "Sie las den neuen Absatz laut vor. Ihre Stimme zitterte beim ersten Satz und wurde beim zweiten ruhiger."
    scene bg hallway with dissolve
    play sound "audio/sfx/daily/knocking_a_wooden_door2.mp3"
    "Auf dem Flur wartete ihr Vater nach der Arbeit. Er hatte die überarbeitete Fassung gelesen und wollte wissen, ob Sumi wirklich hinter jedem Satz stand."
    show sumi neutral at heroine_sumi
    r "Ja. Ich will den Antrag einreichen. Und ich weiß noch nicht, was ich danach studiere. Ich möchte, dass du mich fragst, statt die Antwort für mich vorzubereiten."
    "Ihr Vater schwieg einen Moment. Dann sagte er, dass er sie unterstützen würde, auch wenn sie später einen anderen Weg wählte. Er hatte nicht alles verstanden. Aber er hörte zu."
    r "Ich hatte Angst, dass eine eigene Entscheidung bedeutet, jemanden zurückzulassen. Vielleicht bedeutet sie nur, die Tür nicht von außen schließen zu lassen."
    n "Du hast sie offen gelassen."
    "Sie schob den Antrag in die Mappe. Diesmal lag obenauf keine Checkliste, sondern die Seite mit den Stimmen der Besucher."
    scene bg festival with dissolve
    play music "audio/bgm/PerituneMaterial_Sakuya4.ogg" fadein 1.5
    play sound "audio/sfx/ambience/fireworks_festival1.mp3"
    show sumi happy at heroine_sumi
    "Die Direktorin las den Antrag auf der Bühne. Zwölf Besucher hatten unterschrieben. Sie genehmigte die Sternwarte für ein weiteres Jahr."
    r "Ich habe die Rede vorbereitet, falls sie Nein sagt. Ich habe keine vorbereitet, falls sie Ja sagt."
    n "Dann sag, was du willst. Ohne Vorlage."
    show sumi shy
    r "Ich möchte mit dir hierbleiben. Wenn du das auch möchtest."
    menu:
        "Sumi die Hand nehmen und ihr Ja sagen.":
            $ affection_sumi += 1
            if affection_sumi >= 3:
                jump ending_sumi
            else:
                jump ending_goodbye
        "Ihr sagen, dass du hoffst, ihr bleibt Freunde.":
            jump ending_goodbye

label ending_hana:
    scene bg night with dissolve
    play music "audio/bgm/PerituneMaterial_Hanagoyomi2_Piano.ogg" fadein 2.0
    show hana shy at heroine_hana
    "Das Feuerwerk spiegelte sich im dunklen Meer. Hana sah nicht dorthin, sondern zu mir."
    a "Dann suche ich mit dir weiter. Auch wenn der Himmel mal bewölkt ist."
    "Ich nahm ihre Hand. Sie verschränkte unsere Finger, als hätte sie diesen Platz schon für uns aufgehoben."
    "Am nächsten Morgen begann Hana, im Café ihres Vaters eine kleine Wand für die Sternkarten einzurichten. Sie bat mich, die erste Karte gemeinsam mit ihr aufzuhängen."
    "Wir konnten nicht bestimmen, wohin das Café im Herbst ziehen würde. Aber wir fanden viele Gründe, einander wiederzusehen."
    centered "HANA — UNSER HIMMEL, UNSERE ZEIT"
    $ persistent.hana_clear = True
    $ persistent.cg_hana = True
    return

label ending_miki:
    scene bg night with dissolve
    play music "audio/bgm/PerituneMaterial_Gentle Theme_Piano.ogg" fadein 2.0
    show miki shy at heroine_miki
    e "Dann zeige ich dir auch die Seiten, auf denen ich nicht weiß, was ich sagen soll."
    "Sie legte den letzten Stern aus Papier in meine Hand. Dieses Mal war auf der Rückseite kein Spruch. Nur ihr Name, und meiner daneben."
    "Von da an mussten wir bei keinem Treffen den ganzen Weg füllen. Wir lachten, wenn uns danach war, und waren still, wenn es besser passte."
    "Manchmal war Nähe nicht ein großes Versprechen. Manchmal war sie ein Keks, den jemand für dich aufgehoben hatte."
    centered "MIKI — EIN PLATZ NEBEN DIR"
    $ persistent.miki_clear = True
    $ persistent.cg_miki = True
    return

label ending_sumi:
    scene bg night with dissolve
    play music "audio/bgm/PerituneMaterial_Hanagoyomi2_Piano.ogg" fadein 2.0
    show sumi shy at heroine_sumi
    r "Gut. Dann ist das der erste Plan, den ich ohne Antrag mache."
    "Ich hielt ihre Hand. Sumi wirkte überrascht, dass sie dabei lächelte, und hörte nicht mehr damit auf."
    "Am nächsten Tag füllten wir gemeinsam das Clubregister aus. Bei der Kontaktperson schrieb sie nicht den Namen ihres Vaters hinein, sondern meinen."
    "Die Zukunft war noch unentschieden. Zum ersten Mal machte ihr gerade das keine Angst."
    scene cg sumi with dissolve
    "Im Winter gingen wir nach dem Unterricht gemeinsam über den schneebedeckten Weg nach Hause. Sumi hielt meinen Ärmel fest, als könnte sie sich diesmal erlauben, nicht alles allein zu tragen."
    centered "SUMI — EINE ENTSCHEIDUNG FÜR UNS"
    $ persistent.sumi_clear = True
    $ persistent.cg_sumi = True
    return

label ending_goodbye:
    scene bg night with dissolve
    play music "audio/bgm/PerituneMaterial_Hanagoyomi2_Piano.ogg" fadein 2.0
    "Wir schauten dem Feuerwerk zu und sagten nichts, was wir nicht versprechen konnten."
    play sound "audio/sfx/ambience/fireworks_festival2.mp3"
    "Der Sommer endete. Der Club blieb. Manchmal trafen wir uns auf dem Dach, wenn das Wetter klar war."
    "Es war kein Anfang einer Romanze. Aber auch kein Ende einer Freundschaft."
    centered "EIN SOMMER, DER BLEIBT"
    return

label ending_true:
    scene bg observatory with fade
    play music "audio/bgm/PerituneMaterial_Memories_loop.ogg" fadein 2.0
    "Ein Jahr später standen wir wieder auf dem Dach. Hana hatte eine Karte aus dem Café mitgebracht. Miki hatte Sterne gebacken. Sumi hatte die Genehmigung in dreifacher Ausfertigung."
    "Die Sternwarte war nicht mehr nur mein Versuch, eine Erinnerung festzuhalten. Sie war ein Ort geworden, den wir gemeinsam mit neuen Schülern teilten."
    scene cg true with dissolve
    show hana happy at title_hana
    show miki happy at title_miki
    show sumi happy at title_sumi
    "Über der Bucht ging der erste Frühlingsstern auf. Drei Stimmen lachten hinter mir. Ich konnte die Stimme meiner Mutter in keiner davon hören. Und zum ersten Mal musste ich das auch nicht."
    n "Ich glaube, ich weiß jetzt, warum du mich hierhergebracht hast."
    "Der Himmel war groß genug für das, was vergangen war, und für alles, was noch kommen konnte."
    centered "TRUE ENDING — DER HIMMEL BLEIBT"
    $ persistent.true_clear = True
    $ persistent.cg_true = True
    return



