#!/usr/bin/env python3
"""Static site generator for Madinah Relocation.
Renders every page twice: English at the root, Arabic (RTL) under /ar/.
Usage: python3 src/build.py  -> writes dist/
"""
import os, re, shutil, random, posixpath, datetime, json
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(os.path.dirname(ROOT), "dist")
SITE = "https://madinah-relocation.vercel.app"

import sys; sys.path.insert(0, ROOT)
from icons import icon as _icon, logo_mark as _logo, PATH_ART, FRAME_ART
from content.common import *  # noqa
from content.services import SERVICES, SERVICE_BY_SLUG, CATS, PACKAGES
from content.journeys import JOURNEYS, JOURNEY_BY_SLUG, REASONS
from content.photos import PHOTOS, img_tag
from content.articles import ARTICLES, ARTICLE_BY_SLUG, CARD_ARTICLE
from content.checklist import STAGES
from content.guides import GUIDES, GUIDE_BY_SLUG, REVIEWED

# ---------- shared data ----------
STEPS = [
    dict(name=L("Explore", "استكشف"), text=L("Read the city guides, compare journeys and decide what matters most to your household.", "اقرأ أدلة المدينة، وقارن بين الرحلات، وحدّد ما يهم أسرتك أكثر."),
         items=[L("City and neighbourhood guides", "أدلة المدينة والأحياء"), L("Journey pages for your reason", "صفحات الرحلة الخاصة بسببك")]),
    dict(name=L("Consult", "استشر"), text=L("A discovery consultation with an adviser: your story, your questions, an honest first view of eligibility.", "استشارة تعريفية مع مستشار: قصتك وأسئلتك ورأي أولي صريح حول الأهلية."),
         items=[L("Video, phone or in person", "فيديو أو هاتف أو حضوريًا"), L("Eligibility caveats explained", "شرح تنبيهات الأهلية")]),
    dict(name=L("Plan", "خطّط"), text=L("Your written plan with milestones, a scoped quote that separates our fees from third-party charges, and a named case manager.", "خطتك المكتوبة بمراحلها، وعرض سعر يفصل رسومنا عن رسوم الأطراف الأخرى، ومدير حالة معروف بالاسم."),
         items=[L("Milestones and dependencies", "المراحل والاعتماديات"), L("Quote you approve", "عرض سعر توافق عليه")]),
    dict(name=L("Prepare", "استعد"), text=L("Documents, residency coordination with authorised providers, shipping survey, school applications and home search begin.", "تبدأ المستندات وتنسيق الإقامة مع الجهات المرخّصة ومعاينة الشحن والتقديم على المدارس والبحث عن منزل."),
         items=[L("Secure document vault", "خزنة مستندات آمنة"), L("Supplier updates in one place", "تحديثات الموردين في مكان واحد")]),
    dict(name=L("Arrive", "صل"), text=L("Airport welcome where included, your first-night stay, and a clear plan for week one.", "استقبال في المطار عند تضمينه، وإقامة الليلة الأولى، وخطة واضحة للأسبوع الأول."),
         items=[L("Arrival checklist", "قائمة الوصول"), L("Temporary stay ready", "سكن مؤقت جاهز")]),
    dict(name=L("Settle", "استقر"), text=L("Keys, furniture, phone, bank, utilities and the digital set-up, done in the right order.", "المفاتيح والأثاث والهاتف والبنك والخدمات والتهيئة الرقمية، بالترتيب الصحيح."),
         items=[L("Move-in inspection", "فحص الاستلام"), L("Digital onboarding sessions", "جلسات التهيئة الرقمية")]),
    dict(name=L("Connect", "تواصل"), text=L("Your Madinah Buddy, community events, language exchanges and the first friendships.", "رفيقك في المدينة، والفعاليات المجتمعية، والتبادل اللغوي، والصداقات الأولى."),
         items=[L("Buddy introduction", "التعريف بالرفيق"), L("Events calendar", "تقويم الفعاليات")]),
    dict(name=L("Thrive", "ازدهر"), text=L("Ongoing concierge and aftercare check-ins, for as long as you want them.", "خدمة كونسيرج مستمرة ومتابعة ما بعد الانتقال، طالما رغبت."),
         items=[L("Aftercare survey", "استبيان ما بعد الانتقال"), L("Optional concierge", "كونسيرج اختياري")]),
]

HOME_SERVICES = [
    ("immigration-residency", "passport", L("Residency", "الإقامة")),
    ("international-shipping", "ship", L("Shipping", "الشحن")),
    ("home-finding", "key", L("Homes", "المنازل")),
    ("home-furnishing", "sofa", L("Furnishing", "التأثيث")),
    ("digital-onboarding", "phone", L("Digital setup", "التهيئة الرقمية")),
    ("schools-and-universities", "school", L("Schools", "المدارس")),
    ("jobs-and-careers", "work", L("Jobs", "الوظائف")),
    ("transport-and-cars", "car", L("Cars", "السيارات")),
    ("healthcare-and-wellbeing", "health", L("Healthcare", "الرعاية الصحية")),
    ("madinah-buddy", "users", L("Community", "المجتمع")),
    ("business-and-investment", "trend", L("Business", "الأعمال")),
    ("concierge", "bell", L("Ongoing support", "الدعم المستمر")),
]

RESOURCES = [
    ("homes", "home", L("Homes", "المنازل")), ("education", "school", L("Schools", "المدارس")),
    ("education", "uni", L("Universities", "الجامعات")), ("opportunities", "work", L("Job listings", "الوظائف")),
    ("community", "calendar", L("Events", "الفعاليات")), ("discover-madinah", "map", L("Neighbourhood guides", "أدلة الأحياء")),
    ("living-in-madinah", "compass", L("City essentials", "أساسيات المدينة")), ("partners", "handshake", L("Partners", "الشركاء")),
]

def _map():
    rnd = random.Random(7)
    blocks = []
    for _ in range(170):
        x, y = rnd.uniform(70, 530), rnd.uniform(90, 460)
        # keep within outer ring ellipse, out of Haram core
        if ((x - 300) / 230) ** 2 + ((y - 268) / 190) ** 2 > 1: continue
        if ((x - 300) / 40) ** 2 + ((y - 268) / 34) ** 2 < 1: continue
        blocks.append((round(x), round(y), round(rnd.uniform(8, 20)), round(rnd.uniform(6, 14))))
    greens = ["M392 176c14-8 34-4 38 8s-8 22-24 22-30-20-14-30z", "M176 316c12-10 32-8 36 4s-10 20-24 18-22-14-12-22z", "M420 360c10-6 26-2 28 8s-8 16-20 14-16-16-8-22z"]
    P = lambda id, cat, x, y, en, ar, show=False, side="r": dict(id=id, cat=cat, x=x, y=y, label=L(en, ar), show=show, side=side)
    pins = [
        P("quba", "mosque", 262, 392, "Quba Mosque", "مسجد قباء", True),
        P("uhud", "heritage", 318, 96, "Mount Uhud", "جبل أُحد", True),
        P("airport", "airport", 528, 112, "Airport", "المطار", True, "l"),
        P("iu", "uni", 190, 186, "Islamic University", "الجامعة الإسلامية", True, "l"),
        P("h1", "home", 340, 312, "Family homes", "منازل عائلية"), P("h2", "home", 226, 318, "Family homes", "منازل عائلية"),
        P("h3", "home", 214, 224, "Apartments", "شقق"), P("h4", "home", 410, 228, "Apartments", "شقق"), P("h5", "home", 300, 186, "Homes near the centre", "منازل قرب المركز"),
        P("s1", "school", 250, 350, "School", "مدرسة"), P("s2", "school", 372, 340, "School", "مدرسة"), P("s3", "school", 392, 196, "School", "مدرسة"),
        P("a1", "study", 244, 240, "Arabic centre", "مركز للعربية"), P("a2", "study", 330, 226, "Study circles", "حلقات علم"),
        P("p1", "park", 408, 188, "Park", "حديقة"), P("p2", "park", 192, 324, "Park", "حديقة"), P("p3", "park", 436, 368, "Park", "حديقة"),
        P("m1", "health", 356, 270, "Hospital", "مستشفى"), P("m2", "health", 236, 284, "Clinic", "عيادة"),
        P("w1", "work", 452, 256, "Business district", "منطقة أعمال"), P("w2", "work", 160, 262, "Offices", "مكاتب"),
        P("c1", "cafe", 282, 334, "Cafes", "مقاهٍ"), P("c2", "cafe", 430, 300, "Cafes", "مقاهٍ"), P("c3", "cafe", 372, 152, "Cafes", "مقاهٍ"),
    ]
    return dict(blocks=blocks, greens=greens, pins=pins)
MAP = _map()

# ---------- page registry ----------
PAGES = []
def page(pid, tpl, title, desc, group=None, **ctx):
    PAGES.append(dict(id=pid, tpl=tpl, title=title, desc=desc, group=group, ctx=ctx))

page("index", "index.html", L("Madinah Relocation — Your New Life in Madinah Starts Here", "Madinah Relocation — حياتك الجديدة في المدينة تبدأ من هنا"),
     L("Personal, professionally managed relocation and integration support for people making Madinah their home.", "دعم شخصي ومُدار باحترافية للانتقال والاندماج لمن يريد أن يجعل المدينة بيته."))
page("our-story", "our-story.html", L("Our story", "قصتنا"), L("Two friends, two journeys, one city: how Madinah Relocation began.", "صديقان ورحلتان ومدينة واحدة: كيف بدأت Madinah Relocation."))
page("discover-madinah", "discover.html", L("Discover Madinah", "اكتشف المدينة"), L("Madinah beyond the postcards: neighbourhoods, seasons, costs, culture and family life.", "المدينة بعيدًا عن الصور التقليدية: الأحياء والمواسم والتكاليف والثقافة وحياة العائلة."), "why")
for g in GUIDES:
    page("discover-madinah/" + g["slug"], "guide.html", g["name"], g["card"], "why", g=g)
page("why-madinah", "why.html", L("Why move to Madinah", "لماذا تنتقل إلى المدينة"), L("Seven reasons people move to Madinah, with honest eligibility caveats.", "سبعة أسباب لانتقال الناس إلى المدينة، مع تنبيهات صريحة حول الأهلية."), "why")
for j in JOURNEYS:
    page(j["slug"], "journey.html", j["name"], j["opener"], "why", j=j)
page("services", "services.html", L("Services", "الخدمات"), L("Twenty relocation services, from residency coordination to your Madinah Buddy.", "عشرون خدمة انتقال، من تنسيق الإقامة إلى رفيقك في المدينة."), "services")
for s in SERVICES:
    page("services/" + s["slug"], "service.html", s["name"], s["short"], "services", s=s)
page("homes", "homes.html", L("Homes & properties", "المنازل والعقارات"), L("From first-night stays to your long-term family home in Madinah.", "من إقامة الليلة الأولى إلى منزل عائلتك الدائم في المدينة."), "living")
page("education", "education.html", L("Education", "التعليم"), L("Schools, nurseries, universities and Arabic learning in Madinah.", "المدارس ورياض الأطفال والجامعات وتعلّم العربية في المدينة."), "living")
page("opportunities", "opportunities.html", L("Jobs, business & investment", "الوظائف والأعمال والاستثمار"), L("Verified jobs, business setup referrals and investment introductions.", "وظائف موثّقة، وإحالات لتأسيس الأعمال، وتعريف بفرص الاستثمار."), "living")
page("living-in-madinah", "living.html", L("Living in Madinah", "العيش في المدينة"), L("Food, shopping, health, transport and practical how-to guides for daily life.", "الطعام والتسوّق والصحة والتنقّل وأدلة عملية للحياة اليومية."), "living")
page("community", "community.html", L("Community & events", "المجتمع والفعاليات"), L("The Madinah Buddy programme, clubs, language exchanges and events.", "برنامج رفيق المدينة والأندية والتبادل اللغوي والفعاليات."), "living")
page("partners", "partners.html", L("Partners", "الشركاء"), L("Verified professional partners and how to become one.", "شركاء مهنيون موثّقون، وكيف تصبح شريكًا."), "living")
page("stories", "stories.html", L("Stories & guides", "قصص وأدلة"), L("Every journey to Madinah has a story: founders' adventures, family moves and practical guides.", "لكل رحلة إلى المدينة قصة: مغامرات المؤسسين وانتقال العائلات وأدلة عملية."))
for a in ARTICLES:
    page("stories/" + a["slug"], "article.html", a["title"], a["stand"], None, a=a)
page("plan-your-move", "plan.html", L("Plan your move", "خطّط لانتقالك"), L("Tell us your story in six steps and receive a relocation assessment and quote request.", "أخبرنا قصتك في ست خطوات لتحصل على تقييم للانتقال وطلب عرض سعر."), "services")
page("moving-checklist", "checklist.html", L("Moving checklist", "قائمة الانتقال"), L("Every step of a move to Madinah, in order. Tick them off, save your progress and print it.", "كل خطوات الانتقال إلى المدينة بالترتيب. ضع علامة عليها واحفظ تقدّمك واطبعها."), "services")
page("my-relocation", "portal.html", L("My relocation", "رحلة انتقالي"), L("Your secure customer portal: timeline, tasks, documents, quotes and messages.", "بوابتك الآمنة: الجدول الزمني والمهام والمستندات وعروض الأسعار والرسائل."))
page("contact", "contact.html", L("Contact & live support", "التواصل والدعم المباشر"), L("Book a consultation or send us a message.", "احجز استشارة أو أرسل لنا رسالة."))
page("pricing", "pricing.html", L("Pricing & quotes", "الأسعار وعروض الأسعار"), L("How our fees work, packages, and a tailored quote request.", "كيف تعمل رسومنا، والباقات، وطلب عرض سعر مخصّص."), "services")
page("faq", "faq.html", L("Questions", "الأسئلة الشائعة"), L("Honest answers about moving to Madinah.", "إجابات صريحة عن الانتقال إلى المدينة."), "services")
page("legal", "legal.html", L("Privacy, terms & policies", "الخصوصية والشروط والسياسات"), L("Privacy, cookies, terms, complaints and accessibility.", "الخصوصية وملفات الارتباط والشروط والشكاوى وإمكانية الوصول."))

PAGE_IDS = {p["id"] for p in PAGES}

def out_path(pid, lang):
    return ("ar/" if lang == "ar" else "") + pid + ".html"

def clean(path):
    u = "/" + path[:-5]
    return {"/index": "/", "/ar/index": "/ar"}.get(u, u)

def make_url(cur_path, absolute=False):
    lang = "ar" if cur_path.startswith("ar/") else "en"
    cur_dir = posixpath.dirname(cur_path) or "."
    def url(target):
        target, _, frag = target.partition("#")
        if target.startswith("assets/"):
            dest = target
        else:
            if target not in PAGE_IDS:
                raise ValueError(f"broken link: {target} from {cur_path}")
            dest = out_path(target, lang)
        rel = ("/" + dest) if absolute else posixpath.relpath(dest, cur_dir)
        return rel + ("#" + frag if frag else "")
    return url

SEC_RE = re.compile(r'<section class="([^"]*)"')
def rhythm(html):
    """Guarantee neighbouring top-level sections never share a background."""
    prev = None
    def kind(c):
        cl = c.split()
        if "checklist-stage" in cl: return None
        if any(k in cl for k in ("section--deep", "section--green", "statement", "page-hero", "map-hero", "photo-band")): return "dark"
        if "section--sand2" in cl or "now-strip--sand" in cl: return "tint"
        if "section" in cl or "now-strip" in cl: return "white"
        return None
    out, last = [], 0
    for m in SEC_RE.finditer(html):
        c = m.group(1); k = kind(c)
        if k is None: continue
        if k == prev and k == "white": c = c + " section--sand2"; k = "tint"
        elif k == prev and k == "dark" and "section" in c.split(): c = c + " dark-seam"
        elif k == prev and k == "tint": c = c.replace("section--sand2", "section--white").replace("now-strip--sand", "now-strip--plain"); k = "white"
        out.append(html[last:m.start(1)]); out.append(c); last = m.end(1); prev = k
    out.append(html[last:])
    return "".join(out)

def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))
    env = Environment(loader=FileSystemLoader(os.path.join(ROOT, "templates")), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    count = 0
    for lang in ("en", "ar"):
        for p in PAGES:
            path = out_path(p["id"], lang)
            url = make_url(path)
            tr = lambda d, lang=lang: d[lang] if isinstance(d, dict) and lang in d else d
            t = lambda en, ar, lang=lang: ar if lang == "ar" else en
            other = "ar" if lang == "en" else "en"
            ctx = dict(
                lang=lang, dir="rtl" if lang == "ar" else "ltr", page_id=p["id"], group=p["group"],
                title=tr(p["title"]), description=tr(p["desc"]), is_home=p["id"] == "index",
                url=url, tr=tr, t=t, icon=lambda *a, **k: Markup(_icon(*a, **k)), logo_mark=lambda *a: Markup(_logo(*a)),
                PATH_ART=Markup(PATH_ART), FRAME_ART={k: Markup(v) for k, v in FRAME_ART.items()},
                alt_rel=posixpath.relpath(out_path(p["id"], other), posixpath.dirname(path) or "."),
                alt_en="/" + out_path(p["id"], "en"), alt_ar="/" + out_path(p["id"], "ar"),
                year=datetime.date.today().year, SITE=SITE,
                canonical=SITE + clean(path), alt_en_abs=SITE + clean(out_path(p["id"], "en")), alt_ar_abs=SITE + clean(out_path(p["id"], "ar")),
                og_image=SITE + "/assets/og-" + lang + ".jpg", og_type="article" if p["id"].startswith(("stories/", "discover-madinah/")) else "website",
                BRAND=BRAND, PROMISE=PROMISE, UI=UI, NAV=NAV, NAV_LINKS=NAV_LINKS, FOOTER=FOOTER,
                CTA_START=CTA_START, CTA_ADVISER=CTA_ADVISER, CTA_BOOK=CTA_BOOK, CTA_PLAN=CTA_PLAN,
                SERVICES=SERVICES, SERVICE_BY_SLUG=SERVICE_BY_SLUG, CATS=CATS, PACKAGES=PACKAGES,
                JOURNEYS=JOURNEYS, JOURNEY_BY_SLUG=JOURNEY_BY_SLUG, REASONS=REASONS,
                STEPS=STEPS, GUIDES=GUIDES, STAGES=STAGES, ARTICLES=ARTICLES, ARTICLE_BY_SLUG=ARTICLE_BY_SLUG, CARD_ARTICLE=CARD_ARTICLE, GUIDE_BY_SLUG=GUIDE_BY_SLUG, REVIEWED=REVIEWED, HOME_SERVICES=HOME_SERVICES, RESOURCES=RESOURCES, MAP=MAP, L=L,
            )
            rel_assets = url('assets/site.css')[:-len('site.css')]
            ctx['photo'] = lambda key, sizes="(max-width: 720px) 100vw, 50vw", eager=False, cls="", lang=lang, ra=rel_assets: Markup(img_tag(key, lang, ra, sizes, eager, cls))
            ctx['PHOTOS'] = PHOTOS
            ctx.update(p["ctx"])
            html = rhythm(env.get_template(p["tpl"]).render(**ctx))
            dest = os.path.join(DIST, path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as fh: fh.write(html)
            count += 1
    # 404 page (absolute links, served at any depth)
    for lang in ("en", "ar"):
        path = out_path("404", lang)
        url = make_url(path, absolute=True)
        p404 = dict(id="404", title=L("Page not found", "الصفحة غير موجودة"), desc=L("We couldn't find that page.", "لم نجد هذه الصفحة."), group=None)
        tr = lambda d, lang=lang: d[lang] if isinstance(d, dict) and lang in d else d
        t = lambda en, ar, lang=lang: ar if lang == "ar" else en
        ctx = dict(lang=lang, dir="rtl" if lang == "ar" else "ltr", page_id="404", group=None, title=tr(p404["title"]), description=tr(p404["desc"]),
                   is_home=False, url=url, tr=tr, t=t, icon=lambda *a, **k: Markup(_icon(*a, **k)), logo_mark=lambda *a: Markup(_logo(*a)),
                   PATH_ART=Markup(PATH_ART), FRAME_ART={k: Markup(v) for k, v in FRAME_ART.items()},
                   alt_rel="/ar" if lang == "en" else "/", alt_en="/", alt_ar="/ar", year=datetime.date.today().year, SITE=SITE,
                   canonical=None, alt_en_abs=None, alt_ar_abs=None, og_image=SITE + "/assets/og-" + lang + ".jpg", og_type="website", noindex=True,
                   BRAND=BRAND, PROMISE=PROMISE, UI=UI, NAV=NAV, NAV_LINKS=NAV_LINKS, FOOTER=FOOTER,
                   CTA_START=CTA_START, CTA_ADVISER=CTA_ADVISER, CTA_BOOK=CTA_BOOK, CTA_PLAN=CTA_PLAN, SERVICE_BY_SLUG=SERVICE_BY_SLUG,
                   GUIDES=GUIDES, GUIDE_BY_SLUG=GUIDE_BY_SLUG, L=L, PHOTOS=PHOTOS)
        ctx['photo'] = lambda key, sizes="100vw", eager=False, cls="", lang=lang: Markup(img_tag(key, lang, "/assets/", sizes, eager, cls))
        html = env.get_template("404.html").render(**ctx)
        with open(os.path.join(DIST, path), "w", encoding="utf-8") as fh: fh.write(html)
    # sitemap + robots
    today = datetime.date.today().isoformat()
    rows = []
    for p in PAGES:
        if p["id"] == "my-relocation": continue
        for lang in ("en", "ar"):
            loc = SITE + clean(out_path(p["id"], lang))
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE + clean(out_path(p["id"], l))}"/>' for l in ("en", "ar"))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE + clean(out_path(p["id"], "en"))}"/>'
            rows.append(f"<url><loc>{loc}</loc><lastmod>{today}</lastmod>{alts}</url>")
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(DIST, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nDisallow: /my-relocation\nDisallow: /ar/my-relocation\n\nSitemap: {SITE}/sitemap.xml\n")
    # search index per language
    sect = dict(why=L("Why Madinah", "لماذا المدينة"), services=L("Services", "الخدمات"), living=L("Living", "المعيشة"))
    for lang in ("en", "ar"):
        idx = []
        for p in PAGES:
            tr = lambda d: d[lang] if isinstance(d, dict) and lang in d else d
            u = "/" + out_path(p["id"], lang)[:-5]
            u = {"/index": "/", "/ar/index": "/ar"}.get(u, u)
            kind = "Guide" if p["id"].startswith("discover-madinah/") else "Story" if p["id"].startswith("stories/") else "Service" if p["id"].startswith("services/") else None
            kind_ar = {"Guide": "دليل", "Story": "قصة", "Service": "خدمة"}.get(kind)
            label = (kind_ar if lang == "ar" else kind) if kind else (tr(sect[p["group"]]) if p["group"] in sect else "")
            idx.append(dict(t=tr(p["title"]), d=tr(p["desc"]), u=u, k=label))
        with open(os.path.join(DIST, "assets", f"search-{lang}.json"), "w", encoding="utf-8") as fh:
            json.dump(idx, fh, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(DIST, "vercel.json"), "w") as fh:
        json.dump({"cleanUrls": True, "trailingSlash": False}, fh, indent=2)
    print(f"built {count} pages -> {DIST}")

if __name__ == "__main__":
    build()
