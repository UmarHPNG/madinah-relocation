"""Photo library. All photos are from Pexels (free Pexels licence: commercial use allowed, no attribution required).
Local files (assets/img/*.webp) were licensed for the Saudi Viza site; remote ones are served from the Pexels CDN.
Founders' photos are NOT here: they must be genuine and supplied by the founders."""
from .common import L

def px(pid, en, ar, pos="50% 50%"):
    return dict(kind="px", id=pid, alt=L(en, ar), pos=pos)

def wm(file, en, ar, author, lic, pos="50% 50%"):
    return dict(kind="wm", file=file, alt=L(en, ar), pos=pos, author=author, lic=lic)

def hx(url_tpl, en, ar, credit, pos="50% 50%"):
    return dict(kind="hx", tpl=url_tpl, alt=L(en, ar), pos=pos, author=credit, lic="Hotel's own photo")

def lo(name, en, ar, pos="50% 50%"):
    return dict(kind="local", name=name, alt=L(en, ar), pos=pos)

PHOTOS = {
    # Verified Madinah places (Wikimedia Commons, free licences, credited on the policies page)
    "wm-mosque-umbrellas": wm("Mezquita del Profeta, Medina, Arabia Saudita, 2025-05-22, DD 02.jpg", "The Prophet's Mosque courtyard with its shade umbrellas, Madinah", "ساحة المسجد النبوي بمظلاتها، المدينة المنورة", "Diego Delso", "CC BY-SA 4.0"),
    "wm-quba-night": wm("Mezquita de Quba, Medina, Arabia Saudita, 2025-05-22, DD 13-15 HDR.jpg", "Quba Mosque at night, Madinah", "مسجد قباء ليلًا، المدينة المنورة", "Diego Delso", "CC BY-SA 4.0"),
    "wm-uhud": wm("Monte Uhud, Medina, Arabia Saudita, 2025-05-22, DD 06.jpg", "Mount Uhud, Madinah", "جبل أُحد، المدينة المنورة", "Diego Delso", "CC BY-SA 4.0", "50% 40%"),
    "wm-ghamama": wm("Mezquita de Al-Ghamama, Medina, Arabia Saudita, 2025-05-22, DD 03.jpg", "Al-Ghamama Mosque in central Madinah", "مسجد الغمامة في وسط المدينة المنورة", "Diego Delso", "CC BY-SA 4.0"),
    "wm-iu-gate": wm("Islamic University of Medina Main Gate.jpg", "Main gate of the Islamic University of Madinah", "البوابة الرئيسية للجامعة الإسلامية بالمدينة المنورة", "AhmedA1995", "CC BY-SA 4.0"),
    "wm-iu-arabic": wm("Faculty of Arabic Language, Islamic University of Madinah.jpg", "Faculty of Arabic Language, Islamic University of Madinah", "كلية اللغة العربية، الجامعة الإسلامية بالمدينة المنورة", "Imam Khairul Annas", "CC BY-SA 3.0"),
    "wm-station-inside": wm("Haramain High Speed Railway Station Interior 2022.jpg", "Inside the Haramain high-speed railway station", "داخل محطة قطار الحرمين السريع", "Wikimedia Commons contributor", "CC BY 2.0"),
    "wm-station": wm("メディナ駅の駅舎.jpg", "Madinah station of the Haramain high-speed railway", "محطة المدينة المنورة لقطار الحرمين السريع", "Wikimedia Commons contributor", "CC BY 4.0"),
    "wm-airport": wm("Pengambilan Bagasi Terminal Baru (Kedatangan) Bandar Udara Internasional Pangeran Muhammad bin Abdul Aziz Madinah.jpg", "Arrivals baggage hall, Prince Mohammad bin Abdulaziz Airport, Madinah", "صالة استلام الأمتعة في مطار الأمير محمد بن عبدالعزيز بالمدينة المنورة", "Imam Khairul Annas", "CC BY-SA 3.0"),
    # Hotels (each hotel's own published photo)
    "hotel-dar-al-iman": hx("https://digital.ihg.com/is/image/ihg/intercontinental-madinah-9047763518-2x1?wid={w}", "The Prophet's Mosque seen from InterContinental Dar Al Iman Madinah", "المسجد النبوي من فندق إنتركونتيننتال دار الإيمان المدينة", "InterContinental Dar Al Iman Madinah / IHG"),
    "hotel-pullman": hx("https://m.ahstatic.com/is/image/accorhotels/aja_p_3895-48:16by9?wid={w}&hei={h}&fmt=jpg", "A Pullman Zamzam Madina room overlooking the Prophet's Mosque", "غرفة في فندق بولمان زمزم المدينة تطل على المسجد النبوي", "Pullman Zamzam Madina / Accor"),
    "hotel-anwar": hx("https://m.ahstatic.com/is/image/accorhotels/6242-33:16by9?wid={w}&hei={h}&fmt=jpg", "A guest room at Anwar Al Madinah Mövenpick", "غرفة في فندق أنوار المدينة موفنبيك", "Anwar Al Madinah Mövenpick / Accor"),
    # Madinah & places
    "city-night": px(21563667, "Madinah at night, minarets above city buildings", "المدينة ليلًا، المآذن فوق مباني المدينة"),
    "city-dusk": px(4321694, "Aerial view of the Prophet's Mosque and city at dusk", "منظر جوي للمسجد النبوي والمدينة عند الغروب"),
    "street-sunrise": px(32768904, "A city street with minarets at sunrise", "شارع مع المآذن عند الشروق"),
    "historic-facade": px(35241877, "People walking past an ornate historic facade", "مارّة أمام واجهة تاريخية مزخرفة"),
    "quba-palms": px(38931693, "Quba Mosque minaret among palm trees", "مئذنة مسجد قباء بين النخيل"),
    "uhud": px(35013263, "Mount Uhud, Madinah", "جبل أُحد في المدينة"),
    "dome": lo("madinah-dome", "The Prophet's Mosque on a sunny day", "المسجد النبوي في يوم مشمس"),
    "minarets": lo("madinah-minarets", "Green dome and minarets against a blue sky", "القبة الخضراء والمآذن تحت سماء زرقاء", "50% 30%"),
    "corniche": lo("jeddah-corniche", "A palm-lined Saudi waterfront promenade", "ممشى سعودي على الواجهة البحرية تحفّه النخيل"),
    # Moving & homes
    "arrivals": lo("airport-arrivals", "Airport arrivals sign", "لافتة صالة الوصول في المطار"),
    "plane": lo("airport-plane", "A plane at the airport gate", "طائرة عند بوابة المطار"),
    "passport": lo("passport-stamps", "Passport with travel stamps", "جواز سفر بأختام السفر"),
    "boxes-car": px(4246263, "A couple unloading boxes at their new home", "زوجان ينزلان الصناديق في منزلهما الجديد"),
    "boxes-stairs": px(4246086, "Carrying boxes into a new apartment", "حمل الصناديق إلى شقة جديدة"),
    "boxes-labelled": px(4554242, "Labelled moving boxes ready to go", "صناديق نقل مرقّمة وجاهزة"),
    "movers": px(7464232, "Two movers carrying boxes in a sunlit room", "عاملا نقل يحملان الصناديق في غرفة مشمسة"),
    "kids-boxes": px(7642209, "Two girls holding boxes in their new home", "فتاتان تحملان الصناديق في منزلهما الجديد"),
    "living-room": px(2030037, "A bright living room with city views", "غرفة معيشة مشرقة تطل على المدينة"),
    "living-warm": px(8089172, "A minimalist living room with an open kitchen", "غرفة معيشة بسيطة مع مطبخ مفتوح"),
    "studio-flat": px(7511695, "A modern apartment with kitchen and bedroom", "شقة حديثة بمطبخ وغرفة نوم"),
    "keys-apartment": px(31015267, "Holding house keys inside a new apartment", "مفاتيح المنزل داخل شقة جديدة"),
    "keys-handover": px(7642004, "Two adults exchanging house keys", "شخصان يتبادلان مفاتيح المنزل"),
    "agent-keys": px(7599735, "An agent holding keys to a new home", "وكيل يحمل مفاتيح منزل جديد"),
    # People, faith, study, work
    "prayer-father-son": px(9127664, "A father guiding his young son in prayer", "أب يعلّم ابنه الصغير الصلاة"),
    "father-son-reading": px(9127593, "Father and son reading together at home", "أب وابنه يقرآن معًا في المنزل"),
    "father-son-laptop": px(9127661, "Father and son using a laptop at home", "أب وابنه يستخدمان الحاسوب في المنزل"),
    "family-meal": px(9127754, "Father and son sharing a home-cooked meal", "أب وابنه يتشاركان وجبة منزلية"),
    "quran-study": px(9127606, "Two people studying the Quran on a carpet", "شخصان يدرسان القرآن على سجادة"),
    "classroom": px(17022446, "Students studying in a classroom", "طالبات يدرسن في فصل دراسي"),
    "lecture": px(32711384, "Students attending a lecture", "طالبات يحضرن محاضرة"),
    "library": px(18795395, "A student studying at a library desk", "طالبة تدرس على مكتب في المكتبة"),
    "meeting": lo("business-meeting", "A business meeting around a conference table", "اجتماع عمل حول طاولة اجتماعات"),
    "handshake-key": px(8293654, "A handshake over a house key", "مصافحة مع مفتاح منزل"),
    # Hospitality & everyday life
    "coffee-setup": px(32148345, "Arabic coffee pot and cup on a woven mat", "دلة قهوة عربية وفنجان على حصير منسوج"),
    "coffee-cups": px(11695871, "Saudi coffee cups and dates on a decorated table", "فناجين قهوة سعودية وتمر على طاولة مزيّنة"),
    "coffee-pour": px(37118290, "Arabic coffee poured from a golden pot", "صبّ القهوة العربية من دلة ذهبية"),
    "coffee-offer": px(21553419, "A host offering a cup of coffee", "مضيف يقدّم فنجان قهوة"),
    "tea-friends": px(8100592, "Two friends sharing tea indoors", "صديقان يتشاركان الشاي"),
}

def url(p, w):
    if p["kind"] == "wm":
        from urllib.parse import quote
        return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(p['file'])}?width={w}"
    if p["kind"] == "hx":
        return p["tpl"].format(w=w, h=round(w * 9 / 16))
    if p["kind"] == "px":
        return f"https://images.pexels.com/photos/{p['id']}/pexels-photo-{p['id']}.jpeg?auto=compress&cs=tinysrgb&w={w}"
    return None

def img_tag(key, lang, rel_assets, sizes="(max-width: 720px) 100vw, 50vw", eager=False, cls=""):
    p = PHOTOS[key]
    alt = p["alt"][lang]
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy" decoding="async"'
    style = f'style="object-position:{p["pos"]}"'
    c = f' class="{cls}"' if cls else ""
    if p["kind"] in ("px", "wm", "hx"):
        widths = (640, 1024, 1600) if p["kind"] != "px" else (640, 1024, 1600, 2200)
        srcset = ", ".join(f"{url(p, w)} {w}w" for w in widths)
        return f'<img{c} src="{url(p, 1600)}" referrerpolicy="no-referrer" srcset="{srcset}" sizes="{sizes}" alt="{alt}" {load} {style}>'
    base = f"{rel_assets}img/{p['name']}"
    srcset = ", ".join(f"{base}-{w}.webp {w}w" for w in (480, 960, 1600))
    return f'<img{c} src="{base}-1600.webp" srcset="{srcset}" sizes="{sizes}" alt="{alt}" {load} {style}>'
