def L(en, ar):
    return {"en": en, "ar": ar}

BRAND = L("Madinah Relocation", "Madinah Relocation")
PROMISE = L("A Personal Welcome. A Professional Commitment.", "ترحيبٌ شخصي. والتزامٌ مهني.")

CTA_START = L("Start my relocation", "ابدأ رحلة انتقالي")
CTA_ADVISER = L("Speak to an adviser", "تحدّث إلى مستشار")
CTA_BOOK = L("Book a consultation", "احجز استشارة")
CTA_PLAN = L("Plan my move", "خطّط لانتقالي")

UI = {
    "skip": L("Skip to content", "انتقل إلى المحتوى"),
    "menu": L("Menu", "القائمة"),
    "close": L("Close menu", "إغلاق القائمة"),
    "home": L("Home", "الرئيسية"),
    "lang_label": L("العربية", "English"),
    "lang_name": L("Read this page in Arabic", "Read this page in English"),
    "photo_to_come": L("Photo to come", "صورة قادمة"),
    "video_to_come": L("Video to come", "فيديو قادم"),
    "listings_soon": L("Verified listings are being added", "تتم إضافة القوائم الموثّقة"),
    "tbc": L("To be confirmed", "قيد التأكيد"),
    "related": L("Related services", "خدمات ذات صلة"),
    "request": L("Request this service", "اطلب هذه الخدمة"),
    "back": L("Back", "رجوع"),
    "next": L("Continue", "متابعة"),
    "submit": L("Send my plan", "أرسل خطتي"),
    "search": L("Search", "بحث"),
    "updated": L("Last reviewed", "آخر مراجعة"),
    "awaiting": L("Awaiting verification", "بانتظار التحقق"),
    "newsletter": L("Monthly letter from Madinah", "رسالة شهرية من المدينة"),
    "email": L("Email address", "البريد الإلكتروني"),
    "subscribe": L("Subscribe", "اشترك"),
    "rights": L("All rights reserved.", "جميع الحقوق محفوظة."),
    "no_gov": L("Not affiliated with any government authority.", "لا ترتبط بأي جهة حكومية."),
}

# Navigation: 13 handover items grouped into 3 menus + 3 links.
NAV = [
    {"id": "why", "label": L("Why Madinah", "لماذا المدينة"),
     "intro": L("Get to know the city", "تعرّف على المدينة"),
     "text": L("The Madinah beyond the postcards, and the reasons people choose to live here.", "المدينة كما يعيشها أهلها، والأسباب التي تجعل الناس يختارون العيش فيها."),
     "cta": ("discover-madinah", L("See the city guide", "اطّلع على دليل المدينة")),
     "links": [
        ("discover-madinah", L("Discover Madinah", "اكتشف المدينة"), L("Neighbourhoods, seasons, costs, culture", "الأحياء والمواسم والتكاليف والثقافة")),
        ("why-madinah", L("Why move", "لماذا تنتقل"), L("Seven reasons, one city", "سبعة أسباب، ومدينة واحدة")),
        ("move-for-faith", L("Faith & spiritual connection", "الإيمان والقرب الروحي"), L("Live closer to what matters", "عِش قريبًا مما يهمّك")),
        ("move-for-study", L("Study & Arabic", "الدراسة والعربية"), L("Universities and language", "الجامعات وتعلّم اللغة")),
        ("move-with-family", L("Families & children", "العائلات والأطفال"), L("Schools, homes, daily life", "المدارس والمنازل والحياة اليومية")),
        ("move-for-career", L("Work & careers", "العمل والمسيرة المهنية"), L("Sectors, employers, permits", "القطاعات وأصحاب العمل والتصاريح")),
        ("move-for-business", L("Business & investment", "الأعمال والاستثمار"), L("Setup referrals and networks", "إحالات التأسيس وشبكات العلاقات")),
        ("move-for-lifestyle", L("Culture & lifestyle", "الثقافة وأسلوب الحياة"), L("Language, food, clubs, routine", "اللغة والطعام والأندية والروتين")),
        ("move-for-a-season", L("A season in Madinah", "موسم في المدينة"), L("Temporary, lawful plans", "خطط مؤقتة ونظامية")),
     ]},
    {"id": "services", "label": L("Services", "الخدمات"),
     "intro": L("Everything from A to Z", "كل شيء من الألف إلى الياء"),
     "text": L("Choose one service or let one case manager coordinate the whole move.", "اختر خدمة واحدة، أو دع مدير حالة واحدًا ينسّق انتقالك بالكامل."),
     "cta": ("services", L("See all 20 services", "اطّلع على الخدمات العشرين")),
     "links": [
        ("services/relocation-planning", L("Relocation planning", "تخطيط الانتقال"), L("Your plan and case manager", "خطتك ومدير حالتك")),
        ("services/immigration-residency", L("Residency coordination", "تنسيق الإقامة"), L("With authorised providers", "مع جهات مرخّصة")),
        ("services/international-shipping", L("International shipping", "الشحن الدولي"), L("Survey, pack, freight", "المعاينة والتغليف والشحن")),
        ("services/home-finding", L("Home finding", "البحث عن منزل"), L("Shortlists and viewings", "قوائم مختصرة ومعاينات")),
        ("services/schools-and-universities", L("Schools & universities", "المدارس والجامعات"), L("Shortlists and admissions", "القوائم والقبول")),
        ("services/madinah-buddy", L("Madinah Buddy", "رفيق المدينة"), L("A vetted local resident", "مقيم محلي موثوق")),
        ("plan-your-move", L("Plan your move", "خطّط لانتقالك"), L("Six steps, about 8 minutes", "ست خطوات، نحو ٨ دقائق")),
        ("moving-checklist", L("Moving checklist", "قائمة الانتقال"), L("Every step, in order", "كل الخطوات بالترتيب")),
        ("pricing", L("Pricing & quotes", "الأسعار وعروض الأسعار"), L("How fees work", "كيف تُحتسب الرسوم")),
        ("faq", L("Questions", "الأسئلة الشائعة"), L("18 honest answers", "١٨ إجابة واضحة")),
     ]},
    {"id": "living", "label": L("Living here", "الحياة هنا"),
     "intro": L("Your life in the city", "حياتك في المدينة"),
     "text": L("Homes, schools, work and community: the everyday side of Madinah.", "المنازل والمدارس والعمل والمجتمع: الجانب اليومي من المدينة."),
     "cta": ("living-in-madinah", L("See the city directory", "اطّلع على دليل المدينة")),
     "links": [
        ("homes", L("Homes & properties", "المنازل والعقارات"), L("Rent, stay, furnish", "الإيجار والإقامة والتأثيث")),
        ("education", L("Education", "التعليم"), L("Schools to universities", "من المدارس إلى الجامعات")),
        ("opportunities", L("Careers & business", "الوظائف والأعمال"), L("Jobs, setup, investment", "الوظائف والتأسيس والاستثمار")),
        ("living-in-madinah", L("Living in Madinah", "العيش في المدينة"), L("Food, shops, health, how-tos", "الطعام والتسوّق والصحة والإرشادات")),
        ("community", L("Community & events", "المجتمع والفعاليات"), L("Buddy, clubs, calendar", "الرفيق والأندية والتقويم")),
        ("partners", L("Partners", "الشركاء"), L("Trusted professional connections", "علاقات مهنية موثوقة")),
     ]},
]
NAV_LINKS = [
    ("our-story", L("Our story", "قصتنا")),
    ("stories", L("Stories & guides", "قصص وأدلة")),
    ("contact", L("Contact", "تواصل معنا")),
]

FOOTER = [
    (L("About", "عن الشركة"), [
        ("our-story", L("Our story", "قصتنا")),
        ("stories", L("Stories & guides", "قصص وأدلة")),
        ("partners", L("Partners", "الشركاء")),
        ("partners#become", L("Partner with us", "كن شريكًا")),
    ]),
    (L("Services", "الخدمات"), [
        ("services", L("All services", "جميع الخدمات")),
        ("plan-your-move", L("Plan your move", "خطّط لانتقالك")),
        ("moving-checklist", L("Moving checklist", "قائمة الانتقال")),
        ("pricing", L("Pricing", "الأسعار")),
        ("services/corporate-relocation", L("Corporate relocation", "نقل الموظفين للشركات")),
    ]),
    (L("Customer support", "دعم العملاء"), [
        ("contact", L("Contact & live support", "التواصل والدعم المباشر")),
        ("my-relocation", L("My relocation", "رحلة انتقالي")),
        ("faq", L("Questions", "الأسئلة الشائعة")),
        ("legal#complaints", L("Complaints", "الشكاوى")),
    ]),
    (L("Legal", "قانوني"), [
        ("legal#privacy", L("Privacy", "الخصوصية")),
        ("legal#cookies", L("Cookies", "ملفات تعريف الارتباط")),
        ("legal#terms", L("Terms", "الشروط")),
        ("legal#accessibility", L("Accessibility", "إمكانية الوصول")),
    ]),
]
