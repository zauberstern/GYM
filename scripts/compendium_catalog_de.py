"""
Bespoke, 100% original transformative knowledge catalog for all 61 Deutsch (GER-402)
compendium resources across A1/A2, B1, B2/C1 Beruf, Audio Courses, Grammar/Vocab,
and German Literature & History. Zero verbatim exercises, zero shadow-library tags.
"""

from __future__ import annotations

# Ordered specific-first rules; every single one of the 61 local Deutsch books matches a tailored profile.
DE_CATALOG: list[dict] = [
    # --- LITERATURE & HISTORY (High-Register Bildungsdeutsch & Pre-20th-Century Roots) ---
    {
        "match": "der lange weg nach westen - deutsche geschichte i",
        "title": "Der lange Weg nach Westen — Band I: Vom Ende des Alten Reiches bis zum Untergang der Weimarer Republik",
        "authors": "Heinrich August Winkler",
        "level": "C1–C2 (Bildungsdeutsch & Historiography)",
        "role": "Monumental synthesis of 19th-century German statecraft, 1848 Paulskirche & constitutional thought",
        "problem": [
            "Learners plateauing at B2/C1 business German lack the historical-political vocabulary, nominalized syntax (*Nominalstil*), and cultural depth needed to hold salon-level discourse on German constitutional and intellectual history.",
        ],
        "solution": [
            "**Primary Historiographical Immersion:** Absorb high-register academic prose (*Bildungssprache*) covering the dissolution of the Holy Roman Empire (1806), the Prussian Reforms (Stein-Hardenberg), the 1848 Frankfurt Paulskirche parliament, and Bismarck's Reichsgründung (1871) — directly feeding *Der Frankfurter Salon* commentary.",
        ],
        "tradeoffs": [
            ("Long-Form Academic Historiography (1,200+ pp.)", "Builds effortless C2 reading stamina, nuanced political idiom, and intellectual authority.", "Dense passive/participial clauses overwhelm learners below solid B2+.", "Read selectively by thematic epoch (1806–1871 Golden Age) alongside active shadow-summarizing."),
        ],
        "units": [
            "1806 & Das Ende des Alten Reiches (Reichsdeputationshauptschluss)",
            "Preußische Reformen, Humboldtsche Bildungsidee & Befreiungskriege",
            "Vormärz & die Frankfurter Paulskirche 1848/49",
            "Reichsgründung 1871, Verfassungskonflikt & Kulturkampf",
            "Synthese: Historische Parallelen zur modernen europäischen Ordnung",
        ],
        "qa": [
            ("Why is the 1848 Frankfurt Paulskirche parliament a cornerstone reference for posh historical commentary in Frankfurt?",
             "It was the first freely elected all-German parliament—drafting the Paulskirchenverfassung with fundamental civil rights—making Frankfurt the historical cradle of German constitutionalism."),
        ],
    },
    {
        "match": "der lange weg nach westen - deutsche geschichte ii",
        "title": "Der lange Weg nach Westen — Band II: Vom 'Dritten Reich' bis zur Wiedervereinigung",
        "authors": "Heinrich August Winkler",
        "level": "C1–C2 (Modern Institutional Literacy)",
        "role": "Historical reference for understanding contemporary German civic taboos & institutional memory",
        "problem": [
            "Without understanding how modern German civic norms, federalism, and rhetorical taboos evolved, an outsider misreads contemporary German public discourse.",
        ],
        "solution": [
            "**Contextual Awareness Without Mimicking Modern Clichés:** Study institutional vocabulary (*Grundgesetz*, *Rechtsstaat*, *Föderalismus*, *Soziale Marktwirtschaft*) strictly as background literacy to navigate modern German culture with precision while keeping personal rhetoric anchored in pre-20th-century classical philosophy.",
        ],
        "tradeoffs": [
            ("Reference-Only Modern History Reading", "Prevents cultural faux pas and sharpens C2 journalistic comprehension.", "Too heavy for daily conversational drills; outside the classical pre-1914 aesthetic focus.", "Consult selectively for institutional terminology; prioritize Band I & Classical Philosophy for voice."),
        ],
        "units": [
            "Verfassungsrechtliche Begriffe & Föderalismus-Lexikon",
            "Wirtschaftswunder, Ordoliberalismus & Soziale Marktwirtschaft",
            "Kulturelle Diskurslinien & Erinnerungskultur verstehen",
            "C2-Argumentationsstrukturen in der historischen Essayistik",
        ],
        "qa": [
            ("What distinguishes German *Ordoliberalismus* (Freiburg School) from Anglo-American laissez-faire?",
             "Ordoliberalism argues that free markets are not self-sustaining—they require a strong, rules-based legal framework (*Ordnungspolitik*) to prevent monopolies and preserve competition."),
        ],
    },
    {
        "match": "das deutsche kaiserreich",
        "title": "Das Deutsche Kaiserreich 1871–1918",
        "authors": "Hans-Ulrich Wehler",
        "level": "C1–C2 (Socio-Economic History & Industrial Mastery)",
        "role": "Analytical deep dive into Germany's 19th-century scientific, industrial & bureaucratic ascent",
        "problem": [
            "Superficial cultural stereotypes miss the exact institutional mechanisms — technical universities (*Technische Hochschulen*), precision guilds, railway logistics, and chemical/optical research labs — that forged the German engineering ethos.",
        ],
        "solution": [
            "**Institutional & Structural Analysis:** Study Wehler's *Gesellschaftsgeschichte* lexicon (industrialization, *Bildungsbürgertum*, *Beamtentum*, scientific infrastructure) to ground modern engineering and productivity commentary in verifiable 19th-century history.",
        ],
        "tradeoffs": [
            ("Structural Social-History Prose (Wehler)", "Unmatched precision in sociological and economic German (*Wirtschafts- und Sozialgeschichte*).", "Heavy theoretical framing (*Sonderweg* thesis) requires critical reading alongside counter-perspectives.", "Cross-compare with classical biographies (Humboldt, Siemens, Gauss) for balanced nuance."),
        ],
        "units": [
            "Gründerzeit, Industrialisierung & Technischer Aufstieg",
            "Bildungsbürgertum, Universitäten & Wissenschaftsethos",
            "Verwaltung, Logistik & Rechtsstaatliche Organisation",
            "Kulturelle Spannungen der Jahrhundertwende & Essay-Synthese",
        ],
        "qa": [
            ("What does the German sociological term *Bildungsbürgertum* denote?",
             "The 19th-century educated upper-middle class whose social standing derived from classical humanistic education, university credentials, and cultural literacy rather than aristocratic birth or mere wealth."),
        ],
    },
    {
        "match": "die germanen",
        "title": "Die Germanen: Geschichte und Mythos",
        "authors": "Norbert F. Pötzl",
        "level": "B2–C1 (Essayistic Cultural History)",
        "role": "Separating Roman historiography (Tacitus) from 19th-century romantic myth-making",
        "problem": [
            "Popular culture conflates historical antiquity with 19th-century nationalist romanticism; educated German readers instantly spot shallow mythologizing.",
        ],
        "solution": [
            "**Accessible High-Register Feuilleton German:** Master journalistic-historical prose (*Spiegel*-style storytelling) analyzing Roman-Germanic contact, archaeology, and how Tacitus's *Germania* was later reinterpreted.",
        ],
        "tradeoffs": [
            ("Narrative Non-Fiction / Feuilleton Style", "Far more readable than academic monographs; bridges B2 to C1 smoothly.", "Lighter on primary-source footnotes than university historiography.", "Ideal bridge text for rapid extensive reading + audio-shadowing."),
        ],
        "units": [
            "Antike Quellenkritik: Caesar, Tacitus & die *Germania*",
            "Limes, Handel & Kultureller Austausch mit Rom",
            "Mythenbildung im 19. Jahrhundert vs. Archäologische Befunde",
            "Feuilleton-Wortschatz & Elegante Ironie im Deutschen",
        ],
        "qa": [
            ("Why is Tacitus's *Germania* read cautiously by modern historians?",
             "Tacitus never visited Germania; he used an idealized portrait of Germanic tribes partly as a rhetorical mirror to critique perceived Roman moral decadence."),
        ],
    },
    {
        "match": "duden allgemeinbildung deutsche geschichte",
        "title": "Duden Allgemeinbildung: Deutsche Geschichte",
        "authors": "Alexander Emmerich / Dudenredaktion",
        "level": "B2–C1 (Structured Cultural Literacy)",
        "role": "Concise chronological reference of German epochs, ideas & turning points",
        "problem": [
            "Diving straight into 1,200-page monographs without a chronological mental map causes learners to lose the macro-narrative.",
        ],
        "solution": [
            "**High-Signal Epoch Scaffolding:** Build a crisp timeline from the Holy Roman Empire, Reformation, Enlightenment (*Aufklärung*), Weimar Classicism (Goethe/Schiller), and 1848 onward in clear, idiomatic *Standarddeutsch*.",
        ],
        "tradeoffs": [
            ("Encyclopedic Overview Format", "Rapid mental-map construction; dense with high-frequency cultural allusions.", "Compressed treatment sacrifices deep primary-source nuance.", "Use as a chronological index before diving into Winkler, Kant, or Goethe."),
        ],
        "units": [
            "Mittelalter, Hanse & das Heilige Römische Reich",
            "Humanismus, Buchdruck (Gutenberg) & Aufklärung",
            "Weimarer Klassik, Romantik & Idealismus",
            "19. Jahrhundert: Industrialisierung, Wissenschaft & Verfassung",
        ],
        "qa": [
            ("Why is Johannes Gutenberg's Mainz printing press (c. 1450) pivotal to the German language itself?",
             "Mass printing accelerated the standardization of *Neuhochdeutsch* across fragmented German territories, laying the foundation for a shared literary and philosophical public sphere."),
        ],
    },
    {
        "match": "im westen nichts neues",
        "title": "Im Westen nichts Neues",
        "authors": "Erich Maria Remarque",
        "level": "B2–C1 (Literary Prose & Emotional Register)",
        "role": "Masterclass in spare, unadorned literary German prose and syntactic rhythm",
        "problem": [
            "Textbook German trains stiff, transactional sentences; learners rarely feel the cadence, understatement, and emotional economy of great German prose.",
        ],
        "solution": [
            "**Extensive Literary Reading (Krashen i+1):** Absorb Remarque's stark, present-tense immediacy, sensory verbs, and psychological precision to calibrate prose rhythm and register sensitivity.",
        ],
        "tradeoffs": [
            ("Canonical Literary Fiction", "Rich idiomatic verbs and unmatched narrative pacing.", "Contains archaic/military colloquialisms not used in corporate Frankfurt settings.", "Mine sensory verbs and sentence cadence; do not copy period slang into business speech."),
        ],
        "units": [
            "Erzählperspektive, Präsens-Rhythmus & Sprachliche Sparsamkeit",
            "Sinnliche Verben & Präzise Zustandsbeschreibungen",
            "Registerwechsel: Umgangssprache vs. Reflexive Innenschau",
            "Literarische Stilkritik & Mündliche Zusammenfassung (C1)",
        ],
        "qa": [
            ("What stylistic effect does Remarque achieve by writing large passages in the historical present tense (*Präsens*)?",
             "It collapses narrative distance, creating relentless immediacy and stripping away retrospective heroism."),
        ],
    },
    {
        "match": "napoleon und die deutschen",
        "title": "Spiegel Geschichte: Napoleon und die Deutschen",
        "authors": "Spiegel Verlag",
        "level": "B2–C1 (Magazine Historiography & Feuilleton)",
        "role": "Crisp essayistic analysis of 1800–1815 — the crucible of modern German law, education & identity",
        "problem": [
            "Understanding why Germany developed its unique federal, administrative, and Humboldtian university culture requires grasping the 1806–1815 shock of Napoleonic reform.",
        ],
        "solution": [
            "**Journalistic Precision:** Read short, self-contained historical essays exploring the *Code Civil* in the Rhineland, the collapse of the *Altes Reich*, Goethe's encounter with Napoleon, and the Prussian Reform Era.",
        ],
        "tradeoffs": [
            ("Curated Magazine Essay Format", "Bite-sized 15-minute articles ideal for daily C1 reading + podcast-style retelling.", "Editorialized framing; less exhaustive than academic monographs.", "Perfect source for *Philosophisches Intermezzo* anecdotes."),
        ],
        "units": [
            "1806: Das Ende des Alten Reiches & der Rheinbund",
            "Code Civil, Rechtsreformen & Modernisierung der Verwaltung",
            "Goethe, Humboldt & die Geistige Antwort auf die Krise",
            "Wiener Kongress 1815 & die Neuordnung Europas",
        ],
        "qa": [
            ("How did Napoleon's *Code Civil* leave a lasting institutional mark on western Germany (including the Rhine-Main region)?",
             "It introduced equality before the law, civil marriage, secular administration, and modern commercial codes—accelerating legal modernization decades before unification."),
        ],
    },
    {
        "match": "learning german through storytelling",
        "title": "Learning German Through Storytelling (Dino lernt Deutsch Detective Series)",
        "authors": "André Klein",
        "level": "A2–B1 (Graded Extensive Reading)",
        "role": "Low-friction comprehensible input (i+1) bridging A2 grammar to effortless reading flow",
        "problem": [
            "Jumping from A2 textbooks straight to newspapers triggers dictionary fatigue (looking up 15 words per page), killing reading momentum and implicit vocabulary acquisition.",
        ],
        "solution": [
            "**Graded Comprehensible Input (Nation's 98% Lexical Coverage Rule):** Read engaging, culturally grounded detective novellas set in German cities to internalize high-frequency conversational idioms, separable verbs, and word order automatically.",
        ],
        "tradeoffs": [
            ("Graded Detective Readers", "Builds reading speed, confidence, and natural colloquial collocations effortlessly.", "Limited to A2–B1 register; will not train C1/C2 nominal style or formal debate.", "Blitz through in Weeks 1–3 for fluency momentum, then graduate to *Erkundungen* and Feuilleton."),
        ],
        "units": [
            "Extensive Reading Without Dictionary Interruption",
            "Separable Verbs & Conversational Modal Particles (`doch`, `mal`, `halt`, `eben`)",
            "Everyday Urban Idioms & Regional Cultural Cues",
            "Active Output: 2-Minute Spoken Chapter Retelling",
        ],
        "qa": [
            ("Why does Paul Nation's reading research emphasize ~98% known-word coverage for extensive reading?",
             "When >2% of words are unknown, working memory shifts from narrative comprehension to decoding, blocking implicit acquisition of syntax and collocations."),
        ],
    },
    {
        "match": "250 rätsel|250 ra",
        "title": "PONS: 250 Rätsel Deutsch als Fremdsprache",
        "authors": "PONS Verlag",
        "level": "A2–B2 (Active Lexical Retrieval & Wordplay)",
        "role": "Gamified lateral-thinking puzzles for deep semantic network encoding",
        "problem": [
            "Passive flashcard recognition ('I recognize this word when I see it') fails to build productive recall or sensitivity to German compound-word logic and puns.",
        ],
        "solution": [
            "**Elaborative Retrieval Practice:** Force active recall of synonyms, antonyms, idioms, and compound nouns (*Komposita*) through low-stress lateral puzzles during recovery blocks.",
        ],
        "tradeoffs": [
            ("Puzzle-Based Lexical Drills", "High retention via the Generation Effect and playful engagement.", "Unstructured; cannot replace systematic CEFR grammar or listening comprehension.", "Use strictly as 10-minute high-ROI active recall warm-ups."),
        ],
        "units": [
            "Komposita-Logik & Wortbildungs-Rätsel",
            "Redewendungen, Synonyme & Bedeutungsnuancen",
            "Grammatik-Logik im Kontext",
        ],
        "qa": [
            ("How does German *Komposita* (compound noun) gender always work?",
             "The grammatical gender and plural form of any German compound noun are *always* determined by its final component (*Grundwort*) — e.g., *die* Zeit + *der* Geist → *der* Zeitgeist."),
        ],
    },
    # --- AUDIO COURSES ---
    {
        "match": "pimsleur",
        "title": "Pimsleur German Levels I–III + Plus (Audio Spaced-Recall Course)",
        "authors": "Paul Pimsleur / Simon & Schuster Audio",
        "level": "A1–B1 (Phonological & Prosodic Reflexes)",
        "role": "Graduated-interval spoken recall for automatic pronunciation and syntax reflexes",
        "problem": [
            "Reading-heavy learners translate English sentences word-by-word in their head and freeze when a native speaker replies at natural speed.",
        ],
        "solution": [
            "**Graduated Interval Recall + Back-Chaining Pronunciation:** Train ear-to-mouth phonological loops during commutes/walks, hardwiring German vowel length, umlauts (`ü`/`ö`), uvular `R`, and V2/verb-final reflexes without visual English crutches.",
        ],
        "tradeoffs": [
            ("Pure Audio Graduated Recall (Pimsleur)", "Unmatched for accent calibration, prosody, and automatic polite speech reflexes.", "Very small total vocabulary (~1,500 words) and zero reading/writing or C1/C2 abstraction.", "Use exclusively during hands-free walking/commute slots in Weeks 1–4, then switch to German podcasts/audiobooks."),
        ],
        "units": [
            "Phonetic Calibration: Umlauts, Ich/Ach-Laut & Word Stress",
            "Automatic V2 Word Order & Formal *Sie* Register",
            "Core Conversational Survival & Polite Request Patterns",
            "Transition to Shadowing Native Broadcasts (DLF / ARTE)",
        ],
        "qa": [
            ("What phonological distinction separates the German *Ich-Laut* [ç] from the *Ach-Laut* [x]?",
             "*Ach-Laut* [x] follows back vowels (`a, o, u, au` — e.g., *Buch, Nacht*), whereas *Ich-Laut* [ç] follows front vowels (`i, e, ä, ö, ü, ei, eu`) or consonants (`l, n, r` — e.g., *ich, recht, durch*)."),
        ],
    },
    {
        "match": "linguaphone",
        "title": "Linguaphone German Complete Audio & Dialogue Course",
        "authors": "Linguaphone Institute",
        "level": "A2–B2 (Dialogue Shadowing & Prosody)",
        "role": "Classic full-sentence situational audio dialogues for intensive shadowing (Arguelles method)",
        "problem": [
            "Isolated vocabulary drills fail to train natural German sentence melody (*Satzmelodie*), intonation contours, and multi-turn conversational flow.",
        ],
        "solution": [
            "**Shadowing & Scriptorium Discipline:** Shadow native studio dialogues aloud while walking to absorb full clause rhythms, polite social formulas, and natural connected speech.",
        ],
        "tradeoffs": [
            ("Classic Studio Dialogue Audio", "Crystal-clear articulation and structured narrative progression.", "Some mid/late-20th-century everyday scenarios feel slightly dated—though actually fits a classic gentlemanly register.", "Pair with contemporary Deutschlandfunk / Frankfurter Allgemeine podcasts for modern idiom."),
        ],
        "units": [
            "Intonation & Satzmelodie Calibration",
            "High-Frequency Everyday & Social Dialogues",
            "Blind Listening → Transcript Verification → Shadowing Loop",
        ],
        "qa": [
            ("Why is simultaneous shadowing superior to passive background listening for accent reduction?",
             "Shadowing forces real-time phonological perception-production coupling, engaging motor-speech feedback loops that passive listening leaves dormant."),
        ],
    },
    # --- B2 / C1 BERUF & EXAM PREP ---
    {
        "match": "erkundungen c1|kontext c1",
        "title": "Erkundungen C1: Deutsch als Fremdsprache",
        "authors": "Anne Buscha, Susanne Raven & Gisela Linthout (Schubert-Verlag)",
        "level": "C1 (Academic, Professional & Intellectual Mastery)",
        "role": "The gold-standard rigorous C1 coursebook for dense syntax, nominalization & precision",
        "problem": [
            "Most commercial DaF books dilute C1 into light magazine topics; learners hit a brick wall on Goethe C1/C2, TestDaF, and German executive/academic writing because they haven't mastered *Nominalisierung*, *Funktionsverbgefüge*, and *Konjunktiv I*.",
        ],
        "solution": [
            "**High-Density C1 Structural Precision:** Drill complex participial attributes (*Linksattribute*), indirect speech (*Konjunktiv I*), modal-verb epistemic shades (*er dürfte/müsste/soll*), and nuanced argumentation across science, history, and society.",
        ],
        "tradeoffs": [
            ("Schubert-Verlag *Erkundungen* Rigor", "Highest grammatical density and intellectual seriousness in the DaF market; directly prepares for C1→C2.", "Steep cognitive load and dense layout; assumes strong B2 foundation.", "Pair every grammar unit with 10-minute spoken monologue production to convert explicit rules into fluent speech."),
        ],
        "units": [
            "Komplexe Satzverbindungen & Kausale/Konzessive Nuancen",
            "Nominalstil vs. Verbalstil (Präzise Transformationen)",
            "Funktionsverbgefüge (*in Betracht ziehen*, *zur Verfügung stellen*)",
            "Konjunktiv I (Indirekte Rede) & Epistemische Modalverben",
            "Partizipialattribute & Akademische Textproduktion",
            "Erörterung, Kritik & Nuancierte Mündliche Stellungnahme",
        ],
        "qa": [
            ("How does *Konjunktiv I* function in educated German journalism and commentary?",
             "It marks reported speech neutrally without endorsing or doubting the claim (e.g., *Er sagte, die Lage sei stabil*). When Konjunktiv I matches Indikativ (e.g., 3rd person plural *sie haben*), German falls back to *Konjunktiv II* (*sie hätten*)."),
        ],
    },
    {
        "match": "erkundungen deutsch als fremdsprache b2",
        "title": "Erkundungen B2: Deutsch als Fremdsprache (Kompakt / Integriert)",
        "authors": "Anne Buscha, Susanne Raven & Szilvia Szita (Schubert-Verlag)",
        "level": "B2 (Upper-Intermediate Precision & Beruf)",
        "role": "Rigorous B2 bridge from everyday German to professional & intellectual fluency",
        "problem": [
            "Learners stuck at B1 rely on repetitive `weil`/`aber`/`und` clauses and basic verbs, sounding juvenile in German engineering and finance workplaces.",
        ],
        "solution": [
            "**Systematic B2 Syntactic Upgrade:** Master two-part connectors (*zwar... aber*, *weder... noch*, *je... desto*), passive alternatives (*sich lassen*, *-bar*), subjective modal verbs, and structured professional argumentation.",
        ],
        "tradeoffs": [
            ("Intensive Grammar-Forward B2 Coursebook", "Eliminates fossilized B1 errors rapidly and builds rock-solid B2 Beruf/C1 foundations.", "Can feel dry if done purely as fill-in-the-blank worksheets.", "Convert every grammar table into spoken micro-debates and FSRS cloze cards."),
        ],
        "units": [
            "Zweiteilige Konnektoren & Präzise Textkohärenz",
            "Passiv & Passiversatzformen in Fach- und Geschäftstexten",
            "Verben mit Präpositionalergänzungen & Feste Wendungen",
            "Konjunktiv II (Höflichkeit, Hypothese & Irrealis)",
            "Berufliche Kommunikation, Beschwerden & Strukturierte Vorträge",
        ],
        "qa": [
            ("Name three high-register German *Passiversatzformen* (passive alternatives) used in technical and executive writing.",
             "(1) `sich lassen + Infinitiv` (*Das Problem lässt sich lösen*), (2) `sein + zu + Infinitiv` (*Die Frist ist einzuhalten*), and (3) adjectives in `-bar/-lich` (*Das System ist skalierbar*)."),
        ],
    },
    {
        "match": "kontext b2",
        "title": "Kontext B2: Deutsch als Fremdsprache (Kursbuch & Übungsbuch)",
        "authors": "Stefanie Dengler, Ute Koithan, Tanja Mayr-Sieber & Helen Schmitz (Klett)",
        "level": "B2 (Communicative & Professional Fluency)",
        "role": "Modern Klett B2 syllabus balancing authentic discourse, listening & structured writing",
        "problem": [
            "Pure grammar books train accuracy without communicative fluency, leaving learners slow to react in real German meetings and debates.",
        ],
        "solution": [
            "**Balanced Four-Skill B2 Progression:** Integrate authentic listening comprehension, workplace/cultural topics, structured mediation (*Sprachmittlung*), and exam-aligned writing tasks.",
        ],
        "tradeoffs": [
            ("Communicative Classroom-Style Textbook (Klett)", "Well-paced, modern vocabulary, strong listening/speaking prompts.", "Less dense per page than *Erkundungen*; some group exercises require solo adaptation.", "Adapt partner exercises into timed 3-minute solo voice recordings + self-critique."),
        ],
        "units": [
            "Argumentations- und Diskussionsstrategien (B2)",
            "Hörverstehen: Vorträge, Interviews & Alltagsdebatten",
            "Berufliche Korrespondenz & Formelle Stellungnahmen",
            "Grammatik-Vertiefung im Kommunikativen Kontext",
        ],
        "qa": [
            ("What is the German word-order rule when a subordinate clause (*Nebensatz*) precedes the main clause (*Hauptsatz*)?",
             "The entire subordinate clause occupies Position 1 of the main clause, so the main clause begins immediately with its conjugated finite verb (*Verb-Verb-Stellung*: *Obwohl es regnet, gehen wir spazieren*)."),
        ],
    },
    {
        "match": "sicher! aktuell b2",
        "title": "Sicher! Aktuell B2.1",
        "authors": "Michaela Perlmann-Balme, Susanne Schwalb & Magdalena Matussek (Hueber)",
        "level": "B2.1 (Modular Four-Skill Consolidation)",
        "role": "Modular Hueber B2 coursebook cleanly separating Reading, Listening, Writing, Speaking & Grammar",
        "problem": [
            "Learners often have asymmetric profiles (e.g., B2 reading but A2+ speaking/writing) and waste time redoing skills they already mastered.",
        ],
        "solution": [
            "**Skill-Modular Architecture:** Target weak skills directly via Hueber's dedicated *Lesen / Hören / Schreiben / Sprechen / Grammatik* modules with explicit discourse markers.",
        ],
        "tradeoffs": [
            ("Skill-Modular Hueber Layout", "Easy to cherry-pick high-ROI speaking/writing modules without linear bloat.", "B2.1 covers only the first half of B2; requires B2.2 / *Erkundungen B2* for full coverage.", "Use selectively for targeted writing & speaking templates."),
        ],
        "units": [
            "Lesestrategien: Globales, Selektives & Detailliertes Verstehen",
            "Hörstrategien & Notizentechnik bei Vorträgen",
            "Textbausteine für Formelle E-Mails & Leserbriefe",
            "Strukturierte Mündliche Präsentationen & Rückfragen",
        ],
        "qa": [
            ("How does German *TeKaMoLo* govern adverbial ordering in the *Mittelfeld*?",
             "In neutral word order, adverbials follow Temporal (wann?) → Kausal (warum?) → Modal (wie?) → Lokal (wo/wohin?) — deviations are deliberate emphasis (*Fokus*)."),
        ],
    },
    {
        "match": "schreibtraining deutsch",
        "title": "Schreibtraining Deutsch für den Beruf B2",
        "authors": "Nicole Fernandes",
        "level": "B2 Beruf (Executive & Workplace Writing)",
        "role": "High-ROI tactical drill book for crisp, polite, idiomatic German business correspondence",
        "problem": [
            "Direct English-to-German translations in workplace emails sound either bluntly rude or awkwardly robotic, damaging professional credibility in DACH organizations.",
        ],
        "solution": [
            "**Genre-Specific Redemittel & Register Control:** Master exact German workplace text types — formal inquiries, escalations, diplomatic refusals, meeting minutes (*Protokolle*), and project status briefs — using authentic *Konjunktiv II* politeness and crisp openings/closings.",
        ],
        "tradeoffs": [
            ("Focused Workplace Writing Trainer", "Immediately upgrades real-world Frankfurt job/client emails and telc B2 Beruf exam scores.", "Narrowly scoped to transactional business genres; not for philosophical essays.", "Combine with *Erkundungen C1* for intellectual/editorial writing."),
        ],
        "units": [
            "Register & Höflichkeitsstrategien im Deutschen Geschäftsleben",
            "Anfragen, Angebote, Reklamationen & Diplomatische Absagen",
            "Protokolle, Berichte & Strukturierte Stellungnahmen",
            "Textkohärenz, Konnektoren & Fehlervermeidung unter Zeitdruck",
        ],
        "qa": [
            ("Why is translating English 'I want you to send the report' literally as *Ich will, dass Sie den Bericht schicken* a major workplace faux pas in German?",
             "*Ich will* sounds demanding/childish in professional German; diplomatic business German uses *Konjunktiv II* or softeners: *Könnten Sie mir bitte den Bericht zukommen lassen?* or *Ich wäre Ihnen dankbar, wenn...*"),
        ],
    },
    {
        "match": "testdaf",
        "title": "TestDaF Musterprüfung 4 (Academic German Exam Simulation)",
        "authors": "TestDaF-Institut / Hueber Verlag",
        "level": "B2–C1 (TDN 4–5 Academic Exam Benchmarking)",
        "role": "Timed, high-pressure simulation for graph description, academic listening & synthesis",
        "problem": [
            "Learners overestimate their real proficiency until tested under strict clock constraints on chart interpretation, academic lectures, and rapid oral synthesis.",
        ],
        "solution": [
            "**Exam-Calibrated Diagnostic Benchmarking:** Practice TestDaF's signature tasks — describing statistical charts (*Grafikbeschreibung*), weighing pros/cons academically, and delivering 2-minute timed oral arguments.",
        ],
        "tradeoffs": [
            ("Official-Format Mock Exam", "Provides brutally honest objective scoring against CEFR B2–C1 standards.", "Pure testing without prior input causes frustration rather than skill growth.", "Use strictly as timed milestone exams (Days 30, 60, 90) paired with error-log analysis."),
        ],
        "units": [
            "Leseverstehen: Wissenschaftliche Kurztexte & Argumentationslogik",
            "Hörverstehen: Hochschul-Dialoge, Interviews & Fachvorträge",
            "Schriftlicher Ausdruck: Grafikbeschreibung & Pro-Contra-Erörterung",
            "Mündlicher Ausdruck: Zeitgesteuerte Stellungnahmen (TDN 4–5)",
        ],
        "qa": [
            ("What four structural moves define a high-scoring German *Grafikbeschreibung*?",
             "(1) Topic, source & measurement unit (*Die Grafik zeigt...*), (2) Extremes & dominant trend (*Auffällig ist...*), (3) Comparative contrast (*Im Gegensatz dazu...*), and (4) Synthesis/implication (*Zusammenfassend lässt sich festhalten...*)."),
        ],
    },
    # --- B1 BRIDGE ---
    {
        "match": "kontext b1",
        "title": "Kontext B1+: Kursbuch & Übungsbuch",
        "authors": "Anna Pilaski, Helen Schmitz, Ute Koithan & Tanja Mayr-Sieber (Klett)",
        "level": "B1+ (Upper-Intermediate Bridge)",
        "role": "Accelerated B1+ bridge eliminating A2/B1 bottlenecks before B2 Beruf",
        "problem": [
            "The jump from A2 survival German to B2 professional German is the steepest cliff in CEFR; skipping B1+ connectors and relative clauses leaves permanent syntactic holes.",
        ],
        "solution": [
            "**Structured B1+ Consolidation:** Lock in subordinate clauses (*obwohl*, *während*, *falls*, *damit* vs. *um...zu*), relative clauses in all four cases, *Präteritum* narrative fluency, and *Plusquamperfekt*.",
        ],
        "tradeoffs": [
            ("B1+ Bridge Coursebook", "Smoothly closes the notorious A2→B2 gap with modern audio/text tasks.", "Too slow if completed exercise-by-exercise; best used diagnostically.", "Test out of known chapters; drill only weak B1+ structures at 2× pace."),
        ],
        "units": [
            "Nebensätze & Konnektoren (*obwohl, während, damit, um...zu*)",
            "Relativsätze in Nominativ, Akkusativ, Dativ & Genitiv",
            "Präteritum & Plusquamperfekt in Erzählungen und Berichten",
            "Meinungsäußerung, Diskussion & Alltags-Berufs-Übergang",
        ],
        "qa": [
            ("When must you use *damit* instead of *um ... zu* for expressing purpose in German?",
             "Use *um ... zu + Infinitiv* when the main clause and purpose clause share the **same subject**; use *damit* when the subjects are **different** (*Ich erkläre es klar, damit er es versteht*)."),
        ],
    },
    {
        "match": "prüfung express|zuwanderer",
        "title": "Prüfung Express: Deutsch-Test für Zuwanderer (A2–B1)",
        "authors": "Franziska Bader",
        "level": "A2–B1 (Rapid Diagnostic Exam Benchmark)",
        "role": "Fast-track A2→B1 exam verification for everyday & civic German",
        "problem": [
            "Uncertainty about whether A2/B1 basics are genuinely solid leads to either over-studying basics or prematurely stalling in B2.",
        ],
        "solution": [
            "**Rapid Diagnostic Calibration:** Complete timed mock tasks for listening, reading, semi-formal letters, and picture-based speaking to confirm B1 readiness in 48 hours.",
        ],
        "tradeoffs": [
            ("Condensed Exam Express Guide", "Ultra-fast diagnostic signal with minimal fluff.", "Focused on civic/everyday B1; zero professional C1/C2 depth.", "Use once as a Week-2 gate check, then archive."),
        ],
        "units": [
            "Hör- und Leseverstehen im Alltagskontext",
            "Halbformelle Briefe & Alltägliche Mitteilungen",
            "Mündliche Bildbeschreibung & Gemeinsames Planen",
        ],
        "qa": [
            ("What greeting/closing pair distinguishes a semi-formal German letter (*Liebe/r...*) from a formal one (*Sehr geehrte...*)?",
             "Formal: *Sehr geehrte Damen und Herren,* ... *Mit freundlichen Grüßen*; Semi-formal: *Liebe/r [Vorname],* or *Hallo [Vorname],* ... *Viele Grüße* / *Herzliche Grüße*."),
        ],
    },
    {
        "match": "perspektive deutsch",
        "title": "Perspektive Deutsch: Kommunikation am Arbeitsplatz (A2–B1)",
        "authors": "Lourdes Ros & Susanne Kalender",
        "level": "A2–B1 (Workplace Foundation)",
        "role": "Early workplace vocabulary, phone calls, scheduling & office etiquette",
        "problem": [
            "General A2/B1 courses teach ordering coffee and vacations, leaving engineers unable to handle basic German office logistics, stand-ups, or phone calls.",
        ],
        "solution": [
            "**Early Professional Lexical Injection:** Introduce German workplace routines, polite interruptions, scheduling, and basic technical/office phrasing early in the B1 phase.",
        ],
        "tradeoffs": [
            ("Workplace-Focused B1 Workbook", "High immediate practical ROI for living and working in Frankfurt.", "Lower lexical ceiling than B2/C1 Beruf texts.", "Use as a rapid 1-week vocabulary sprint before *Schreibtraining B2*."),
        ],
        "units": [
            "Büroalltag, Terminvereinbarung & Höfliche Telefonate",
            "Aufgabenverteilung, Rückfragen & Missverständnisse klären",
            "Kurze Interne E-Mails & Arbeitsabläufe beschreiben",
        ],
        "qa": [
            ("How do you politely ask someone to repeat or slow down on a German work call without sounding flustered?",
             "*Entschuldigung, die Verbindung war kurz gestört — könnten Sie den letzten Punkt bitte noch einmal kurz wiederholen?*"),
        ],
    },
    # --- GRAMMAR & VOCABULARY SPECIALISTS ---
    {
        "match": "deutsche grammatik (de gruyter",
        "title": "Deutsche Grammatik (De Gruyter Lexikon)",
        "authors": "Elke Hentschel",
        "level": "C1–C2 (Linguistic Reference Lexicon)",
        "role": "Authoritative academic linguistic reference for subtle syntactic & morphological edge cases",
        "problem": [
            "Simplified learner grammars give 'rules of thumb' that break on real C2 literature, leaving analytical learners frustrated by apparent exceptions.",
        ],
        "solution": [
            "**First-Principles Linguistic Precision:** Consult exact grammatical definitions (*Valenz*, *Topologisches Feldermodell*, *Modalpartikeln*, *Kasusrektion*) whenever a subtle C1/C2 construction resists textbook heuristics.",
        ],
        "tradeoffs": [
            ("Academic Linguistic Lexicon (De Gruyter)", "Unrivaled precision and zero hand-waving; ideal for analytical minds.", "Reference dictionary, NOT a sequential study book—reading cover-to-cover kills fluency.", "Use strictly as an on-demand lookup oracle for deep grammar questions."),
        ],
        "units": [
            "Topologisches Feldermodell (Vorfeld, Linke Klammer, Mittelfeld, Rechte Klammer, Nachfeld)",
            "Verbvalenz, Kasusrektion & Tiefenstruktur",
            "Modalpartikeln & Pragmatische Abtönung",
            "Wortbildung, Komposition & Derivation",
        ],
        "qa": [
            ("What is the German *Satzklammer* (sentence bracket) in the Topological Field Model?",
             "In a main clause, the conjugated verb sits in the *Linke Satzklammer* (Position 2) while the non-finite verb/prefix sits in the *Rechte Satzklammer* (clause end), enclosing the *Mittelfeld* — e.g., *Ich [habe] gestern in Frankfurt ein Buch [gelesen]*."),
        ],
    },
    {
        "match": "deutsche grammatik verstehen und unterrichten",
        "title": "Deutsche Grammatik verstehen und unterrichten",
        "authors": "Matthias Granzow-Emden",
        "level": "B2–C2 (Conceptual Grammar Architecture)",
        "role": "System-level explanation of *why* German syntax works as a coherent architecture",
        "problem": [
            "Rote memorization of 200 disconnected grammar exceptions collapses under real-time speaking pressure.",
        ],
        "solution": [
            "**Architectural Mental Model of German:** Understand the Topological Field Model, verb-final underlying structure, and case-marking economy so German grammar feels like a clean formal system rather than arbitrary trivia.",
        ],
        "tradeoffs": [
            ("Pedagogical-Linguistic Monograph", "Creates permanent 'aha!' clarity for mathematically/CS-minded learners.", "Contains zero practice drills; purely conceptual.", "Pair with *Grammatik aktiv* and spoken output drills."),
        ],
        "units": [
            "Warum Deutsch eine Verb-End-Sprache mit Satzklammer ist",
            "Kasus als Semantische Rollen-Architektur",
            "Wortarten, Phrasenstruktur & Informationsgliederung",
        ],
        "qa": [
            ("Why do linguists analyze German as an underlying Verb-Final (SOV) language despite V2 main clauses?",
             "Because subordinate clauses, infinitive phrases, and non-finite verbs/prefixes in main clauses all default to clause-final position; V2 is a fronted finite-verb transformation specific to declarative main clauses."),
        ],
    },
    {
        "match": "grammatik aktiv|lextra grammatik",
        "title": "Grammatik aktiv (A1–B1, 2. aktualisierte Ausgabe)",
        "authors": "Friederike Jin & Ute Voß (Cornelsen)",
        "level": "A1–B1 (High-ROI Core Grammar Drill Engine)",
        "role": "Cleanest visual-explanation + structured-drill grammar trainer in German DaF",
        "problem": [
            "Knowing a grammar rule passively ('I know *mit* takes Dativ') does not prevent making case/ending errors at 140 words per minute in conversation.",
        ],
        "solution": [
            "**Double-Page Mastery Loop:** One concise visual rule page paired with immediate high-frequency transformation drills covering all A1–B1 foundations (cases, adjective endings, prepositions, passive, Konjunktiv II).",
        ],
        "tradeoffs": [
            ("Structured Drill Grammar (Cornelsen)", "Fastest way to eradicate A2/B1 fossilized case and adjective-ending errors.", "Stops at B1; requires B2–C1 follow-up (*Erkundungen* / *C-Grammatik*).", "Treat as a 3-week surgical patch kit: drill only error-prone chapters aloud."),
        ],
        "units": [
            "Kasus-System & Wechselpräpositionen (*Wo?* Dativ vs. *Wohin?* Akkusativ)",
            "Adjektivdeklination (Bestimmt, Unbestimmt, Nullartikel)",
            "Tempora: Perfekt, Präteritum & Plusquamperfekt",
            "Verben mit Präpositionen, Passiv & Konjunktiv II",
        ],
        "qa": [
            ("What is the single unifying rule behind German *Wechselpräpositionen* (`in, an, auf, unter, über, vor, hinter, neben, zwischen`)?",
             "Static location or action contained within a boundary (*Wo?*) takes **Dativ**; directional movement crossing into a new position (*Wohin?*) takes **Akkusativ**."),
        ],
    },
    {
        "match": "deutsch aber hallo",
        "title": "Deutsch aber HALLO! Grammatikübungen (B1 / B2)",
        "authors": "Hans Witzlinger",
        "level": "B1–B2 (Focused Grammar Consolidation)",
        "role": "Compact, no-nonsense exercise sheets targeting high-frequency B1–B2 error traps",
        "problem": [
            "Massive 400-page workbooks create completion fatigue when you only need rapid targeted reps on specific B1/B2 syntax gaps.",
        ],
        "solution": [
            "**Surgical Micro-Drills:** High-density 30–40 page exercise packets ideal for timed 15-minute error-elimination sprints on connectors, passive, and participial clauses.",
        ],
        "tradeoffs": [
            ("Lean Exercise Worksheets", "Zero fluff; rapid feedback loop.", "Minimal conceptual explanation; assumes prior rule introduction.", "Use as timed diagnostic quizzes after studying a rule."),
        ],
        "units": [
            "Satzverbindungen, Konnektoren & Nebensatz-Transformationen",
            "Passiv, Modalverben & Subjektive Bedeutung",
            "Partizipialkonstruktionen & Nominalisierung (B2)",
        ],
        "qa": [
            ("How does *Partizip I* differ semantically from *Partizip II* when used as an adjective?",
             "*Partizip I* (`-end`, e.g., *das laufende System*) expresses an **active, ongoing** process; *Partizip II* (e.g., *das gelöste Problem*) expresses a **completed/passive** state."),
        ],
    },
    {
        "match": "dudenredaktion",
        "title": "Duden: Grundwissen & Korrektes Deutsch Reference",
        "authors": "Dudenredaktion (Nathalie Vogelwiesche et al.)",
        "level": "B2–C2 (Orthography, Style & Normative Precision)",
        "role": "Authoritative Duden standard for punctuation, capitalization, style & register",
        "problem": [
            "Even fluent foreign speakers betray non-native polish through English-style comma placement, capitalization errors, and colloquialisms in formal German texts.",
        ],
        "solution": [
            "**Normative Polish (*Sprachrichtigkeit*):** Master German clause-based comma rules (every subordinate clause and extended infinitive boundary), nominalization capitalization, and elevated stylistic norms.",
        ],
        "tradeoffs": [
            ("Official Duden Normative Guide", "Instantly elevates written German to native editorial standards.", "Prescriptive focus; less helpful for spoken slang or listening speed.", "Use as your editing checklist for every public essay, LinkedIn post, and email."),
        ],
        "units": [
            "Zeichensetzung: Nebensatz- und Infinitivgruppen-Kommaregeln",
            "Groß- und Kleinschreibung bei Nominalisierungen",
            "Stilistik, Präzision & Vermeidung von Anglizismen-Fallen",
        ],
        "qa": [
            ("Why is German comma placement strictly grammatical rather than breath/pause-based like English?",
             "German commas mark syntactic clause boundaries (separating every *Hauptsatz* from *Nebensatz*, relative clauses, and infinitive clauses with *um/ohne/anstatt zu*)—omitting them is a structural error regardless of vocal pause."),
        ],
    },
    {
        "match": "practice makes perfect",
        "title": "Practice Makes Perfect: German Grammar, Verbs, Sentence Building & Conversation",
        "authors": "Ed Swick / Astrid Henschel (McGraw-Hill)",
        "level": "A2–B2 (Anglophone Contrastive Drills)",
        "role": "English-to-German contrastive drills eliminating L1 interference patterns",
        "problem": [
            "English-raised learners suffer predictable L1 interference errors (word-for-word phrasal verb calques, progressive tense misuse, wrong auxiliary choice `haben` vs. `sein`).",
        ],
        "solution": [
            "**Contrastive Translation Drills:** Explicitly contrast English and German tense, verb-valency, and sentence-building patterns to break English syntactic autopilot.",
        ],
        "tradeoffs": [
            ("English-Explained Contrastive Drills", "Fast conceptual clarity for English-native/US-raised learners.", "Over-reliance on English explanations slows immersion if used past B1+.", "Use surgically to squash English-interference bugs, then operate 100% monolingually in German."),
        ],
        "units": [
            "Verb Tenses, Strong/Weak Patterns & `haben` vs. `sein` Auxiliaries",
            "Clause Architecture & Word-Order Transformations",
            "High-Frequency Conversational Idioms Without Anglophone Calques",
        ],
        "qa": [
            ("When does a German verb take *sein* instead of *haben* in the *Perfekt*?",
             "Intransitive verbs expressing a **change of location** (*gehen, fahren, fliegen*) or **change of state** (*aufwachen, einschlafen, sterben, werden*), plus *sein*, *bleiben*, and *passieren/geschehen*."),
        ],
    },
    {
        "match": "deutsche grammatik",
        "title": "Deutsche Grammatik mit Übungen / Arbeitsblätter (B1–B2)",
        "authors": "Heike Pahlow / B1–B2 Grammar Practice Series",
        "level": "B1–B2 (Structured Rule + Worksheet Practice)",
        "role": "Self-contained German-language grammar explanations with immediate written drills",
        "problem": [
            "Transitioning away from English grammar explanations requires learning German metalanguage (*Akkusativobjekt, Konjunktiv, Satzgefüge*).",
        ],
        "solution": [
            "**Monolingual Grammar Practice:** Read rules directly in German and reinforce through structured transformation sheets.",
        ],
        "tradeoffs": [
            ("Monolingual Grammar Workbooks", "Trains German linguistic intuition without English translation crutches.", "Written fill-in-the-blank drills don't automatically transfer to fast speech.", "Read completed answers aloud at natural speed and mine missed items into FSRS."),
        ],
        "units": [
            "Kasus, Artikel & Pronomen im Kontext",
            "Verbformen, Modalverben & Passiv-Transformationen",
            "Satzbau, Konnektoren & Fehlerkorrektur",
        ],
        "qa": [
            ("Why should every completed grammar worksheet exercise be spoken aloud once after checking?",
             "Silent pen-and-paper drills build declarative memory only; vocalizing full correct sentences recruits phonological and articulatory memory for real-time speaking."),
        ],
    },
    {
        "match": "deutsch intensiv",
        "title": "Deutsch intensiv: Wortschatz (B1 / B2)",
        "authors": "Arwen Schnack (Klett)",
        "level": "B1–B2 (Thematic Lexical Precision)",
        "role": "High-yield thematic vocabulary & collocation builder (verbs + nouns + prepositions)",
        "problem": [
            "Memorizing isolated nouns without their natural verb collocations (*eine Entscheidung treffen*, *Kritik üben*) produces awkward, non-idiomatic German.",
        ],
        "solution": [
            "**Collocation-First Lexical Acquisition:** Learn words strictly inside natural German *Wortverbindungen* (noun + article + plural + collocated verb + preposition) across work, media, economy, and society.",
        ],
        "tradeoffs": [
            ("Thematic Collocation Trainer (Klett)", "Highest ROI per page for expanding active B1→B2 speaking and writing vocabulary.", "Requires spaced repetition (FSRS) to prevent 70% decay within two weeks.", "Harvest 10 high-value collocations per chapter into `ledger/fsrs_cards.jsonl`."),
        ],
        "units": [
            "Nomen-Verb-Verbindungen & Präpositionale Fügungen",
            "Wortschatz für Beruf, Wirtschaft, Wissenschaft & Gesellschaft",
            "Synonyme, Antonyme & Stilistische Register-Upgrades",
        ],
        "qa": [
            ("Why is learning *eine Entscheidung treffen* far higher ROI than memorizing *die Entscheidung* alone?",
             "German relies heavily on fixed verb-noun collocations (*Funktionsverbgefüge*); learning the chunk prevents English calques like `*eine Entscheidung machen*` and sounds immediately native."),
        ],
    },
    {
        "match": "575+ german verbs",
        "title": "Webster's New World 575+ German Verbs",
        "authors": "Edward Swick",
        "level": "A2–C1 (Morphological Verb Reference)",
        "role": "Complete conjugation & stem-change lookup for strong, mixed, separable & reflexive verbs",
        "problem": [
            "German strong-verb vowel shifts (*Ablautreihen*: *sprechen–sprach–gesprochen*, *helfen–half–geholfen*) and Konjunktiv II forms trip up learners mid-sentence.",
        ],
        "solution": [
            "**Pattern-Based Stem Grouping:** Group irregular verbs by *Ablaut* family rather than memorizing 575 tables blindly, using the reference solely to verify tricky prefixes, auxiliaries, and Konjunktiv II forms.",
        ],
        "tradeoffs": [
            ("Verb Conjugation Reference", "Instant authoritative verification for rare strong verbs.", "Zero pedagogical value if studied alphabetically.", "Use strictly as an on-demand reference + FSRS source for the top 80 high-frequency strong verbs."),
        ],
        "units": [
            "Ablaut-Familien der Starken Verben",
            "Trennbare vs. Untrennbare Präfixe (`be-, emp-, ent-, er-, ge-, miss-, ver-, zer-`)",
            "Konjunktiv I & II Formen der Hochfrequenz-Verben",
        ],
        "qa": [
            ("Which eight German verb prefixes are *always* inseparable (unstressed, no `ge-` in Partizip II)?",
             "`be-`, `emp-`, `ent-`, `er-`, `ge-`, `miss-`, `ver-`, and `zer-` (e.g., *verstehen → verstanden*, never `*geverstanden*`)."),
        ],
    },
    {
        "match": "dictionary",
        "title": "German-English Comprehensive Bilingual Lexicon (81,000+ Entries)",
        "authors": "Comprehensive Lexicographic Reference",
        "level": "A2–C2 (Lexical Lookup Tool)",
        "role": "Offline deep-vocabulary lookup for rare literary, historical & technical terms",
        "problem": [
            "Machine translators flatten polysemous German words into a single guess, hiding register, case government, and figurative senses.",
        ],
        "solution": [
            "**Precision Lexicographic Lookup:** Verify exact word-class, gender, plural, case government, and register nuances before adopting a rare word into active output.",
        ],
        "tradeoffs": [
            ("Bilingual Reference Dictionary", "Broad coverage for historical/literary reading.", "Bilingual lookup slows C1/C2 monolingual thinking if overused.", "Graduate to monolingual DWDS / Duden definitions from B2+ onward."),
        ],
        "units": [
            "Lexikalische Mehrdeutigkeit & Register-Prüfung",
            "Übergang zu Einsprachigen Wörterbüchern (DWDS / Duden)",
        ],
        "qa": [
            ("When should a German learner switch from bilingual (DE–EN) to monolingual (DE–DE, e.g., DWDS) lookups?",
             "At solid B2—monolingual definitions expose exact German collocations, synonyms, and register labels (*gehoben, umgangssprachlich, veraltet*) that English glosses erase."),
        ],
    },
    {
        "match": "phrase|words|wortbuch",
        "title": "High-Frequency German Vocabulary, Visual Lexicon & Phrasebook",
        "authors": "Dover / Visual & Phrasebook Lexicon Series",
        "level": "A1–B1 (High-Frequency Lexical Core)",
        "role": "Rapid acquisition of the top 2,000 concrete nouns, visual objects & everyday expressions",
        "problem": [
            "Abstract learners can discuss distributed systems in German yet blank on everyday concrete nouns (kitchenware, hardware, urban architecture, body parts).",
        ],
        "solution": [
            "**Dual-Coding Concrete Vocabulary:** Pair visual/situational anchors with gender-coded articles (`der`/`die`/`das` + plural) to fill everyday concrete lexical gaps rapidly.",
        ],
        "tradeoffs": [
            ("Phrasebook / Frequency-List Resources", "Fast lexical coverage of high-frequency concrete objects.", "Isolated phrases lack syntactic flexibility and C1 register.", "Mine only unknown concrete gaps into image-backed FSRS cards; never rote-read lists."),
        ],
        "units": [
            "Top-2,000 Hochfrequenz-Wortschatz mit Artikel & Plural",
            "Alltagsgegenstände & Konkrete Bild-Anker (Dual Coding)",
            "Idiomatische Alltags-Redewendungen im Kontext",
        ],
        "qa": [
            ("Why must every German noun flashcard ALWAYS include both its definite article and plural form (e.g., *der Zug, die Züge*)?",
             "German noun gender and plural formation are only partially predictable; encoding the article+noun+plural as a single phonological unit prevents permanent gender hesitation."),
        ],
    },
    # --- A1 / A2 FOUNDATIONAL COURSEBOOKS ---
    {
        "match": "begegnungen",
        "title": "Begegnungen Deutsch als Fremdsprache (A1+ / A2+)",
        "authors": "Anne Buscha & Szilvia Szita (Schubert-Verlag)",
        "level": "A1+–A2+ (Rigorous Adult Academic Foundation)",
        "role": "Fast-paced, intellectually serious A1/A2 predecessor to *Erkundungen* B2/C1",
        "problem": [
            "Standard A1/A2 textbooks move at a glacial pace designed for casual evening classes, boring analytical adult learners while skipping deep structural clarity.",
        ],
        "solution": [
            "**Accelerated Adult Foundation:** Compact, grammar-explicit progression built by the *Erkundungen* authors — ideal for rapid A2 diagnostic patching before jumping to B1+/B2.",
        ],
        "tradeoffs": [
            ("Schubert-Verlag *Begegnungen* Series", "Higher intellectual density and cleaner grammar tables than casual A2 books.", "Denser layout; unnecessary to redo linearly if already at A2+.", "Use purely to patch remaining A2 weak spots (Dativ/Akkusativ, Perfekt, modal verbs) in Week 1."),
        ],
        "units": [
            "Satzklammer, Trennbare Verben & Modalverben (A1–A2)",
            "Nominativ, Akkusativ & Dativ im Alltags- und Berufsleben",
            "Perfekt, Präteritum der Modalverben & Erste Nebensätze (`weil, dass, wenn`)",
            "Diagnose-Check: Nahtloser Übergang zu B1+/B2",
        ],
        "qa": [
            ("Which verb tense do native German speakers overwhelmingly prefer in *spoken* German for past events—and what are the key exceptions?",
             "Spoken German overwhelmingly uses *Perfekt* (*Ich habe gearbeitet*), EXCEPT for *sein* (*war*), *haben* (*hatte*), and modal verbs (*konnte, musste, wollte*), which almost always use *Präteritum*."),
        ],
    },
    {
        "match": "daf kompakt|menschen|akademie deutsch|schritte plus|miteinander|netzwerk neu",
        "title": "Foundational DaF Coursebook Series (A1–A2 Consolidation)",
        "authors": "Hueber / Klett DaF Editorial Teams",
        "level": "A1–A2 (Foundational Consolidation & Diagnostic Patching)",
        "role": "Structured A1–A2 baseline for core everyday/workplace scenarios and audio-scripted dialogs",
        "problem": [
            "Having 14 overlapping A1–A2 textbooks creates a massive **compendium trap**: restarting A1/A2 repeatedly feels productive ('illusion of competence') while stalling real progress toward B2/C1/C2.",
        ],
        "solution": [
            "**Ruthless Diagnostic Triage (Anti-Redundancy Rule):** Do NOT read multiple A1/A2 series linearly. Pick ONE rapid diagnostic sweep (*DaF kompakt neu A2* or *Netzwerk neu A2 Intensivtrainer*) to verify zero fossilized A2 leaks, then immediately graduate to B1+/B2 (*Kontext* / *Erkundungen*).",
        ],
        "tradeoffs": [
            ("Multiple Overlapping A1–A2 Coursebooks", "Useful as an auxiliary bank of clean audio dialogues and extra exercises for a specific weak grammar topic.", "Massive diminishing returns if studied sequentially—costs months of opportunity cost.", "Freeze A1–A2 patching after 7–10 days; invest 90% of effort in B2→C2 + high-volume native input/output."),
        ],
        "units": [
            "Diagnostic Audit: Case System, Word Order & Verb Conjugation",
            "Core Everyday & Early-Workplace Survival Scenarios",
            "Targeted Patching of Any Remaining A2 Fossilized Errors",
            "Graduation Gate → Immediate Transition to B1+/B2",
        ],
        "qa": [
            ("Why is completing multiple A1–A2 textbooks sequentially one of the highest-cost traps in language acquisition?",
             "Overlap across A1–A2 series exceeds 85%; redoing known basics produces an illusion of fluency while starving the brain of the i+1 lexical density and complex syntax required to reach B2–C2."),
        ],
    },
    {
        "match": "aphorismen zur lebensweisheit",
        "title": "Aphorismen zur Lebensweisheit (Parerga und Paralipomena)",
        "authors": "Arthur Schopenhauer (Frankfurt am Main, 1851)",
        "level": "C2 (Bildungsdeutsch, Classical Philosophy & Der Frankfurter Salon)",
        "role": "Primary Frankfurt philosophical prose — dry aristocratic irony, aphoristic precision & C2 style model",
        "problem": [
            "Modern corporate German and news broadcasts are flat, bureaucratic, and stripped of wit; achieving a truly distinctive, Stephen-Fry-meets-19th-century-Frankfurt voice requires absorbing the finest German philosophical stylist who literally lived and wrote in Frankfurt am Main.",
        ],
        "solution": [
            "**Primary-Source C2 Stylistic Imitation:** Study Schopenhauer's crystalline, anti-obscurantist German prose (*Was einer ist*, *Was einer hat*, *Was einer vorstellt*), harvesting aphoristic cadence, devastatingly polite understatement, and classical metaphors for *Der Frankfurter Salon* commentary.",
        ],
        "tradeoffs": [
            ("19th-Century Classical Philosophical Prose (Schopenhauer)", "Unmatched syntactic elegance, rhetorical bite, and direct Frankfurt cultural prestige (far clearer than Hegel/Kant).", "Contains occasional 19th-century lexical archaisms and long periodic sentences that must be calibrated carefully for spoken video pacing.", "Mine exact aphorisms and periodic rhythm for *Philosophisches Intermezzo* segments; pair with crisp modern spoken delivery."),
        ],
        "units": [
            "Grundeinteilung: Was einer ist, was einer hat, was einer vorstellt",
            "Eudämonologie, Geistiger Reichtum & die Ökonomie der Aufmerksamkeit",
            "Von dem, was einer vorstellt: Ehre, Rang, Ruhm & Gesellschaftliche Eitelkeit",
            "Paränesen und Maximen: Lebensklugheit, Einsamkeit & Charakterstärke",
            "Stilanalyse: Schopenhauers Periodenbau, Ironie & Mündliche Rhetorik-Adaption",
        ],
        "qa": [
            ("What are Schopenhauer's three fundamental categories of human fate in *Aphorismen zur Lebensweisheit*, and which does he rank highest?",
             "(1) *Was einer ist* (personality, intellect, health, character), (2) *Was einer hat* (property/possessions), and (3) *Was einer vorstellt* (reputation, rank, opinion of others). He ranks *Was einer ist* decisively highest because external fortune is fragile and filtered entirely through one's own consciousness."),
            ("Why is Schopenhauer uniquely valuable as a C2 German prose model compared to Hegel?",
             "Schopenhauer fiercely attacked pompous academic obscurity (*Schwulst*) and wrote in razor-sharp, logical, rhythmically balanced German sentences—making his prose directly transferable to witty, high-status modern rhetoric."),
        ],
    },
]
