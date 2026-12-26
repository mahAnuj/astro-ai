"""The words of the rashi story (`rashi_story.py`): one entry per planet and house, English and Hindi side by side.

WHERE EACH ENTRY COMES FROM. An entry joins three things `knowledge/` already holds, and adds none:
  * what the house is about: `houses.md` (each house's section, and "Rao's twelve houses, verbatim");
  * what the planet stands for: `grahas.md` section 4 (Saturn: service, discipline, delays; Jupiter: wisdom, wealth,
    children; Rahu: ambition, foreign matters, technology; Ketu: detachment, spirituality, hidden knowledge);
  * what the classical text gives for that planet in that house from the Moon: `vedic_reference.md` section 2A-quater,
    copied in `RESULT` and compared with that file by tests/test_rashi_story.py.
The joined sentence and the advice are OUR reading, not a quotation, and every page that prints them says so (owner,
2026-12-26; docs/decisions/2026-12-26-joined-rashi-story.md). A sentence says "may": no health, money or death outcome is
stated as certain, and a frightening result (the nodes' 8th, Saturn's 2nd) is turned into plain care, never printed as fear.

HOW IT SHOULD SOUND (owner, 2026-12-26: "in manner done by the astrologer"). Like one person telling another about their
year: what may happen in their life, then what to do about it. A planet and its house are named once, where they explain
something; how planets look at each other stays in "What this is based on". No "here" without saying where.

The Hindi is written beside the English as spoken Hindi, not translated later, so an entry cannot exist in one language
only. It has not been read by a native Hindi reader (#2079).

Nothing here names a sign, a year or a date. Adding the Sun, Mars, Mercury and Venus for a monthly story is adding their
twelve entries each (their results are in section 2A-quinquies).
"""
from __future__ import annotations

EN, HI = 0, 1
PLANET = {"Saturn": ("Saturn", "शनि"), "Jupiter": ("Jupiter", "गुरु"), "Rahu": ("Rahu", "राहु"), "Ketu": ("Ketu", "केतु")}

# The house as the reader hears it. Hindi in the oblique, so "में" can follow.
HOUSE = {
    1: ("your Moon sign", "आपकी चंद्र राशि"),
    2: ("your house of money and family", "धन और परिवार के भाव"),
    3: ("your house of courage and communication", "साहस और बातचीत के भाव"),
    4: ("your house of home, land and vehicles", "घर, ज़मीन और वाहन के भाव"),
    5: ("your house of children and learning", "संतान और पढ़ाई के भाव"),
    6: ("your house of daily work and rivals", "रोज़ के काम और विरोधियों के भाव"),
    7: ("your house of marriage and partnership", "विवाह और साझेदारी के भाव"),
    8: ("your house of debts and hidden matters", "कर्ज़ और छिपी बातों के भाव"),
    9: ("your house of fortune and higher learning", "भाग्य और ऊँची पढ़ाई के भाव"),
    10: ("your house of career", "करियर के भाव"),
    11: ("your house of income and gains", "आमदनी और लाभ के भाव"),
    12: ("your house of expenses and rest", "ख़र्च और आराम के भाव"),
}

# What each house and planet stands for, in the words of `houses.md` (Rao's twelve houses) and `grahas.md` section 3. Every
# line about a planet in a house is read from these and from RESULT; the page prints them under "What this is based on",
# and tests/test_rashi_story.py checks each word against those two files.
HOUSE_RULES = {
    1: ("energy, fame, success", "ऊर्जा, यश, सफलता"),
    2: ("wealth, assets, family, speech", "धन, संपत्ति, परिवार, वाणी"),
    3: ("courage, mental strength, communication skills", "साहस, मानसिक बल, बातचीत की कला"),
    4: ("vehicles, house, lands, immovable property", "वाहन, घर, ज़मीन, अचल संपत्ति"),
    5: ("children, knowledge, speculation", "संतान, ज्ञान, सट्टा"),
    6: ("enemies, service", "विरोधी, सेवा"),
    7: ("marriage, life partner, business", "विवाह, जीवनसाथी, व्यापार"),
    8: ("debts, inheritance, secrets", "कर्ज़, विरासत, गुप्त बातें"),
    9: ("teacher, fortune, higher studies, foreign trips", "गुरुजन, भाग्य, ऊँची पढ़ाई, विदेश यात्रा"),
    10: ("profession, career, fame", "पेशा, करियर, यश"),
    11: ("income, gains, realization of hopes", "आमदनी, लाभ, इच्छाओं का पूरा होना"),
    12: ("expenditure, sleep, residence away from the place of birth", "ख़र्च, नींद, जन्मस्थान से दूर रहना"),
}
PLANET_RULES = {
    "Saturn": ("service, discipline, delays", "सेवा, अनुशासन, देरी"),
    "Jupiter": ("knowledge, happiness, children, wisdom, wealth, guru", "ज्ञान, सुख, संतान, बुद्धि, धन, गुरु"),
    "Rahu": ("ambition, foreign matters, unusual paths, technology", "महत्वाकांक्षा, विदेश, अनोखे रास्ते, तकनीक"),
    "Ketu": ("detachment, spirituality, hidden knowledge", "वैराग्य, अध्यात्म, छिपा ज्ञान"),
}

# SATURN. head: the headline's first half. line: what its long stay may feel like. thread: the one idea the whole story
# comes back to. enter: a dated stretch that begins with Saturn arriving. back: the same when it returns to a house it was
# in before. tag: that stretch in a few words. best (favourable houses only): what to use the most open stretch for, when it is
# this planet that keeps it open. do: one piece of advice. {arrives} is how the planet comes in, filled by the engine.
# JUPITER. head and gift only for the houses the table favours: the headline's second half, and what the lighter side brings.
# RAHU, KETU. line; Rahu also has the advice for the pair, which always sits in opposite houses.
CELL = {
    ("Saturn", 1): dict(
        head=("A slower, heavier {noun} that asks for patience", "धीमी चाल और धैर्य का {noun}"),
        line=("Decisions may feel slower, your energy may run low, and money needs more care than usual.",
              "फ़ैसले लेने में देर लग सकती है, थकान जल्दी हो सकती है, और पैसों का ध्यान थोड़ा ज़्यादा रखना अच्छा है।"),
        thread=("So keep one rule all through: one thing at a time.", "इसलिए एक बात पकड़कर चलें: एक समय में एक ही काम।"),
        enter=("{arrives}, so decisions may feel slower and your energy lower. Protect your sleep, and go slowly "
               "with new loans.",
               "{arrives}, तो मन भारी और काम धीमा लग सकता है। नींद पूरी करें और नया कर्ज़ सोच-समझकर लें।"),
        back=("Saturn is on your Moon sign again, so go back to one thing at a time and leave the big decisions for later.",
              "शनि फिर आपकी चंद्र राशि में है, तो वही तरीका अपनाएँ: एक समय में एक काम, और बड़े फ़ैसले थोड़ा रुककर।"),
        tag=("a slower pace", "धीमी चाल"),
        do=("Keep a simple routine, and rest before you are worn out.", "दिनचर्या सीधी-सादी रखें और थकने से पहले आराम करें।")),
    ("Saturn", 2): dict(
        head=("Careful money and careful words", "पैसे और बोली, दोनों में सँभलकर"),
        line=("Savings may grow slowly, and talks at home may need more patience.",
              "बचत धीरे-धीरे बढ़ सकती है, और घर में बात करते समय थोड़ा ज़्यादा सब्र लग सकता है।"),
        thread=("So this {noun} is about small, steady savings and gentle words.",
                "इसलिए इस {noun} दो बातें याद रखें: थोड़ी-थोड़ी बचत और नरम बोली।"),
        enter=("{arrives}, so savings may slow down and a careless word may stay with people longer than you meant. "
               "Pause before you answer at home.",
               "{arrives}, तो बचत की रफ़्तार घट सकती है और जल्दी में कही बात देर तक चुभ सकती है। घर में जवाब देने से "
               "पहले एक पल रुकें।"),
        back=("Money and family need the careful touch again, so keep the savings going and let small arguments pass.",
              "पैसे और परिवार में फिर सँभलकर चलना है, तो बचत जारी रखें और छोटी बहसों को जाने दें।"),
        tag=("careful money", "पैसों में सावधानी"),
        do=("Save a fixed amount first, then spend.", "पहले तय रकम बचाएँ, फिर ख़र्च करें।")),
    ("Saturn", 3): dict(
        head=("A good {noun} for steady effort", "लगातार मेहनत का {noun}"),
        line=("This is one of its kinder places: steady effort may bring gain, and you may find the courage for things you "
              "had put off.",
              "यह शनि की अच्छी जगहों में से है: लगातार मेहनत का फल मिल सकता है, और जो काम टलते आ रहे हैं उनके लिए हिम्मत भी।"),
        thread=("So this {noun} belongs to the work you have been putting off.", "इसलिए यह {noun} उसी काम का है जिसे आप टालते आए हैं।"),
        enter=("{arrives}, so steady effort may bring gain. Pick the thing you keep postponing and begin.",
               "{arrives}, तो लगातार मेहनत का फल मिल सकता है। जो काम बार-बार टल रहा है, उसे शुरू कर दें।"),
        back=("Your own effort counts for more again, so return to the work you began and take it to the end.",
              "अब फिर आपकी अपनी मेहनत का मोल ज़्यादा है, तो जो शुरू किया था उस पर लौटें और उसे पूरा करें।"),
        tag=("time for steady effort", "लगातार मेहनत का समय"),
        best=("Your effort still tells, so take the step that needs courage.",
              "मेहनत का असर अब भी अच्छा है, तो हिम्मत वाला कदम उठा लें।"),
        do=("Give the work you keep postponing a fixed hour every week.", "जो काम टलता रहता है, उसे हर हफ़्ते एक तय घंटा दें।")),
    ("Saturn", 4): dict(
        head=("More duties at home", "घर की ज़िम्मेदारियाँ आगे"),
        line=("Repairs, property matters or family duties may take more of your time and money.",
              "मरम्मत, ज़मीन-जायदाद के काम या परिवार की ज़िम्मेदारियाँ ज़्यादा समय और पैसा माँग सकती हैं।"),
        thread=("So let home come first, and plan the rest around it.", "इसलिए पहले घर को रखें, बाकी योजनाएँ उसके हिसाब से बनाएँ।"),
        enter=("{arrives}, so repairs, papers or family duties may ask for more of you. Deal with them while they "
               "are small.",
               "{arrives}, तो मरम्मत, काग़ज़ात या परिवार के काम बढ़ सकते हैं। छोटे रहते ही इन्हें निपटा लें।"),
        back=("Home asks for you again, so finish the repairs and the paperwork you left open.",
              "घर को फिर आपकी ज़रूरत पड़ सकती है, तो जो मरम्मत या काग़ज़ी काम अधूरा छूटा था उसे पूरा करें।"),
        tag=("duties at home", "घर की ज़िम्मेदारियाँ"),
        do=("Keep some money aside for the house.", "घर के काम के लिए कुछ पैसा अलग रखें।")),
    ("Saturn", 5): dict(
        head=("Slow, steady progress in studies and plans", "पढ़ाई और योजनाओं में छोटे-छोटे कदम"),
        line=("Studies, plans for children or creative work may move slower than you hope.",
              "पढ़ाई, बच्चों से जुड़ी बातें या कोई रचनात्मक काम उम्मीद से धीमा चल सकता है।"),
        thread=("So think in small steps this {noun}, and count each one.", "इसलिए इस {noun} छोटे-छोटे कदम रखें, और हर कदम को गिनें।"),
        enter=("{arrives}, so studies and creative plans may slow down. Do a little every week, and stay away from "
               "speculation.",
               "{arrives}, तो पढ़ाई और नई योजनाओं की रफ़्तार घट सकती है। हर हफ़्ते थोड़ा-थोड़ा करें और सट्टे से दूर "
               "रहें।"),
        back=("Plans slow down again, so return to the small steps and don't measure your pace against others.",
              "योजनाएँ फिर धीमी पड़ सकती हैं, तो छोटे कदमों पर लौटें और अपनी चाल की तुलना दूसरों से न करें।"),
        tag=("slow progress", "धीमी प्रगति"),
        do=("Write down one small step for each week, and tick it off.", "हर हफ़्ते का एक छोटा कदम लिख लें, और पूरा होने पर निशान लगाएँ।")),
    ("Saturn", 6): dict(
        head=("A firmer hold on rivals and old problems", "पुरानी उलझनों पर मज़बूत पकड़"),
        line=("Hard work may bring good results, and an old dispute or pending task may get settled.",
              "मेहनत का अच्छा नतीजा मिल सकता है, और कोई पुराना झगड़ा या अटका काम सुलझ सकता है।"),
        thread=("So use this {noun} to clear what has been pending.", "इसलिए इस {noun} को अटके काम निपटाने में लगाएँ।"),
        enter=("{arrives}, so hard work may bring good results, and an old dispute may get settled. Take up the "
               "oldest one first.",
               "{arrives}, तो मेहनत का अच्छा नतीजा मिल सकता है और पुराना झगड़ा सुलझ सकता है। सबसे पुराने मामले से "
               "शुरू करें।"),
        back=("Patience with daily work may pay again, so close the last of the old matters now.",
              "रोज़ के काम में सब्र का फल फिर मिल सकता है, तो बचे हुए पुराने मामले अब बंद कर दें।"),
        tag=("old matters settle", "पुराने मामले सुलझाना"),
        best=("Hard work still tells, so take on the bigger job.", "मेहनत का असर अब भी अच्छा है, तो बड़ा काम हाथ में ले सकते हैं।"),
        do=("List what is pending and clear one item each week.", "अटके कामों की सूची बनाएँ और हर हफ़्ते एक निपटाएँ।")),
    ("Saturn", 7): dict(
        head=("Relationships that need patience", "रिश्तों में सब्र का {noun}"),
        line=("A spouse or partner may need more of your time, and agreements may take longer.",
              "जीवनसाथी या साझेदार आपसे ज़्यादा समय चाह सकते हैं, और समझौतों में देर लग सकती है।"),
        thread=("So give people time this {noun}, above all the ones closest to you.", "इसलिए इस {noun} लोगों को समय दें, सबसे पहले अपनों को।"),
        enter=("{arrives}, so the people closest to you may need more of your time, and agreements may drag. Don't "
               "push for a quick yes.",
               "{arrives}, तो अपने लोग आपसे ज़्यादा समय चाह सकते हैं और समझौते खिंच सकते हैं। जल्दी हाँ करवाने "
               "पर ज़ोर न दें।"),
        back=("Relationships need patience again, so keep the small promises and talk before things pile up.",
              "रिश्ते फिर सब्र माँगते हैं, तो छोटे वादे निभाएँ और बात बढ़ने से पहले कर लें।"),
        tag=("patience with people", "रिश्तों में सब्र"),
        do=("Keep one evening a week free for your partner or family.", "हफ़्ते की एक शाम जीवनसाथी या परिवार के नाम रखें।")),
    ("Saturn", 8): dict(
        head=("A {noun} to move carefully", "सँभलकर चलने का {noun}"),
        line=("Pending matters may cause delay and worry, so a quiet, careful pace suits you better.",
              "अटके मामलों से देरी और चिंता हो सकती है, इसलिए शांत और सँभली हुई चाल आपके लिए बेहतर है।"),
        thread=("Choose the safer way this {noun}, even when it is the slower one.", "इस {noun} सुरक्षित तरीका चुनें, चाहे उसमें थोड़ा ज़्यादा समय लगे।"),
        enter=("{arrives}, so pending papers may cause delay and worry. Clear your dues, and avoid needless risks.",
               "{arrives}, तो अटके काग़ज़ देरी और चिंता दे सकते हैं। बकाया चुकाते चलें और बेवजह का जोखिम न लें।"),
        back=("The careful pace suits you again, so close old dues and don't take on new ones.",
              "अब फिर सँभलकर चलना बेहतर है, तो पुराना बकाया निपटाएँ और नया न जोड़ें।"),
        tag=("a careful pace", "सँभलकर चलना"),
        do=("Keep every paper and due date in one place.", "सारे काग़ज़ और तारीख़ें एक जगह रखें।")),
    ("Saturn", 9): dict(
        head=("Effort that matters more than luck", "क़िस्मत से ज़्यादा मेहनत का {noun}"),
        line=("Results may come late, and you may have to rely on your own effort more than on luck.",
              "नतीजे देर से मिल सकते हैं, और क़िस्मत से ज़्यादा अपनी मेहनत पर भरोसा करना पड़ सकता है।"),
        thread=("So build on what you can do yourself, and treat luck as a bonus.", "इसलिए जो अपने हाथ में है उसी पर टिकें, क़िस्मत साथ दे तो अच्छा।"),
        enter=("{arrives}, so results may come late and luck may feel thin. Prepare well, and ask an elder before a "
               "big step.",
               "{arrives}, तो नतीजे देर से आ सकते हैं और क़िस्मत सुस्त लग सकती है। तैयारी पूरी रखें और बड़ा कदम "
               "उठाने से पहले किसी बड़े से पूछ लें।"),
        back=("Luck may feel slow again, so lean on your preparation and on people who have done this before.",
              "क़िस्मत फिर सुस्त लग सकती है, तो अपनी तैयारी और अनुभवी लोगों की सलाह का सहारा लें।"),
        tag=("effort over luck", "मेहनत पर भरोसा"),
        do=("Start preparing one step earlier than you think you need to.", "हर काम की तैयारी थोड़ा पहले शुरू करें।")),
    ("Saturn", 10): dict(
        head=("More responsibility at work", "काम में बढ़ती ज़िम्मेदारी"),
        line=("Work may bring more responsibility and slower rewards.", "काम में ज़िम्मेदारी बढ़ सकती है, और उसका फल मिलने में देर लग सकती है।"),
        thread=("So do a few things well this {noun}, and let the results come in their own time.",
                "इसलिए इस {noun} काम थोड़े लें पर अच्छे से करें, और नतीजों को अपना समय लेने दें।"),
        enter=("{arrives}, so work may bring more responsibility and slower rewards. Finish what you have promised "
               "before you take on more.",
               "{arrives}, तो ज़िम्मेदारी बढ़ सकती है और फल देर से मिल सकता है। नया काम लेने से पहले पुराना वादा "
               "पूरा करें।"),
        back=("Responsibility may grow again, so look after the one job that matters most.",
              "ज़िम्मेदारी फिर बढ़ सकती है, तो जो काम सबसे अहम है पहले उसे सँभालें।"),
        tag=("more responsibility", "बढ़ती ज़िम्मेदारी"),
        do=("Agree with your manager or clients on what comes first.", "क्या पहले करना है, यह अपने मैनेजर या ग्राहक से तय कर लें।")),
    ("Saturn", 11): dict(
        head=("Income from steady work", "लगातार मेहनत से आमदनी"),
        line=("Steady work may bring in more, though some dealings with people can feel cold.",
              "लगातार काम से आमदनी बढ़ सकती है, पर कुछ लोगों का व्यवहार रूखा लग सकता है।"),
        thread=("So trust slow, regular income this {noun}, and stay warm with people along the way.",
                "इसलिए इस {noun} धीमी पर नियमित कमाई पर भरोसा रखें, और लोगों से अपनापन बनाए रखें।"),
        enter=("{arrives}, so steady work may bring in more, though some dealings may feel cold. Use part of it to "
               "save or to pay down a loan.",
               "{arrives}, तो लगातार काम से कमाई बढ़ सकती है, भले कुछ लोग रूखे लगें। उसका एक हिस्सा बचत या कर्ज़ "
               "चुकाने में लगाएँ।"),
        back=("Regular income looks better placed again, so stay with the work that already pays.",
              "नियमित कमाई की स्थिति फिर बेहतर दिखती है, तो जो काम पहले से पैसा दे रहा है उसी पर टिकें।"),
        tag=("steady income", "नियमित कमाई"),
        best=("Regular work still pays, so ask for the longer contract or the bigger order.",
              "नियमित काम का फल अब भी अच्छा है, तो लंबे समझौते या बड़े ऑर्डर की बात करें।"),
        do=("Set aside part of any extra income the day it comes.", "अतिरिक्त पैसा जिस दिन आए, उसी दिन उसका एक हिस्सा अलग कर दें।")),
    ("Saturn", 12): dict(
        head=("More spending and less rest", "ख़र्च ज़्यादा, आराम कम"),
        line=("Expenses may rise and rest may be short, sometimes because of work or travel away from home.",
              "ख़र्च बढ़ सकता है और आराम कम मिल सकता है, कभी काम की वजह से तो कभी घर से दूर जाने की वजह से।"),
        thread=("So guard two things this {noun}: your money and your sleep.", "इसलिए इस {noun} दो चीज़ें सँभालकर रखें: पैसा और नींद।"),
        enter=("{arrives}, so money may go out more easily and rest may be short. Set a monthly limit, and keep to a "
               "bedtime.",
               "{arrives}, तो पैसा जल्दी निकल सकता है और आराम कम मिल सकता है। महीने के ख़र्च की हद बाँध लें और समय "
               "पर सोएँ।"),
        back=("Money and sleep need guarding again, so keep your spending limit and your early nights.",
              "पैसे और नींद को फिर सँभालना है, तो ख़र्च की हद और समय पर सोना, दोनों न छोड़ें।"),
        tag=("spending and rest", "ख़र्च और आराम"),
        do=("Decide the month's spending before the month begins.", "महीना शुरू होने से पहले उसका ख़र्च तय कर लें।")),

    ("Jupiter", 1): dict(
        enter=("{arrives}, so travel or a change of plans may unsettle you. Leave a little slack in every plan.",
               "{arrives}, तो यात्रा या बदली हुई योजना थोड़ा बेचैन कर सकती है। हर योजना में थोड़ी गुंजाइश रखें।"),
        back=("Plans may shift again, so stay flexible and don't read too much into a delay.",
              "योजनाएँ फिर बदल सकती हैं, तो मन को थोड़ा ढीला रखें और देरी को दिल पर न लें।"),
        tag=("changes of plan", "बदलती योजनाएँ")),
    ("Jupiter", 2): dict(
        head=("better savings and family support", "बचत और परिवार में राहत"),
        gift=("savings and family life may feel easier", "बचत और घर-परिवार में राहत मिल सकती है"),
        enter=("{arrives}, so savings may improve and talks at home may go more smoothly. Put part of anything extra "
               "aside.",
               "{arrives}, तो बचत सुधर सकती है और घर की बातें आसानी से सुलझ सकती हैं। जो भी अतिरिक्त आए, उसका एक "
               "हिस्सा अलग रखें।"),
        back=("Money and family may feel easier again, so pick your saving plan up where you left it.",
              "पैसे और परिवार में फिर राहत मिल सकती है, तो बचत की जो आदत छूट गई थी उसे दोबारा पकड़ें।"),
        tag=("ease in money and family", "पैसे और परिवार में राहत"),
        best=("Savings and family life are well supported, so start the saving plan you have in mind.",
              "बचत और परिवार, दोनों को अच्छा सहारा है, तो बचत की जो योजना मन में है उसे शुरू करें।")),
    ("Jupiter", 3): dict(
        enter=("{arrives}, so small things may get in the way and progress depends on your own push. Follow up twice "
               "instead of waiting for a reply.",
               "{arrives}, तो छोटी-छोटी अड़चनें आ सकती हैं और बात अपनी कोशिश से ही आगे बढ़ती है। जवाब का इंतज़ार "
               "करने के बजाय दोबारा पूछ लें।"),
        back=("Small obstacles may return, so keep your messages clear and give every deadline some room.",
              "छोटी अड़चनें फिर आ सकती हैं, तो बात साफ़-साफ़ करें और हर काम में थोड़ा अतिरिक्त समय जोड़कर चलें।"),
        tag=("small obstacles", "छोटी अड़चनें")),
    ("Jupiter", 4): dict(
        enter=("{arrives}, so a move, repairs or a purchase may take your attention, and money may go out with it. "
               "Set the budget first.",
               "{arrives}, तो घर बदलने, मरम्मत या किसी ख़रीद पर ध्यान जा सकता है और पैसा भी लग सकता है। पहले बजट तय "
               "करें।"),
        back=("Work on the house may pick up again, and so may its bills, so finish one job before you open the next.",
              "घर का काम फिर निकल सकता है और उसका ख़र्च भी, तो एक काम पूरा करके ही दूसरा छेड़ें।"),
        tag=("home takes your attention", "घर पर ध्यान")),
    ("Jupiter", 5): dict(
        head=("happier news around children, learning and ideas", "बच्चों, पढ़ाई और नए विचारों से ख़ुशी"),
        gift=("children, studies and new ideas may bring you happiness", "बच्चों, पढ़ाई और नए विचारों से ख़ुशी मिल सकती है"),
        enter=("{arrives}, so a child, a course or a new idea may bring you happiness. Give it real time.",
               "{arrives}, तो बच्चों, किसी कोर्स या नए विचार से मन ख़ुश हो सकता है। इसके लिए सच में समय निकालें।"),
        back=("The happier side opens up again, so go back to the course, the hobby or the plan you had set aside.",
              "मन की ख़ुशी वाला हिस्सा फिर खुल सकता है, तो जो पढ़ाई, शौक़ या योजना किनारे रख दी थी उस पर लौटें।"),
        tag=("time for children and learning", "बच्चों और पढ़ाई का समय"),
        best=("Learning and new ideas are still well supported, so begin what needs a clear head.",
              "पढ़ाई और नए विचारों को अब भी अच्छा सहारा है, तो जिस काम में साफ़ दिमाग़ चाहिए उसे अब शुरू करें।")),
    ("Jupiter", 6): dict(
        enter=("{arrives}, so the routine may feel heavy and thanks may be slow to come. Do the necessary work well, "
               "and leave the arguments.",
               "{arrives}, तो रोज़ का काम भारी लग सकता है और तारीफ़ देर से मिल सकती है। काम ठीक से करें, बहस छोड़ "
               "दें।"),
        back=("The daily load may grow again, so say no to one thing that isn't yours to carry.",
              "रोज़ का बोझ फिर बढ़ सकता है, तो जो काम आपके हिस्से का नहीं है उसे नरमी से मना कर दें।"),
        tag=("a heavier routine", "भारी दिनचर्या")),
    ("Jupiter", 7): dict(
        head=("warmth in marriage and partnerships", "विवाह और साझेदारी में अपनापन"),
        gift=("marriage and partnerships may feel warmer", "विवाह और साझेदारी में अपनापन बढ़ सकता है"),
        enter=("{arrives}, so people may be readier to meet you halfway. It's a good time for an honest talk.",
               "{arrives}, तो सामने वाला भी एक कदम आगे बढ़ सकता है। दिल की बात कहने के लिए यह अच्छा समय है।"),
        back=("People may come closer again, so settle with them what you couldn't settle before.",
              "अपने लोग फिर क़रीब आ सकते हैं, तो जो बात अधूरी रह गई थी उसे सुलझा लें।"),
        tag=("warmer relationships", "रिश्तों में अपनापन"),
        best=("People close to you are still on your side, so agree on the plan you have been talking about.",
              "अपने लोग अब भी आपके साथ हैं, तो जिस बात पर चर्चा चल रही है उसे मिलकर तय करें।")),
    ("Jupiter", 8): dict(
        enter=("{arrives}, so you may feel unsatisfied even when things are moving. Take no money decision in a "
               "hurry.",
               "{arrives}, तो काम चलते हुए भी मन में कुछ कमी सी लग सकती है। पैसों का कोई फ़ैसला जल्दी में न लें।"),
        back=("That unsatisfied feeling may return, so read every paper twice and put off the big promises.",
              "वही अधूरापन फिर लौट सकता है, तो हर काग़ज़ दो बार पढ़ें और बड़े वादे अभी टाल दें।"),
        tag=("a restless mood", "मन की बेचैनी")),
    ("Jupiter", 9): dict(
        head=("a lift in fortune and learning", "भाग्य और पढ़ाई में बढ़त"),
        gift=("fortune, higher studies or travel may open up", "भाग्य, ऊँची पढ़ाई या यात्रा के रास्ते खुल सकते हैं"),
        enter=("{arrives}, so a course, a trip or a good piece of advice may open a door. Look ahead, but keep an "
               "eye on your position at work.",
               "{arrives}, तो कोई कोर्स, यात्रा या अच्छी सलाह नया रास्ता खोल सकती है। आगे देखें, पर काम में अपनी जगह "
               "का भी ध्यान रखें।"),
        back=("The door to study or travel opens again, so apply for what you have been considering.",
              "पढ़ाई या यात्रा का रास्ता फिर खुल सकता है, तो जो मौक़ा मन में है उसके लिए आवेदन कर दें।"),
        tag=("doors open", "नए रास्ते"),
        best=("Study, travel and good advice are still well supported, so apply or book now.",
              "पढ़ाई, यात्रा और अच्छी सलाह को अब भी सहारा है, तो आवेदन या बुकिंग अभी करें।")),
    ("Jupiter", 10): dict(
        enter=("{arrives}, so your role or place of work may change, and progress may not feel smooth. Keep a record "
               "of what you deliver.",
               "{arrives}, तो काम की भूमिका या जगह बदल सकती है और रास्ता थोड़ा ऊपर-नीचे लग सकता है। जो काम पूरा "
               "करें, उसका हिसाब रखें।"),
        back=("Work may ask you to adjust again, so get new duties in writing before you agree.",
              "काम में फिर बदलाव आ सकता है, तो नई ज़िम्मेदारी लिखित में लेकर ही हाँ कहें।"),
        tag=("changes at work", "काम में बदलाव")),
    ("Jupiter", 11): dict(
        head=("better openings for income", "आमदनी के बेहतर मौक़े"),
        gift=("income and the work you take on may go well", "आमदनी बढ़ सकती है और हाथ में लिए काम अच्छे चल सकते हैं"),
        enter=("{arrives}, so money may come more easily and what you take on may go well. Ask for the raise, the "
               "order or the help you need.",
               "{arrives}, तो पैसा आसानी से आ सकता है और हाथ में लिया काम अच्छा चल सकता है। तनख़्वाह, नए ऑर्डर या "
               "मदद की बात अभी छेड़ें।"),
        back=("Gains look better placed again, so follow up on the offers and payments still open.",
              "लाभ के रास्ते फिर बेहतर दिखते हैं, तो अटके भुगतान और अधूरे प्रस्तावों पर दोबारा बात करें।"),
        tag=("income and openings", "आमदनी और मौक़े"),
        best=("Income and gains are still well supported, so launch what is ready.",
              "आमदनी और लाभ को अब भी सहारा है, तो जो काम तैयार है उसे सामने लाएँ।")),
    ("Jupiter", 12): dict(
        enter=("{arrives}, so an unplanned cost or a worry may come up. Keep some money and some quiet hours in "
               "reserve.",
               "{arrives}, तो कोई अनसोचा ख़र्च या चिंता सामने आ सकती है। थोड़ा पैसा और थोड़ा शांत समय बचाकर रखें।"),
        back=("Small costs and worries may gather again, so clear them one by one before they pile up.",
              "छोटे ख़र्च और चिंताएँ फिर जुड़ सकती हैं, तो उन्हें एक-एक करके निपटाते चलें।"),
        tag=("unplanned costs", "अनसोचे ख़र्च")),

    ("Rahu", 1): dict(
        line=("Rahu on your Moon sign can make you ambitious and restless at once, so worry may run ahead of the facts.",
              "राहु आपकी चंद्र राशि में है, जो आगे बढ़ने की चाह और बेचैनी, दोनों बढ़ा सकता है, इसलिए चिंता कभी-कभी असल बात से बड़ी लग सकती है।"),
        do=("Check the facts before you worry or react.", "चिंता करने या जवाब देने से पहले बात की पूरी जाँच कर लें।")),
    ("Rahu", 2): dict(
        line=("Rahu in your house of money can bring unusual ways to earn, and also misunderstandings at home about money.",
              "धन के भाव में राहु कमाई के कुछ अलग रास्ते दिखा सकता है, पर पैसों को लेकर घर में ग़लतफ़हमी भी करा सकता है।"),
        do=("Keep money talk at home open and clear.", "घर में पैसों की बात खुलकर और साफ़ करें।")),
    ("Rahu", 3): dict(
        line=("Rahu in your house of courage favours bold steps, online work and new contacts.",
              "साहस के भाव में राहु हिम्मत वाले कदम, ऑनलाइन काम और नए संपर्कों में साथ दे सकता है।"),
        do=("Take one bold step in online work or with new contacts.", "ऑनलाइन काम या नए संपर्कों में एक हिम्मत वाला कदम उठाएँ।")),
    ("Rahu", 4): dict(
        line=("Rahu in your house of home can leave things there a little unsettled, and a change of place may be on your mind.",
              "घर के भाव में राहु माहौल थोड़ा डाँवाडोल कर सकता है, और जगह बदलने का ख़याल मन में आ सकता है।"),
        do=("Settle one thing at home before you change another.", "घर में एक बात सुलझा लें, तभी दूसरी बदलें।")),
    ("Rahu", 5): dict(
        line=("Rahu in your house of learning and ideas can draw you to unusual subjects, and also to risky bets.",
              "पढ़ाई और विचारों के भाव में राहु कुछ अलग विषयों की ओर खींच सकता है, और जोखिम वाले दाँव की ओर भी।"),
        do=("Say no to speculation and quick-money offers.", "सट्टे और झटपट पैसे के लालच को मना करें।")),
    ("Rahu", 6): dict(
        line=("Rahu in your house of daily work can help you with rivals and with jobs that others find difficult.",
              "रोज़ के काम के भाव में राहु विरोधियों से निपटने और मुश्किल काम सँभालने में मदद कर सकता है।"),
        do=("Handle one difficult job at a time, calmly.", "मुश्किल काम एक-एक करके, शांत मन से निपटाएँ।")),
    ("Rahu", 7): dict(
        line=("Rahu in your house of partnership can bring in people from a different background, and doubts as well.",
              "साझेदारी के भाव में राहु अलग माहौल के लोगों से जोड़ सकता है, और साथ में कुछ शक भी ला सकता है।"),
        do=("Put partnership terms in writing, and talk doubts through early.", "साझेदारी की शर्तें लिखकर रखें, और मन में शक हो तो जल्दी बात कर लें।")),
    ("Rahu", 8): dict(
        line=("Rahu in your house of hidden matters can pull you towards research, and sudden changes may unsettle you.",
              "छिपी बातों के भाव में राहु खोजबीन की ओर खींच सकता है, और अचानक बदलाव थोड़ा बेचैन कर सकते हैं।"),
        do=("Don't lend or borrow in a hurry.", "जल्दबाज़ी में न उधार दें, न लें।")),
    ("Rahu", 9): dict(
        line=("Rahu in your house of fortune and travel can turn you towards foreign places or new beliefs, and towards arguments with "
              "elders.",
              "भाग्य और यात्रा के भाव में राहु विदेश या नए विचारों की ओर मोड़ सकता है, और बड़ों से बहस भी करा सकता है।"),
        do=("Hear your elders and teachers out before you disagree.", "असहमत हों, तब भी बड़ों और गुरुजनों की बात पूरी सुनें।")),
    ("Rahu", 10): dict(
        line=("Rahu in your career house can bring openings from technology, a new field or abroad, and some rivalry with them.",
              "करियर के भाव में राहु तकनीक, नए क्षेत्र या विदेश से मौक़े ला सकता है, और साथ में कुछ होड़ भी।"),
        do=("Keep work agreements in writing and stay out of office politics.", "काम के समझौते लिखकर रखें और दफ़्तर की राजनीति से दूर रहें।")),
    ("Rahu", 11): dict(
        line=("Rahu in your house of gains can bring money from technology, foreign links or new circles of people.",
              "लाभ के भाव में राहु तकनीक, विदेश के संपर्क या नए लोगों के ज़रिए कमाई करा सकता है।"),
        do=("Build new contacts, above all online or abroad.", "नए संपर्क बनाएँ, ख़ासकर ऑनलाइन या विदेश में।")),
    ("Rahu", 12): dict(
        line=("Rahu in your house of expenses can add costs for travel or foreign matters, and sleep may be restless.",
              "ख़र्च के भाव में राहु यात्रा या विदेश से जुड़ा ख़र्च बढ़ा सकता है, और नींद भी उचट सकती है।"),
        do=("Plan travel costs early.", "यात्रा का ख़र्च पहले से जोड़ लें।")),

    ("Ketu", 1): dict(
        line=("Ketu on your Moon sign can make you want more time alone, away from noise.",
              "केतु आपकी चंद्र राशि में है, इसलिए शोर से दूर, अकेले रहने का मन ज़्यादा कर सकता है।")),
    ("Ketu", 2): dict(
        line=("Ketu in your house of money can make you careless about saving, and words at home may be misread.",
              "धन के भाव में केतु बचत में लापरवाही करा सकता है, और घर में कही बात का कुछ और मतलब निकाला जा सकता है।")),
    ("Ketu", 3): dict(
        line=("Ketu in your house of courage can give you a calm kind of nerve, and small efforts may pay.",
              "साहस के भाव में केतु शांत हिम्मत दे सकता है, और छोटी कोशिशें भी काम आ सकती हैं।")),
    ("Ketu", 4): dict(
        line=("Ketu in your house of home can make you feel distant from it, even when you are there.",
              "घर के भाव में केतु की वजह से घर में रहते हुए भी मन कहीं और रह सकता है।")),
    ("Ketu", 5): dict(
        line=("Ketu in your house of learning can draw you to spiritual study, and a plan or two may bring some worry.",
              "पढ़ाई के भाव में केतु आध्यात्मिक बातों की ओर खींच सकता है, और एकाध योजना को लेकर चिंता रह सकती है।")),
    ("Ketu", 6): dict(
        line=("Ketu in your house of rivals can help old disputes lose their hold on you.",
              "विरोधियों के भाव में केतु पुराने झगड़ों की पकड़ ढीली कर सकता है।")),
    ("Ketu", 7): dict(
        line=("Ketu in your house of marriage and partnership can create some distance, so small gestures count.",
              "विवाह और साझेदारी के भाव में केतु कुछ दूरी ला सकता है, इसलिए छोटी-छोटी बातों से अपनापन जताएँ।")),
    ("Ketu", 8): dict(
        line=("Ketu in your house of hidden matters can deepen your interest in spiritual subjects, and sudden changes may unsettle you.",
              "छिपी बातों के भाव में केतु आध्यात्मिक विषयों में रुचि बढ़ा सकता है, और अचानक बदलाव थोड़ा बेचैन कर सकते हैं।")),
    ("Ketu", 9): dict(
        line=("Ketu in your house of fortune can turn you inward, and your views may differ from those of your elders.",
              "भाग्य के भाव में केतु मन को भीतर की ओर मोड़ सकता है, और बड़ों से राय अलग हो सकती है।")),
    ("Ketu", 10): dict(
        line=("Ketu in your career house can make you question your role or title, and colleagues may see things differently.",
              "करियर के भाव में केतु अपनी भूमिका या पद पर सवाल उठवा सकता है, और साथ काम करने वालों की राय अलग हो सकती है।")),
    ("Ketu", 11): dict(
        line=("Ketu in your house of gains can bring money without much chasing, often from quiet work.",
              "लाभ के भाव में केतु ज़्यादा भागदौड़ के बिना कमाई करा सकता है, अक्सर चुपचाप किए काम से।")),
    ("Ketu", 12): dict(
        line=("Ketu in your house of expenses can turn you towards prayer or quiet, and small costs may slip by unnoticed.",
              "ख़र्च के भाव में केतु पूजा-पाठ या एकांत की ओर मोड़ सकता है, और छोटे ख़र्च नज़र से छूट सकते हैं।")),
}

# What Saturn or Jupiter does to one matter of work, money or home, from inside the house or by looking at it (aspects.md:
# Jupiter protects what it looks at, Saturn's look brings discipline and delay). Clauses, joined by the engine; {part} is
# when, in plain words ("in the second half of the year"), so no topic section repeats the dates.
EFFECT = {
    ("Saturn", 10, "strain"): ("results at work may take longer to show{part}", "{part}काम के नतीजे आने में समय लग सकता है"),
    ("Saturn", 6, "strain"): ("daily work may ask for more patience{part}", "{part}रोज़ के काम में ज़्यादा सब्र लग सकता है"),
    ("Saturn", 6, "help"): ("hard work may bring good results{part}", "{part}मेहनत का अच्छा नतीजा मिल सकता है"),
    ("Saturn", 2, "strain"): ("savings may build slowly{part}", "{part}बचत धीरे-धीरे जुड़ सकती है"),
    ("Saturn", 11, "strain"): ("payments may come later than planned{part}", "{part}पैसा तय समय से देर में आ सकता है"),
    ("Saturn", 11, "help"): ("steady work may bring in more{part}", "{part}लगातार काम से कमाई बढ़ सकती है"),
    ("Saturn", 12, "strain"): ("spending needs a closer eye{part}", "{part}ख़र्च पर ज़्यादा नज़र रखनी अच्छी है"),
    ("Saturn", 4, "strain"): ("plans for a home or property may move slowly{part}", "{part}घर या ज़मीन की योजनाएँ धीमी चल सकती हैं"),
    ("Saturn", 7, "strain"): ("talks about marriage or a partnership may take time{part}", "{part}रिश्ते या साझेदारी की बात में समय लग सकता है"),
    ("Jupiter", 10, "help"): ("your work may get noticed more easily{part}", "{part}आपका काम लोगों की नज़र में आ सकता है"),
    ("Jupiter", 10, "strain"): ("your role or place of work may change{part}", "{part}काम की भूमिका या जगह बदल सकती है"),
    ("Jupiter", 6, "help"): ("the daily routine may get easier to handle{part}", "{part}रोज़ का काम सँभालना आसान लग सकता है"),
    ("Jupiter", 6, "strain"): ("the daily load may feel heavier{part}", "{part}रोज़ का काम भारी लग सकता है"),
    ("Jupiter", 2, "help"): ("savings and family life may feel easier{part}", "{part}बचत और घर-परिवार में आसानी हो सकती है"),
    ("Jupiter", 11, "help"): ("income may find better support{part}", "{part}आमदनी को अच्छा सहारा मिल सकता है"),
    ("Jupiter", 12, "strain"): ("unplanned costs may come up{part}", "{part}अनसोचे ख़र्च आ सकते हैं"),
    ("Jupiter", 4, "help"): ("home and property matters may go more smoothly{part}", "{part}घर और ज़मीन के काम आसानी से हो सकते हैं"),
    ("Jupiter", 4, "strain"): ("a move, repairs or a purchase may use up money{part}", "{part}घर बदलने, मरम्मत या ख़रीद में पैसा लग सकता है"),
    ("Jupiter", 7, "help"): ("relationships may feel warmer{part}", "{part}रिश्तों में अपनापन बढ़ सकता है"),
}

# When, without a date. Keyed by the share of the period a position covers (`rashi_story._part`).
PART = {
    "all": ("all through the {noun}", "पूरे {noun}"),
    "most": ("for most of the {noun}", "{noun} के ज़्यादातर समय"),
    "start": ("at the very start", "{noun} की शुरुआत में"),
    "first": ("in the first half", "{noun} के पहले हिस्से में"),
    "middle": ("in the middle of the {noun}", "{noun} के बीच में"),
    "second": ("in the second half", "{noun} के दूसरे हिस्से में"),
    "end": ("towards the end", "{noun} के आख़िर में"),
}

# What Saturn and Jupiter add up to in one stretch, said as life and not as positions. Keyed by the rule in
# `rashi_story.state_of`. A story uses each line once, so a state that comes back gets its second line, and then none.
STATE = {
    "both_good": (("Effort and openings may come together now, so don't hold back.",
                   "मेहनत और मौक़ा, दोनों साथ मिल सकते हैं, तो पीछे न हटें।"),
                  ("Your work and your luck may pull the same way, so move ahead.",
                   "काम और क़िस्मत एक ही तरफ़ चल सकते हैं, तो आगे बढ़ें।")),
    "saturn_good": (("Rely on your routine more than on luck now.", "इस समय क़िस्मत के भरोसे न रहें, अपनी दिनचर्या पर टिके रहें।"),
                    ("Keep to your own pace, because it is the regular work that tells.",
                     "अपनी रफ़्तार से चलते रहें, असर रोज़ के काम का ही होता है।")),
    "jupiter_good": (("Help may come even while the load stays, so accept it.", "बोझ रहते हुए भी मदद मिल सकती है, तो उसे लेने में झिझकें नहीं।"),
                     ("There may be good moments in the middle of the pressure, so make room for them.",
                      "दबाव के बीच भी अच्छे पल आ सकते हैं, उनके लिए जगह रखें।")),
    "jupiter_good_relief": (("The pressure may ease, so use the room to put one thing right.",
                             "दबाव कम हो सकता है, तो इस राहत में कोई एक बात ठीक कर लें।"),
                            ("What felt stuck may begin to move.", "जो अटका हुआ लग रहा था, वह चलना शुरू हो सकता है।")),
    "both_hard": (("Keep plans simple, and finish what is open.", "योजनाएँ सीधी रखें और अधूरे काम पूरे करें।"),
                  ("Hold steady, and save the big moves for later.", "अभी टिके रहें, बड़े कदम बाद के लिए रखें।")),
    "relief_saturn": (("The load is there, but advice from an elder or a teacher may make it lighter.",
                       "बोझ तो है, पर किसी बड़े या गुरु की सलाह उसे हल्का कर सकती है।"),
                      ("Good counsel may take some of the weight off, so ask before you act.",
                       "अच्छी सलाह कुछ बोझ हल्का कर सकती है, तो कदम उठाने से पहले पूछ लें।")),
    "relief_moon": (("Your mood may stay steadier than the events around you.", "आसपास जो भी चले, मन कुछ ठहरा रह सकता है।"),
                    ("A calm hour each day may keep you steady.", "रोज़ का एक शांत घंटा मन को थामे रख सकता है।")),
}

SAY = {
    "h_work": ("Work and name", "काम और नाम"),
    "h_money": ("Money", "पैसा"),
    "h_home": ("Home and relationships", "घर और रिश्ते"),
    "h_dates": ("Dates to know", "ध्यान रखने की तारीख़ें"),
    "h_do": ("What to do", "क्या करें"),
    "spends": ("Saturn spends {span} {in_house}.", "शनि {span} आपके {in_house} रहता है।"),
    "spends_moon": ("Saturn spends {span} on your Moon sign.", "शनि {span} आपकी चंद्र राशि में रहता है।"),
    "starts": ("The {noun} opens with {planet} {in_house}", "{noun} की शुरुआत में {planet} {in_house} है"),
    "moves": ("{planet} moves {into}", "{planet} {in_house} आता है"),
    "most": ("most of the {noun}", "{noun} के ज़्यादातर समय"),
    "part": ("the longest part of the {noun}", "{noun} के सबसे लंबे हिस्से में"),
    "all": ("all of the {noun}", "पूरे {noun}"),
    "ss_all": ("Sade Sati runs {when} for you, a slow and testing time that rewards patience.",
               "आपकी साढ़े साती {when} चलती है। यह धीमा और परखने वाला समय माना जाता है, जिसमें सब्र काम आता है।"),
    "ss_part": ("Sade Sati touches you {when}, a slow and testing time that rewards patience.",
                "{when} आप पर साढ़े साती है। यह धीमा और परखने वाला समय माना जाता है, जिसमें सब्र काम आता है।"),
    "ss_none": ("Sade Sati does not touch you in {name}.", "{name} में आप पर साढ़े साती नहीं है।"),
    "dated": ("{When}, {line}", "{when} {line}"),
    "light_comes": ("The lighter side comes {when}: {gift}.", "{when} कुछ बेहतर हो सकता है: {gift}।"),
    "light_returns": ("The lighter side comes back {when}: {gift}.", "{when} फिर कुछ बेहतर हो सकता है: {gift}।"),
    "more_comes": ("There is more to look forward to {when}: {gift}.", "{when} एक और अच्छी बात जुड़ सकती है: {gift}।"),
    "more_returns": ("There is more to look forward to again {when}: {gift}.", "{when} एक और अच्छी बात फिर जुड़ सकती है: {gift}।"),
    "heart": ("This is the part of life to watch most closely this {noun}.", "इस {noun} सबसे ज़्यादा ध्यान इसी हिस्से पर रखें।"),
    "heart_good": ("This is where your steady work may show most this {noun}.", "इस {noun} आपकी मेहनत का असर सबसे ज़्यादा यहीं दिख सकता है।"),
    "though": ("{a}, though {b}.", "{a}, पर {b}।"),
    "but": ("{a}, but {b}.", "{a}, पर {b}।"),
    "eases": ("{a}, but that may ease{part}.", "{a}, पर {part}कुछ राहत मिल सकती है।"),
    "and": ("{a}, and {b}.", "{a}, और {b}।"),
    "alone": ("{a}.", "{a}।"),
    "rest": ("The rest of the {noun} is quieter in this area, so your own effort sets the pace.",
             "बाकी {noun} इस मामले में शांत है, इसलिए रफ़्तार आपकी अपनी मेहनत से तय होती है।"),
    "quiet": ("The slow planets leave this part of your {noun} alone, so your own birth chart says more about it.",
              "धीमे ग्रह आपके {noun} के इस हिस्से को नहीं छूते, इसलिए इसके बारे में आपकी अपनी जन्म कुंडली ज़्यादा बताती है।"),
    "mainly": (", mainly {part}", "{part}"),
    "off_moon": ("Saturn leaves your Moon sign, and your head may feel clearer.", "शनि आपकी चंद्र राशि से निकलता है, और मन कुछ साफ़ लग सकता है।"),
    "node_moves": ("From this day {line}", "इस दिन से {line}"),
    "tag_best": ("the most open stretch", "सबसे खुला समय"),
    "tag_hard": ("the most demanding stretch", "सबसे मुश्किल समय"),
    "hard_relief": ("Go slowly, and let someone experienced look at the big decisions.",
                    "धीरे चलें, और बड़े फ़ैसले किसी अनुभवी से पूछकर लें।"),
    "hard": ("Keep plans light, and let the smaller things wait.", "योजनाएँ हल्की रखें और छोटी बातों को रुकने दें।"),
    "wait": ("If something new can wait, keep it for {span}, your most open stretch.",
             "कोई नया काम रुक सकता है, तो उसे {span} के लिए रखें। वही आपका सबसे खुला समय है।"),
    "ours": ("This is our reading, joined from the planet positions listed below. It shows tendencies, not certainties, and "
             "your birth chart and dasha come first.",
             "यह हमारी अपनी व्याख्या है, जो नीचे दी गई ग्रह स्थितियों को जोड़कर बनी है। यह रुझान बताता है, पक्की बात नहीं, और आपकी जन्म "
             "कुंडली और दशा पहले आती हैं।"),
    "basis": ("What this is based on", "यह किस पर आधारित है"),
    "fact": ("{planet} is in the {nth} house from your Moon sign {when}. That house stands for: {rules}. The classical "
             "table counts the position as {verdict}, with the result \"{result}\".",
             "{when} {planet} आपकी चंद्र राशि से भाव {nth} में है। यह भाव इनका है: {rules}। शास्त्रीय तालिका इस स्थिति को {verdict} गिनती है, और इसका फल \"{result}\" बताती है।"),
    "fact_soft": ("{planet} is in the {nth} house from your Moon sign {when}. That house stands for: {rules}. The classical "
                  "table counts the position as {verdict}; its result is worded harshly, and we read it only as a reason for care.",
                  "{when} {planet} आपकी चंद्र राशि से भाव {nth} में है। यह भाव इनका है: {rules}। शास्त्रीय तालिका इस स्थिति को {verdict} गिनती है; इसका फल कठोर शब्दों में है, और "
                  "हम इसे केवल सावधानी की वजह मानते हैं।"),
    "fact_looks": ("From there it looks at the {a}, {b} and {c} houses.", "वहाँ से उसकी दृष्टि भाव {a}, {b} और {c} पर है।"),
    "good": ("favourable", "अनुकूल"),
    "not_good": ("unfavourable", "अनुकूल नहीं"),
    "stands_for": ("{planet} stands for: {rules}.", "{planet} इनका कारक है: {rules}।"),
    "looks_note": ("A house Jupiter looks at is read as supported, and one Saturn looks at as slower. That is where the lines "
                   "about help and delay come from.",
                   "जिस भाव पर गुरु की दृष्टि हो उसे सहारा मिला हुआ पढ़ा जाता है, और जिस पर शनि की हो उसे धीमा। मदद और देरी की बातें यहीं से "
                   "आती हैं।"),
}

# The classical per-house result, verbatim from vedic_reference.md section 2A-quater, and our Hindi rendering of it.
# "nodes" is the source's single list for Rahu and Ketu. SOFT cells are never quoted on a page (see `fact_soft`).
RESULT = {
    ("Jupiter", 1): ("Travelling and fear, rewards", "यात्रा और भय, पुरस्कार"),
    ("Jupiter", 2): ("profits and gain of money", "मुनाफ़ा और धन का लाभ"),
    ("Jupiter", 3): ("obstacles, ill-health", "रुकावटें, खराब स्वास्थ्य"),
    ("Jupiter", 4): ("loss of money and expenses", "धन की हानि और व्यय"),
    ("Jupiter", 5): ("happiness, birth of children and pleasure", "सुख, संतान का जन्म और आनंद"),
    ("Jupiter", 6): ("grief and misery", "शोक और संताप"),
    ("Jupiter", 7): ("good health and fortune", "अच्छा स्वास्थ्य और भाग्य"),
    ("Jupiter", 8): ("danger and dissatisfaction", "खतरा और असंतोष"),
    ("Jupiter", 9): ("access to wealth and risk of losing position and reputation", "धन तक पहुँच और पद तथा प्रतिष्ठा खोने का जोखिम"),
    ("Jupiter", 10): ("separation, loss of health and wealth", "अलगाव, स्वास्थ्य और धन की हानि"),
    ("Jupiter", 11): ("profit and success in undertakings", "मुनाफ़ा और हाथ में लिए गए कार्यों में सफलता"),
    ("Jupiter", 12): ("affliction and unexpected troubles and mental worry", "कष्ट, अचानक परेशानियाँ और मानसिक चिंता"),
    ("Saturn", 1): ("Danger and loss of money", "खतरा और धन की हानि"),
    ("Saturn", 2): ("sorrow and accidents", "दुख और दुर्घटनाएँ"),
    ("Saturn", 3): ("gain and prosperity", "लाभ और समृद्धि"),
    ("Saturn", 4): ("expenses, sickness and worry", "व्यय, बीमारी और चिंता"),
    ("Saturn", 5): ("grief and trouble", "शोक और परेशानी"),
    ("Saturn", 6): ("happiness and access to property", "सुख और संपत्ति तक पहुँच"),
    ("Saturn", 7): ("mental and physical affliction and great suffering", "मानसिक और शारीरिक पीड़ा तथा बड़ा कष्ट"),
    ("Saturn", 8): ("fear, bad reputation and worry", "भय, बदनामी और चिंता"),
    ("Saturn", 9): ("loss of money, ill-health and misfortune", "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य"),
    ("Saturn", 10): ("loss of wealth", "धन की हानि"),
    ("Saturn", 11): ("cruelty and access to money", "क्रूरता और धन तक पहुँच"),
    ("Saturn", 12): ("danger, worry and financial strain", "खतरा, चिंता और आर्थिक दबाव"),
    ("nodes", 1): ("Sickness and fear", "बीमारी और भय"),
    ("nodes", 2): ("loss of wealth, quarrelling and misunderstandings", "धन की हानि, झगड़े और ग़लतफ़हमियाँ"),
    ("nodes", 3): ("happiness and good finances", "सुख और अच्छी आर्थिक स्थिति"),
    ("nodes", 4): ("sickness, danger and sorrow", "बीमारी, खतरा और दुख"),
    ("nodes", 5): ("financial loss and worry", "आर्थिक हानि और चिंता"),
    ("nodes", 6): ("pleasure and happiness", "आनंद और सुख"),
    ("nodes", 7): ("loss and fear", "हानि और भय"),
    ("nodes", 8): ("danger to life", "जीवन को खतरा"),
    ("nodes", 9): ("quarrelling, mental worry and loss", "झगड़े, मानसिक चिंता और हानि"),
    ("nodes", 10): ("enmity", "शत्रुता"),
    ("nodes", 11): ("happiness and acquisition of money", "सुख और धन की प्राप्ति"),
    ("nodes", 12): ("expenses and danger", "व्यय और खतरा"),
}
SOFT = frozenset({("nodes", 8), ("Saturn", 2), ("Saturn", 7)})
