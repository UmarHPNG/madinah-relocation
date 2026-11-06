"""Interactive moving checklist. General, stable steps only: no fees, no deadlines that vary by case."""
from content.common import L

def I(id, en, ar, link=None, tag=None): return dict(id=id, text=L(en, ar), link=link, tag=tag)

FAM = L("Families", "للعائلات")
STAGES = [
 dict(id="explore", icon="compass", name=L("3+ months before", "قبل ٣ أشهر أو أكثر"), sub=L("Decide and prepare the slow things", "قرّر وجهّز الأمور البطيئة"), items=[
   I("e1", "Confirm your residency route (work, study, family, investment or premium residency)", "حدّد مسار إقامتك (عمل، دراسة، عائلة، استثمار أو إقامة مميزة)", "services/immigration-residency"),
   I("e2", "Check every passport has plenty of validity left", "تأكّد أن صلاحية كل جواز سفر كافية", None),
   I("e3", "Start attesting degrees, marriage and birth certificates", "ابدأ تصديق الشهادات وعقد الزواج وشهادات الميلاد", "stories/moving-a-family-internationally"),
   I("e4", "Shortlist schools and ask about admission and Arabic support", "اختر مدارس مبدئيًا واسأل عن القبول ودعم العربية", "discover-madinah/family-life", FAM),
   I("e5", "Read the neighbourhood guide and list your three most frequent journeys", "اقرأ دليل الأحياء واكتب أكثر ثلاث رحلات تقوم بها", "discover-madinah/neighbourhoods"),
   I("e6", "Build a first budget, keeping the first three months separate", "ضع ميزانية أولى، مع فصل الأشهر الثلاثة الأولى", "discover-madinah/cost-of-living"),
   I("e7", "Book a discovery consultation", "احجز استشارة تعريفية", "contact#book"),
 ]),
 dict(id="prepare", icon="file", name=L("1 to 3 months before", "قبل شهر إلى ٣ أشهر"), sub=L("Paperwork, shipping, a place to land", "الأوراق والشحن ومكان للوصول"), items=[
   I("p1", "Book a shipping survey and decide what to sell, store or ship", "احجز معاينة شحن وقرّر ما تبيعه أو تخزّنه أو تشحنه", "services/international-shipping"),
   I("p2", "Check import rules for medicines, and carry prescriptions", "تحقّق من قواعد استيراد الأدوية، واحمل الوصفات", "discover-madinah/healthcare"),
   I("p3", "Collect school records and vaccination cards for each child", "اجمع السجلات المدرسية وبطاقات التطعيم لكل طفل", None, FAM),
   I("p4", "Check how your driving licence converts in Saudi Arabia", "تحقّق من طريقة تحويل رخصة قيادتك في السعودية", "discover-madinah/transport"),
   I("p5", "Arrange health insurance if your employer doesn't provide it", "رتّب التأمين الصحي إن لم توفّره جهة العمل", "services/healthcare-and-wellbeing"),
   I("p6", "Book a temporary stay near the areas you are considering", "احجز سكنًا مؤقتًا قرب الأحياء التي تفكّر فيها", "services/temporary-accommodation"),
   I("p7", "Tell your bank, and keep one home account open", "أبلغ بنكك، وأبقِ حسابًا واحدًا مفتوحًا في بلدك", None),
   I("p8", "If you have a pet, start its import requirements early", "إن كان لديك حيوان أليف، فابدأ متطلبات استيراده مبكرًا", "services/pet-relocation"),
 ]),
 dict(id="arrive", icon="plane", name=L("Arrival week", "أسبوع الوصول"), sub=L("Land, orient, get connected", "الوصول والتعرّف والاتصال"), items=[
   I("a1", "Keep passports and original documents together in your hand luggage", "احفظ الجوازات والمستندات الأصلية معًا في حقيبة اليد", None),
   I("a2", "Get a working phone connection", "احصل على اتصال هاتفي فعّال", "services/digital-onboarding"),
   I("a3", "Complete any residency medical check or fingerprinting", "أكمل أي فحص طبي أو بصمة مطلوبة للإقامة", "services/immigration-residency"),
   I("a4", "Learn your routes to the Prophet's Mosque and your shortlisted areas", "تعلّم طرقك إلى المسجد النبوي والأحياء في قائمتك", "services/city-orientation"),
   I("a5", "Rent a car or set up ride-hailing apps", "استأجر سيارة أو جهّز تطبيقات النقل", "services/transport-and-cars"),
 ]),
 dict(id="settle", icon="key", name=L("First month", "الشهر الأول"), sub=L("Residency, home, school", "الإقامة والمنزل والمدرسة"), items=[
   I("s1", "Once residency is issued: activate Absher and register your national address", "بعد صدور الإقامة: فعّل أبشر وسجّل عنوانك الوطني", "services/digital-onboarding"),
   I("s2", "Open a local bank account and set up a payment wallet", "افتح حسابًا بنكيًا محليًا وجهّز محفظة دفع", "services/banking-and-utilities"),
   I("s3", "Choose the school, then view homes on that route", "اختر المدرسة، ثم عاين المنازل على طريقها", "services/schools-and-universities", FAM),
   I("s4", "Read the lease: payment schedule, maintenance, what's included", "اقرأ العقد: جدول الدفعات والصيانة وما هو مشمول", "stories/the-real-cost-of-setting-up-a-home"),
   I("s5", "Inspect the home on move-in and photograph its condition", "افحص المنزل عند الاستلام وصوّر حالته", "services/home-finding"),
   I("s6", "Connect electricity, water and internet", "اربط الكهرباء والمياه والإنترنت", "services/banking-and-utilities"),
   I("s7", "Register with a clinic in your insurer's network", "سجّل في عيادة ضمن شبكة التأمين", "discover-madinah/healthcare"),
 ]),
 dict(id="belong", icon="users", name=L("First three months", "الأشهر الثلاثة الأولى"), sub=L("From living here to belonging here", "من العيش هنا إلى الانتماء"), items=[
   I("b1", "Meet your Madinah Buddy, or a neighbour, in your first weeks", "تعرّف على رفيقك في المدينة، أو على جار، في أسابيعك الأولى", "services/madinah-buddy"),
   I("b2", "Start Arabic lessons, even a little each week", "ابدأ دروس العربية، ولو قليلًا كل أسبوع", "education"),
   I("b3", "Join one regular activity: a study circle, club or sport", "انضمّ إلى نشاط منتظم: حلقة علم أو نادٍ أو رياضة", "community"),
   I("b4", "Convert or obtain your Saudi driving licence", "حوّل رخصة قيادتك أو احصل على رخصة سعودية", "discover-madinah/transport"),
   I("b5", "Review your budget against the first three months", "راجع ميزانيتك مقارنة بالأشهر الثلاثة الأولى", "discover-madinah/cost-of-living"),
   I("b6", "Visit Quba, Uhud and al-Qiblatayn as a family", "زوروا قباء وأُحد والقبلتين كعائلة", "discover-madinah/history-and-heritage"),
 ]),
]
