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

The Hindi is written beside the English, not translated later, so an entry cannot exist in one language only. It has not
been read by a native Hindi reader (#2079).

Nothing here names a sign, a year or a date. Adding the Sun, Mars, Mercury and Venus for a monthly story is adding their
twelve entries each (their results are in section 2A-quinquies).
"""
from __future__ import annotations

EN, HI = 0, 1
PLANET = {"Saturn": ("Saturn", "शनि"), "Jupiter": ("Jupiter", "गुरु"), "Rahu": ("Rahu", "राहु"), "Ketu": ("Ketu", "केतु")}

# The house as the reader hears it. Hindi in the oblique, so "में" or "पर" can follow.
HOUSE = {
    1: ("your Moon sign", "आपकी चंद्र राशि"),
    2: ("your house of money and family", "आपके धन और परिवार के भाव"),
    3: ("your house of courage and communication", "आपके साहस और संवाद के भाव"),
    4: ("your house of home, land and vehicles", "आपके घर, ज़मीन और वाहन के भाव"),
    5: ("your house of children, learning and ideas", "आपके संतान, शिक्षा और विचारों के भाव"),
    6: ("your house of daily work and rivals", "आपके रोज़ के काम और विरोधियों के भाव"),
    7: ("your house of marriage and partnership", "आपके विवाह और साझेदारी के भाव"),
    8: ("your house of debts, inheritance and hidden matters", "आपके कर्ज़, विरासत और छिपी बातों के भाव"),
    9: ("your house of fortune, higher learning and long journeys", "आपके भाग्य, उच्च शिक्षा और लंबी यात्रा के भाव"),
    10: ("your house of career and public name", "आपके करियर और नाम के भाव"),
    11: ("your house of income and gains", "आपके आमदनी और लाभ के भाव"),
    12: ("your house of expenses, rest and places far from home", "आपके ख़र्च, आराम और घर से दूर की जगहों के भाव"),
}

# The same house as the matters it covers, for "Jupiter turns to ..." (the Hindi sentence uses HOUSE).
MATTERS = {1: "your Moon sign", 2: "your money and family", 3: "your courage and communication",
           4: "your home, land and vehicles", 5: "your children, learning and ideas", 6: "your daily work and rivals",
           7: "your marriage and partnerships", 8: "your debts, inheritance and hidden matters",
           9: "your fortune, higher learning and long journeys", 10: "your career and public name",
           11: "your income and gains", 12: "your expenses, rest and places far from home"}

# (planet, house) -> head: a short phrase for the headline; line: what it may feel like; do: one piece of advice.
# The nodes have no head, and Ketu no advice: the story never asks for them.
CELL = {
    ("Saturn", 1): dict(
        head=("A slower, heavier time that asks for patience", "धीमा और भारी समय, जो धैर्य माँगता है"),
        line=("Decisions may feel slower and your energy lower, and money needs more care than usual.",
              "फ़ैसले धीमे और ऊर्जा कम लग सकती है, और पैसों का ध्यान सामान्य से ज़्यादा रखना अच्छा रहता है।"),
        do=("Protect your sleep, keep your routine simple and go slowly with new loans.",
            "नींद का ध्यान रखें, दिनचर्या सरल रखें और नया कर्ज़ सोच-समझकर लें।")),
    ("Saturn", 2): dict(
        head=("Careful money and careful words", "पैसों और बोलचाल में सावधानी"),
        line=("Savings may grow slowly, and talks at home may need more patience.",
              "बचत धीरे बढ़ सकती है, और घर की बातचीत में ज़्यादा धैर्य लग सकता है।"),
        do=("Save a fixed amount every month and choose your words gently at home.",
            "हर महीने एक तय रकम बचाएँ और घर में नरमी से बात करें।")),
    ("Saturn", 3): dict(
        head=("Effort that pays", "मेहनत का फल"),
        line=("Steady effort is linked with gain here, and you may find the courage for things you had put off.",
              "यहाँ लगातार मेहनत लाभ से जुड़ी है, और टाले हुए कामों के लिए हिम्मत मिल सकती है।"),
        do=("Start the work you have been putting off, and give it time every week.",
            "जो काम टल रहा है उसे शुरू करें, और हर हफ़्ते उसे समय दें।")),
    ("Saturn", 4): dict(
        head=("More duties at home", "घर की ज़्यादा ज़िम्मेदारियाँ"),
        line=("Repairs, property matters or family duties may take more of your time and money.",
              "मरम्मत, संपत्ति के काम या परिवार की ज़िम्मेदारियाँ ज़्यादा समय और पैसा ले सकती हैं।"),
        do=("Deal with home repairs early and keep some money aside for them.",
            "घर की मरम्मत समय पर करवा लें और उसके लिए कुछ पैसा अलग रखें।")),
    ("Saturn", 5): dict(
        head=("Slow, steady progress in studies and plans", "पढ़ाई और योजनाओं में धीमी प्रगति"),
        line=("Studies, plans for children or creative work may move slower than you hope.",
              "पढ़ाई, संतान से जुड़ी योजनाएँ या रचनात्मक काम उम्मीद से धीमे चल सकते हैं।"),
        do=("Break big plans into small weekly steps, and stay away from speculation.",
            "बड़ी योजनाओं को हर हफ़्ते के छोटे कदमों में बाँटें, और सट्टे से दूर रहें।")),
    ("Saturn", 6): dict(
        head=("A firmer hold on rivals and old problems", "विरोधियों और पुरानी परेशानियों पर पकड़"),
        line=("Hard work is linked with good results here, and an old dispute or pending work may get settled.",
              "यहाँ मेहनत अच्छे फल से जुड़ी है, और कोई पुराना विवाद या रुका काम निपट सकता है।"),
        do=("Clear pending work and old disputes while this support lasts.",
            "जब तक यह सहारा है, रुके काम और पुराने विवाद निपटा लें।")),
    ("Saturn", 7): dict(
        head=("Relationships that need patience", "रिश्तों में धैर्य की ज़रूरत"),
        line=("A spouse or partner may need more of your time, and agreements may take longer.",
              "जीवनसाथी या साझेदार को आपका ज़्यादा समय चाहिए हो सकता है, और समझौतों में देर लग सकती है।"),
        do=("Give your partner regular time, and don't rush an agreement.",
            "अपने साथी को नियमित समय दें, और किसी समझौते में जल्दी न करें।")),
    ("Saturn", 8): dict(
        head=("A time to move carefully", "सँभलकर चलने का समय"),
        line=("Pending matters may cause delay and worry, so a quiet, careful pace suits you better.",
              "रुके हुए मामले देर और चिंता दे सकते हैं, इसलिए शांत और सँभली हुई चाल बेहतर रहेगी।"),
        do=("Keep your papers and dues in order, and avoid needless risks.",
            "काग़ज़ और भुगतान समय पर रखें, और बेवजह का जोखिम न लें।")),
    ("Saturn", 9): dict(
        head=("Effort that matters more than luck", "क़िस्मत से ज़्यादा मेहनत का साथ"),
        line=("Results may come late, and you may have to rely on your own effort more than on luck.",
              "नतीजे देर से मिल सकते हैं, और क़िस्मत से ज़्यादा अपनी मेहनत पर भरोसा करना पड़ सकता है।"),
        do=("Take advice from a teacher or an elder before a big step.",
            "किसी बड़े कदम से पहले गुरु या बड़े-बुज़ुर्ग की सलाह लें।")),
    ("Saturn", 10): dict(
        head=("More responsibility at work", "काम में बढ़ी हुई ज़िम्मेदारी"),
        line=("Work may bring more responsibility and slower rewards.",
              "काम में ज़िम्मेदारी बढ़ सकती है और फल धीरे मिल सकता है।"),
        do=("Finish what you have promised at work before you take on more.",
            "नया काम लेने से पहले वह पूरा करें जिसका वादा किया है।")),
    ("Saturn", 11): dict(
        head=("Income from steady work", "लगातार मेहनत से आमदनी"),
        line=("Income from steady work may improve, though some dealings with people can feel cold.",
              "लगातार मेहनत से आमदनी सुधर सकती है, पर लोगों के साथ कुछ व्यवहार रूखा लग सकता है।"),
        do=("Use any extra income to save or to clear a loan.",
            "अतिरिक्त आमदनी से बचत करें या कोई कर्ज़ चुकाएँ।")),
    ("Saturn", 12): dict(
        head=("More spending and less rest", "ज़्यादा ख़र्च और कम आराम"),
        line=("Expenses may rise and rest may be short, sometimes because of work or travel away from home.",
              "ख़र्च बढ़ सकता है और आराम कम मिल सकता है, कभी घर से दूर के काम या यात्रा की वजह से।"),
        do=("Set a monthly spending limit and protect your sleep.",
            "हर महीने ख़र्च की सीमा तय करें और नींद का ध्यान रखें।")),

    ("Jupiter", 1): dict(
        head=("travel, change and some rewards", "यात्रा, बदलाव और कुछ अच्छे फल"),
        line=("Travel or a change of plans may unsettle you a little, and some rewards may come with it.",
              "यात्रा या योजनाओं में बदलाव थोड़ा बेचैन कर सकता है, और उसके साथ कुछ अच्छे फल भी मिल सकते हैं।"),
        do=("Accept useful travel, and keep your plans flexible.",
            "काम की यात्रा के लिए तैयार रहें और योजनाओं में लचीलापन रखें।")),
    ("Jupiter", 2): dict(
        head=("better savings and family support", "बचत और परिवार का बेहतर साथ"),
        line=("Savings may improve, and family matters may feel easier.",
              "बचत सुधर सकती है, और परिवार के मामले आसान लग सकते हैं।"),
        do=("Put part of any extra income into savings.", "अतिरिक्त आमदनी का एक हिस्सा बचत में डालें।")),
    ("Jupiter", 3): dict(
        head=("progress that needs extra effort", "ज़्यादा कोशिश से आगे बढ़ना"),
        line=("Plans may meet small obstacles, so progress depends on your own effort.",
              "योजनाओं में छोटी रुकावटें आ सकती हैं, इसलिए आगे बढ़ना आपकी अपनी कोशिश पर टिका है।"),
        do=("Keep your plans small, and rest when you are tired.",
            "योजनाएँ छोटी रखें, और थकान हो तो आराम करें।")),
    ("Jupiter", 4): dict(
        head=("attention and spending on the home", "घर पर ध्यान और ख़र्च"),
        line=("A move, repairs or a purchase for the home may take your attention, and money may go out with it.",
              "घर बदलने, मरम्मत या घर की ख़रीद पर ध्यान जा सकता है, और उसमें पैसा भी ख़र्च हो सकता है।"),
        do=("Set a budget before you spend on the home or a vehicle.",
            "घर या वाहन पर ख़र्च करने से पहले बजट तय करें।")),
    ("Jupiter", 5): dict(
        head=("happier news around children, learning and ideas", "संतान, पढ़ाई और नए विचारों से ख़ुशी"),
        line=("Children, studies and new ideas may bring you happiness.",
              "संतान, पढ़ाई और नए विचार आपको ख़ुशी दे सकते हैं।"),
        do=("Give time to learning, to children or to a creative plan.",
            "पढ़ाई, बच्चों या किसी रचनात्मक योजना को समय दें।")),
    ("Jupiter", 6): dict(
        head=("a run of routine work", "रोज़ के काम का दबाव"),
        line=("Daily work may feel heavier and its rewards smaller.",
              "रोज़ का काम भारी और उसका फल कम लग सकता है।"),
        do=("Keep to your routine, and don't take small setbacks to heart.",
            "अपनी दिनचर्या पर टिके रहें और छोटी नाकामियों को दिल पर न लें।")),
    ("Jupiter", 7): dict(
        head=("warmth in marriage and partnerships", "विवाह और साझेदारी में अपनापन"),
        line=("Marriage and partnerships may feel easier, and people may be more willing to work with you.",
              "विवाह और साझेदारी में सहजता आ सकती है, और लोग आपके साथ काम करने को ज़्यादा तैयार हो सकते हैं।"),
        do=("Use this time for an honest talk about marriage or a partnership.",
            "विवाह या साझेदारी पर खुलकर बात करने के लिए यह समय लें।")),
    ("Jupiter", 8): dict(
        head=("some restlessness about money and plans", "पैसों और योजनाओं को लेकर बेचैनी"),
        line=("You may feel unsatisfied even when things are moving, so hurried money decisions are best avoided.",
              "काम चलते हुए भी मन असंतुष्ट रह सकता है, इसलिए पैसों के फ़ैसले जल्दी में न लें।"),
        do=("Wait a week before any large money decision.",
            "पैसों के किसी बड़े फ़ैसले से पहले एक हफ़्ता रुकें।")),
    ("Jupiter", 9): dict(
        head=("a lift in fortune and learning", "भाग्य और पढ़ाई में बढ़त"),
        line=("Fortune, higher studies or travel may open up, though your position at work needs some care.",
              "भाग्य, ऊँची पढ़ाई या यात्रा के रास्ते खुल सकते हैं, पर काम में अपने पद का ध्यान रखें।"),
        do=("Apply for the course, trip or opening you have been considering.",
            "जिस कोर्स, यात्रा या मौके के बारे में सोच रहे हैं, उसके लिए आवेदन करें।")),
    ("Jupiter", 10): dict(
        head=("changes in your role at work", "काम की भूमिका में बदलाव"),
        line=("Your role or place of work may change, and progress may not feel smooth.",
              "काम की भूमिका या जगह बदल सकती है, और आगे बढ़ना उतना आसान नहीं लग सकता।"),
        do=("Keep your work visible, and don't leave one job before the next is firm.",
            "अपना काम लोगों को दिखने दें, और नई नौकरी पक्की होने से पहले पुरानी न छोड़ें।")),
    ("Jupiter", 11): dict(
        head=("gains and success in what you take on", "लाभ और हाथ में लिए कामों में सफलता"),
        line=("Income may rise, and the things you take on may go well.",
              "आमदनी बढ़ सकती है, और हाथ में लिए काम अच्छे चल सकते हैं।"),
        do=("Ask for the raise, the order or the help you have been waiting for.",
            "जिस बढ़ोतरी, ऑर्डर या मदद का इंतज़ार है, उसके लिए बात करें।")),
    ("Jupiter", 12): dict(
        head=("some unplanned expenses", "कुछ अनसोचे ख़र्च"),
        line=("Unplanned expenses or worry may come up, and some quiet time may help.",
              "अनसोचे ख़र्च या चिंता आ सकती है, और थोड़ा शांत समय मदद कर सकता है।"),
        do=("Keep a reserve for expenses you didn't plan.", "अनसोचे ख़र्चों के लिए कुछ पैसा अलग रखें।")),

    ("Rahu", 1): dict(
        line=("Rahu on your Moon sign can make you ambitious and restless at once, so worry may run ahead of the facts.",
              "राहु आपकी चंद्र राशि में महत्वाकांक्षा और बेचैनी दोनों बढ़ा सकता है, इसलिए चिंता असल बात से आगे निकल सकती है।"),
        do=("Check the facts before you worry or react.", "चिंता करने या जवाब देने से पहले बात की जाँच करें।")),
    ("Rahu", 2): dict(
        line=("Rahu here can bring unusual ways to earn, and also misunderstandings at home about money.",
              "यहाँ राहु कमाई के अलग रास्ते दे सकता है, और पैसों को लेकर घर में ग़लतफ़हमी भी।"),
        do=("Keep money matters at home open and clear.", "घर में पैसों की बात खुली और साफ़ रखें।")),
    ("Rahu", 3): dict(
        line=("Rahu in your house of courage and communication favours bold steps, online work and new contacts.",
              "आपके साहस और संवाद के भाव में राहु हिम्मत भरे कदम, ऑनलाइन काम और नए संपर्कों का साथ देता है।"),
        do=("Take one bold step in online work or with new contacts.",
            "ऑनलाइन काम या नए संपर्कों में एक हिम्मत भरा कदम उठाएँ।")),
    ("Rahu", 4): dict(
        line=("Rahu here can make home life feel unsettled, and a change of place may be on your mind.",
              "यहाँ राहु घर के माहौल को अस्थिर कर सकता है, और जगह बदलने का विचार मन में रह सकता है।"),
        do=("Settle one thing at home before you change another.", "घर में एक बात सुलझाने के बाद ही दूसरी बदलें।")),
    ("Rahu", 5): dict(
        line=("Rahu in your house of children, learning and ideas can draw you to unusual subjects, and also to risky bets.",
              "आपके संतान, शिक्षा और विचारों के भाव में राहु अलग तरह के विषयों की ओर खींच सकता है, और जोखिम भरे दाँव की ओर भी।"),
        do=("Stay away from speculation and quick-money offers.", "सट्टे और जल्दी पैसा बनाने के लालच से दूर रहें।")),
    ("Rahu", 6): dict(
        line=("Rahu here can help you handle rivals and work that others find difficult.",
              "यहाँ राहु विरोधियों और मुश्किल कामों को सँभालने में मदद कर सकता है।"),
        do=("Take on a difficult task that others avoid.", "वह मुश्किल काम हाथ में लें जिससे दूसरे बचते हैं।")),
    ("Rahu", 7): dict(
        line=("Rahu here can bring people from a different background into your life, and also doubts in a partnership.",
              "यहाँ राहु अलग पृष्ठभूमि के लोगों से जोड़ सकता है, और साझेदारी में शक भी पैदा कर सकता है।"),
        do=("Put partnership terms in writing and talk doubts through early.",
            "साझेदारी की शर्तें लिखित में रखें और शक पर समय रहते बात करें।")),
    ("Rahu", 8): dict(
        line=("Rahu in your house of debts, inheritance and hidden matters can pull you towards research, and sudden "
              "changes may unsettle you.",
              "आपके कर्ज़, विरासत और छिपी बातों के भाव में राहु खोजबीन की ओर खींच सकता है, और अचानक बदलाव बेचैन कर सकते हैं।"),
        do=("Avoid needless risks, and don't lend or borrow in a hurry.",
            "बेवजह का जोखिम न लें, और जल्दी में उधार न दें, न लें।")),
    ("Rahu", 9): dict(
        line=("Rahu in your house of fortune, higher learning and long journeys can turn you towards foreign places or "
              "new beliefs, and also towards arguments with elders.",
              "आपके भाग्य, उच्च शिक्षा और लंबी यात्रा के भाव में राहु विदेश या नए विचारों की ओर मोड़ सकता है, और बड़ों से बहस की ओर भी।"),
        do=("Hear your elders and teachers out before you disagree.", "असहमत होने से पहले बड़ों और गुरुजनों की बात पूरी सुनें।")),
    ("Rahu", 10): dict(
        line=("Rahu here can bring openings from technology, a new field or abroad, and also rivalry at work.",
              "यहाँ राहु तकनीक, नए क्षेत्र या विदेश से मौके दे सकता है, और काम में विरोध भी।"),
        do=("Keep work agreements in writing and stay out of office politics.",
            "काम के समझौते लिखित में रखें और दफ़्तर की राजनीति से दूर रहें।")),
    ("Rahu", 11): dict(
        line=("Rahu here can bring gains from technology, foreign links or new circles of people.",
              "यहाँ राहु तकनीक, विदेशी संपर्क या नए लोगों से लाभ दे सकता है।"),
        do=("Build new contacts, above all online or abroad.", "नए संपर्क बनाएँ, ख़ासकर ऑनलाइन या विदेश में।")),
    ("Rahu", 12): dict(
        line=("Rahu here can bring spending on travel or foreign matters, and restless sleep.",
              "यहाँ राहु यात्रा या विदेश से जुड़ा ख़र्च बढ़ा सकता है, और नींद बेचैन कर सकता है।"),
        do=("Plan travel costs early and keep a fixed bedtime.", "यात्रा का ख़र्च पहले से तय करें और सोने का समय एक रखें।")),

    ("Ketu", 1): dict(
        line=("Ketu on your Moon sign can make you want more time alone, away from noise.",
              "केतु आपकी चंद्र राशि में अकेले और शांत समय की इच्छा बढ़ा सकता है।")),
    ("Ketu", 2): dict(
        line=("Ketu here can make you careless about saving, and words at home may be misread.",
              "यहाँ केतु बचत के प्रति लापरवाह कर सकता है, और घर में बात का ग़लत मतलब निकल सकता है।")),
    ("Ketu", 3): dict(
        line=("Ketu in your house of courage and communication can give you a calm kind of courage, and small efforts may pay.",
              "आपके साहस और संवाद के भाव में केतु शांत हिम्मत दे सकता है, और छोटी कोशिशों का फल मिल सकता है।")),
    ("Ketu", 4): dict(
        line=("Ketu here can make you feel distant from home, even when you are in it.",
              "यहाँ केतु घर में रहते हुए भी घर से दूरी का एहसास दे सकता है।")),
    ("Ketu", 5): dict(
        line=("Ketu in your house of children, learning and ideas can draw you to spiritual study, and plans may bring some worry.",
              "आपके संतान, शिक्षा और विचारों के भाव में केतु आध्यात्मिक पढ़ाई की ओर खींच सकता है, और योजनाओं को लेकर कुछ चिंता रह सकती है।")),
    ("Ketu", 6): dict(
        line=("Ketu here can help old disputes lose their hold on you.",
              "यहाँ केतु पुराने विवादों की पकड़ ढीली करने में मदद कर सकता है।")),
    ("Ketu", 7): dict(
        line=("Ketu here can create some distance in a marriage or partnership.",
              "यहाँ केतु विवाह या साझेदारी में कुछ दूरी ला सकता है।")),
    ("Ketu", 8): dict(
        line=("Ketu in your house of debts, inheritance and hidden matters can deepen your interest in spiritual subjects, and "
              "sudden changes may unsettle you.",
              "आपके कर्ज़, विरासत और छिपी बातों के भाव में केतु आध्यात्मिक विषयों में रुचि बढ़ा सकता है, और अचानक बदलाव बेचैन कर सकते हैं।")),
    ("Ketu", 9): dict(
        line=("Ketu in your house of fortune, higher learning and long journeys can turn you inward, and views may differ from "
              "those of your elders.",
              "आपके भाग्य, उच्च शिक्षा और लंबी यात्रा के भाव में केतु मन को भीतर की ओर मोड़ सकता है, और बड़ों से विचार अलग हो सकते हैं।")),
    ("Ketu", 10): dict(
        line=("Ketu here can make you question your role or title, and colleagues may see things differently.",
              "यहाँ केतु अपनी भूमिका या पद पर सवाल उठवा सकता है, और सहकर्मियों से मतभेद हो सकते हैं।")),
    ("Ketu", 11): dict(
        line=("Ketu here can bring gains without much chasing, often from quiet work.",
              "यहाँ केतु ज़्यादा भागदौड़ के बिना लाभ दे सकता है, अक्सर शांत काम से।")),
    ("Ketu", 12): dict(
        line=("Ketu here can turn you towards prayer or retreat, and small expenses may slip by unnoticed.",
              "यहाँ केतु प्रार्थना या एकांत की ओर मोड़ सकता है, और छोटे ख़र्च ध्यान से निकल सकते हैं।")),
}

# A planet looking at a house (aspects.md: Jupiter protects what it looks at; Saturn's look brings discipline and delay).
# {when} is filled by the engine. Only the houses the topic sections read.
LOOK = {
    ("Jupiter", 10): ("Jupiter supports your career and public name {when}.", "{when} गुरु की दृष्टि आपके करियर और नाम को सहारा देती है।"),
    ("Jupiter", 6): ("Jupiter's support makes daily work easier to handle {when}.", "{when} गुरु की दृष्टि से रोज़ का काम सँभालना आसान लग सकता है।"),
    ("Jupiter", 2): ("Jupiter supports savings and family {when}.", "{when} गुरु की दृष्टि बचत और परिवार को सहारा देती है।"),
    ("Jupiter", 11): ("Jupiter supports income and gains {when}.", "{when} गुरु की दृष्टि आमदनी और लाभ को सहारा देती है।"),
    ("Jupiter", 4): ("Jupiter supports home and property matters {when}.", "{when} गुरु की दृष्टि घर और संपत्ति के कामों को सहारा देती है।"),
    ("Jupiter", 7): ("Jupiter supports marriage and partnerships {when}.", "{when} गुरु की दृष्टि विवाह और साझेदारी को सहारा देती है।"),
    ("Saturn", 10): ("Results at work may come slower {when}, as Saturn looks at your career.",
                     "{when} शनि की दृष्टि आपके करियर पर है, इसलिए काम के नतीजे धीरे मिल सकते हैं।"),
    ("Saturn", 6): ("Daily work may ask for more patience {when}, as Saturn looks at it.",
                    "{when} शनि की दृष्टि रोज़ के काम पर है, इसलिए उसमें ज़्यादा धैर्य लग सकता है।"),
    ("Saturn", 2): ("Savings may grow slower {when}, as Saturn looks at them.",
                    "{when} शनि की दृष्टि बचत पर है, इसलिए वह धीरे बढ़ सकती है।"),
    ("Saturn", 11): ("Payments and gains may come later than planned {when}, as Saturn looks at them.",
                     "{when} शनि की दृष्टि आमदनी पर है, इसलिए भुगतान और लाभ देर से मिल सकते हैं।"),
    ("Saturn", 4): ("Plans for home or property may move slower {when}, as Saturn looks at them.",
                    "{when} शनि की दृष्टि घर पर है, इसलिए घर या संपत्ति की योजनाएँ धीमी चल सकती हैं।"),
    ("Saturn", 7): ("Talks about marriage or a partnership may take longer {when}, as Saturn looks at them.",
                    "{when} शनि की दृष्टि विवाह और साझेदारी पर है, इसलिए इन बातों में ज़्यादा समय लग सकता है।"),
}

# What the slow planets add up to in one stretch. Keyed by the rule in `rashi_story.state_of`.
STATE = {
    "both_good": ("Effort and opportunity may work together now.", "इस समय मेहनत और मौका साथ चल सकते हैं।"),
    "saturn_good": ("Steady effort may count for more than luck now.", "इस समय क़िस्मत से ज़्यादा लगातार मेहनत काम आ सकती है।"),
    "jupiter_good": ("Help may come now, even while Saturn keeps some weight on you.",
                     "इस समय मदद मिल सकती है, भले ही शनि कुछ भार बनाए रखे।"),
    "jupiter_good_relief": ("Support comes in: Jupiter now looks straight at Saturn, so the pressure may ease.",
                            "सहारा मिलता है: गुरु की दृष्टि अब सीधे शनि पर है, इसलिए दबाव कम हो सकता है।"),
    "both_hard": ("Neither planet is in an easy place, so keep plans simple and finish what is open.",
                  "दोनों में से कोई ग्रह आसान जगह पर नहीं है, इसलिए योजनाएँ सरल रखें और अधूरे काम पूरे करें।"),
    "relief_saturn": ("Neither planet is in an easy place, but Jupiter's look softens Saturn's pressure.",
                      "दोनों में से कोई ग्रह आसान जगह पर नहीं है, पर गुरु की दृष्टि शनि का दबाव हल्का करती है।"),
    "relief_moon": ("Neither planet is in an easy place, but Jupiter's look on your Moon sign gives some protection.",
                    "दोनों में से कोई ग्रह आसान जगह पर नहीं है, पर आपकी चंद्र राशि पर गुरु की दृष्टि कुछ सुरक्षा देती है।"),
}

SAY = {
    "h_work": ("Work and name", "काम और नाम"),
    "h_money": ("Money", "पैसा"),
    "h_home": ("Home and relationships", "घर और रिश्ते"),
    "h_dates": ("Dates to know", "ध्यान रखने की तारीख़ें"),
    "h_do": ("What to do", "क्या करें"),
    "spends": ("Saturn spends {span} {in_house}.", "शनि {span} {in_house} रहता है।"),
    "most": ("most of the {noun}", "{noun} के ज़्यादातर समय"),
    "part": ("the longest part of the {noun}", "{noun} के सबसे लंबे हिस्से में"),
    "all": ("all of the {noun}", "पूरे {noun}"),
    "ss_all": ("Sade Sati runs {when} for you, a slow and testing time that rewards patience.",
               "आपकी साढ़े साती {when} चलती है; यह धीमा और परखने वाला समय है, जो धैर्य का फल देता है।"),
    "ss_part": ("Sade Sati applies to you {when}, a slow and testing time that rewards patience.",
                "{when} आप पर साढ़े साती है; यह धीमा और परखने वाला समय है, जो धैर्य का फल देता है।"),
    "ss_none": ("Sade Sati does not touch you in {name}.", "{name} में आप पर साढ़े साती नहीं है।"),
    "dated": ("{When}, {line}", "{when} {line}"),
    "quiet": ("None of the slow planets is in this part of your chart or looks at it, so your own birth chart says more here.",
              "कोई धीमा ग्रह आपकी कुंडली के इस हिस्से में नहीं है और न इसे देखता है, इसलिए यहाँ आपकी अपनी जन्म कुंडली ज़्यादा बताती है।"),
    "starts": ("The {noun} opens with Jupiter {in_house}.", "{noun} की शुरुआत में गुरु {in_house} है।"),
    "moves": ("{planet} turns to {matters}.", "{planet} {in_house} आता है।"),
    "returns": ("{planet} turns back to {matters}.", "{planet} {in_house} लौटता है।"),
    "onto_moon": ("Saturn moves onto your Moon sign.", "शनि आपकी चंद्र राशि में आता है।"),
    "off_moon": ("Saturn leaves your Moon sign.", "शनि आपकी चंद्र राशि से निकलता है।"),
    "best": ("Taken together, this is the most open stretch of your {name}.", "कुल मिलाकर यह आपके {name} का सबसे खुला समय है।"),
    "hard": ("Taken together, this is the most demanding stretch of your {name}, so keep plans light.",
             "कुल मिलाकर यह आपके {name} का सबसे मुश्किल समय है, इसलिए योजनाएँ हल्की रखें।"),
    "wait": ("If something new can wait, keep it for {span}.", "कोई नया काम रुक सकता है, तो उसे {span} के लिए रखें।"),
    "ours": ("This is our reading, joined from the planet positions listed below. It shows tendencies, not certainties, and "
             "your birth chart and dasha come first.",
             "यह हमारी अपनी व्याख्या है, जो नीचे दी गई ग्रह स्थितियों को जोड़कर बनी है। यह रुझान बताता है, पक्की बात नहीं, और आपकी जन्म "
             "कुंडली और दशा पहले आती हैं।"),
    "basis": ("What this is based on", "यह किस पर आधारित है"),
    "fact": ("{planet} is in the {nth} house from your Moon sign {when}. The classical table counts it as {verdict}, with the "
             "result \"{result}\".",
             "{when} {planet} आपकी चंद्र राशि से भाव {nth} में है। शास्त्रीय तालिका इसे {verdict} गिनती है, और इसका फल \"{result}\" बताती है।"),
    "fact_soft": ("{planet} is in the {nth} house from your Moon sign {when}. The classical table counts it as {verdict}; its "
                  "result is worded harshly, and we read it only as a reason for care.",
                  "{when} {planet} आपकी चंद्र राशि से भाव {nth} में है। शास्त्रीय तालिका इसे {verdict} गिनती है; इसका फल कठोर शब्दों में है, और "
                  "हम इसे केवल सावधानी की वजह मानते हैं।"),
    "good": ("favourable", "अनुकूल"),
    "not_good": ("unfavourable", "अनुकूल नहीं"),
    "looks_note": ("Support or delay on a house also comes from where Jupiter and Saturn look: Jupiter at the 5th, 7th and 9th "
                   "houses from itself, Saturn at the 3rd, 7th and 10th.",
                   "किसी भाव को सहारा या देरी गुरु और शनि की दृष्टि से भी मिलती है: गुरु अपने से पाँचवें, सातवें और नौवें भाव को देखता है, "
                   "और शनि तीसरे, सातवें और दसवें को।"),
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
