"""Build the reviewed, static lesson JSON used by the app.

Run with: python scripts/generate_content.py
The application reads only the generated JSON files; no content is generated at runtime.
"""
from __future__ import annotations

import json
from pathlib import Path


OUT = Path(__file__).resolve().parents[1] / "src" / "data"

WORLDS = [
    {"id": "home", "de": "Zuhause", "ar": "البيت والبداية", "subtitle": "Begrüßung, Wohnung und Alltag", "icon": "🏠", "color": "#2b9d95"},
    {"id": "market", "de": "Supermarkt", "ar": "السوق", "subtitle": "Einkaufen, Essen und Preise", "icon": "🛒", "color": "#efaa62"},
    {"id": "traffic", "de": "Unterwegs", "ar": "في الطريق", "subtitle": "Bus, Bahn und Orientierung", "icon": "🚌", "color": "#6b8fce"},
    {"id": "work", "de": "Arbeit", "ar": "العمل", "subtitle": "Beruf, Termine und Gespräche", "icon": "🧰", "color": "#9c83b9"},
    {"id": "health", "de": "Gesundheit", "ar": "الصحة", "subtitle": "Körper, Arzt und Apotheke", "icon": "🩺", "color": "#de807e"},
]

# German | Arabic | article (empty for expressions) | visual symbol.
GROUPS = [
    ("home", "Hallo!", "التحية الأولى", """
Hallo|مرحباً||👋
Guten Morgen|صباح الخير||🌅
Guten Tag|نهارك سعيد||☀️
Guten Abend|مساء الخير||🌆
Tschüss|وداعاً||👋
Danke|شكراً||🙏
"""),
    ("home", "Mein Name", "التعارف", """
Name|اسم|der|✍️
Vorname|الاسم الأول|der|🪪
Nachname|اسم العائلة|der|🪪
Adresse|عنوان|die|📍
Stadt|مدينة|die|🏙️
Land|بلد|das|🌍
"""),
    ("home", "Meine Wohnung", "شقتي", """
Wohnung|شقة|die|🏠
Haus|بيت|das|🏡
Zimmer|غرفة|das|🚪
Tür|باب|die|🚪
Fenster|نافذة|das|🪟
Schlüssel|مفتاح|der|🔑
"""),
    ("home", "Möbel", "الأثاث", """
Tisch|طاولة|der|🪑
Stuhl|كرسي|der|🪑
Bett|سرير|das|🛏️
Sofa|أريكة|das|🛋️
Schrank|خزانة|der|🗄️
Lampe|مصباح|die|💡
"""),
    ("home", "Mein Tag", "يومي", """
Morgen|صباح|der|🌅
Abend|مساء|der|🌇
Tag|يوم|der|☀️
Nacht|ليل|die|🌙
Frühstück|فطور|das|🥐
Uhr|ساعة|die|🕒
"""),
    ("market", "Obst kaufen", "شراء الفاكهة", """
Apfel|تفاحة|der|🍎
Banane|موزة|die|🍌
Orange|برتقالة|die|🍊
Birne|كمثرى|die|🍐
Traube|حبة عنب|die|🍇
Erdbeere|فراولة|die|🍓
"""),
    ("market", "Gemüse", "الخضار", """
Tomate|طماطم|die|🍅
Kartoffel|بطاطا|die|🥔
Karotte|جزرة|die|🥕
Gurke|خيار|die|🥒
Zwiebel|بصلة|die|🧅
Salat|سلطة|der|🥗
"""),
    ("market", "In der Bäckerei", "في المخبز", """
Brot|خبز|das|🍞
Brötchen|خبزة صغيرة|das|🥖
Kuchen|كعكة|der|🍰
Keks|بسكويت|der|🍪
Mehl|طحين|das|🌾
Butter|زبدة|die|🧈
"""),
    ("market", "Getränke", "المشروبات", """
Wasser|ماء|das|💧
Milch|حليب|die|🥛
Kaffee|قهوة|der|☕
Tee|شاي|der|🫖
Saft|عصير|der|🧃
Flasche|زجاجة|die|🍾
"""),
    ("market", "An der Kasse", "عند صندوق الدفع", """
Preis|سعر|der|🏷️
Kasse|صندوق الدفع|die|🧾
Euro|يورو|der|💶
Geld|مال|das|💰
Tüte|كيس|die|🛍️
Quittung|إيصال|die|🧾
"""),
    ("traffic", "Verkehrsmittel", "وسائل النقل", """
Bus|حافلة|der|🚌
Bahn|سكة الحديد|die|🚈
Zug|قطار|der|🚆
Fahrrad|دراجة|das|🚲
Auto|سيارة|das|🚗
Taxi|سيارة أجرة|das|🚕
"""),
    ("traffic", "Am Bahnhof", "في المحطة", """
Bahnhof|محطة القطار|der|🚉
Haltestelle|موقف|die|🚏
Bahnsteig|رصيف المحطة|der|🚉
Straße|شارع|die|🛣️
Kreuzung|تقاطع|die|➕
Ampel|إشارة المرور|die|🚦
"""),
    ("traffic", "Fahrkarte", "تذكرة السفر", """
Ticket|تذكرة|das|🎫
Fahrkarte|تذكرة سفر|die|🎟️
Automat|آلة التذاكر|der|🏧
Fahrplan|جدول الرحلات|der|🗓️
Abfahrt|مغادرة|die|↗️
Ankunft|وصول|die|↘️
"""),
    ("traffic", "Den Weg finden", "معرفة الطريق", """
Karte|خريطة|die|🗺️
Weg|طريق|der|🛤️
Richtung|اتجاه|die|🧭
Ecke|زاوية|die|↪️
Brücke|جسر|die|🌉
Ausgang|مخرج|der|🚪
"""),
    ("traffic", "Pünktlich sein", "الوصول في الوقت", """
Minute|دقيقة|die|⏱️
Stunde|ساعة|die|🕐
Fahrgast|راكب|der|🧍
Fahrer|سائق|der|🧑‍✈️
Verspätung|تأخير|die|⌛
Anschluss|وصلة نقل|der|🔄
"""),
    ("work", "Mein Arbeitsplatz", "مكان عملي", """
Arbeit|عمل|die|💼
Büro|مكتب|das|🏢
Firma|شركة|die|🏬
Arbeitsplatz|مكان العمل|der|🖥️
Chef|مدير|der|👨‍💼
Kollegin|زميلة|die|👩‍💼
"""),
    ("work", "Im Büro", "في المكتب", """
Computer|حاسوب|der|💻
Bildschirm|شاشة|der|🖥️
Tastatur|لوحة مفاتيح|die|⌨️
Maus|فأرة الحاسوب|die|🖱️
Telefon|هاتف|das|☎️
E-Mail|بريد إلكتروني|die|✉️
"""),
    ("work", "Zeit und Termine", "الوقت والمواعيد", """
Geburtstag|عيد ميلاد|der|🎂
Pause|استراحة|die|☕
Schicht|وردية عمل|die|🕗
Woche|أسبوع|die|🗓️
Monat|شهر|der|📆
Kalender|تقويم|der|🗓️
"""),
    ("work", "Eine Stelle suchen", "البحث عن وظيفة", """
Beruf|مهنة|der|🧑‍🔧
Bewerbung|طلب توظيف|die|📄
Lebenslauf|سيرة ذاتية|der|📃
Stelle|وظيفة|die|💼
Vorstellungsgespräch|مقابلة عمل|das|🤝
Vertrag|عقد|der|📝
"""),
    ("work", "Zusammen arbeiten", "العمل معاً", """
Besprechung|اجتماع|die|🗣️
Frage|سؤال|die|❓
Antwort|جواب|die|💬
Aufgabe|مهمة|die|📋
Projekt|مشروع|das|🗂️
Nachricht|رسالة|die|✉️
"""),
    ("health", "Mein Kopf", "رأسي", """
Kopf|رأس|der|🧑
Auge|عين|das|👁️
Ohr|أذن|das|👂
Nase|أنف|die|👃
Mund|فم|der|👄
Hand|يد|die|✋
"""),
    ("health", "Mein Körper", "جسمي", """
Arm|ذراع|der|💪
Bein|ساق|das|🦵
Bauch|بطن|der|🧍
Rücken|ظهر|der|🧍
Fuß|قدم|der|🦶
Herz|قلب|das|❤️
"""),
    ("health", "Beim Arzt", "عند الطبيب", """
Arzt|طبيب|der|🧑‍⚕️
Ärztin|طبيبة|die|👩‍⚕️
Praxis|عيادة|die|🏥
Termin|موعد|der|📅
Rezept|وصفة طبية|das|📄
Apotheke|صيدلية|die|⚕️
"""),
    ("health", "Wie geht es dir?", "كيف حالك؟", """
Schmerz|ألم|der|🤕
Fieber|حمّى|das|🌡️
Husten|سعال|der|😷
Schnupfen|زكام|der|🤧
Übelkeit|غثيان|die|🤢
Müdigkeit|تعب|die|😴
"""),
    ("health", "In der Apotheke", "في الصيدلية", """
Medikament|دواء|das|💊
Tablette|حبّة دواء|die|💊
Salbe|مرهم|die|🧴
Ruhe|راحة|die|🛏️
Hilfe|مساعدة|die|🆘
Notruf|اتصال طوارئ|der|☎️
"""),
    ("home", "Familie und Besuch", "العائلة والزيارة", """
Familie|العائلة|die|👨‍👩‍👧
Mutter|الأم|die|👩
Vater|الأب|der|👨
Kind|الطفل|das|🧒
Besuch|الزيارة|der|🎁
helfen|يساعد||🤝
"""),
    ("market", "Mengen und Preise", "الكميات والأسعار", """
Angebot|العرض|das|🏷️
Kilo|كيلوغرام|das|⚖️
Gramm|غرام|das|🧂
teuer|غالٍ||💎
billig|رخيص||🪙
bezahlen|يدفع||💳
"""),
    ("traffic", "Reise planen", "تخطيط الرحلة", """
Reiseziel|وجهة السفر|das|🎯
Rückfahrt|رحلة العودة|die|↩️
umsteigen|يبدّل وسيلة النقل||🔄
Verbindung|خط الرحلة|die|🔗
reservieren|يحجز||🎫
direkt|مباشر||➡️
"""),
    ("work", "Am Telefon", "على الهاتف", """
Anruf|المكالمة|der|📞
erreichbar|متاح للاتصال||📶
vereinbaren|يحدّد موعداً||📅
verschieben|يؤجّل||⏰
Rückmeldung|الرد|die|📨
zurückrufen|يعيد الاتصال||☎️
"""),
    ("health", "Gesund bleiben", "البقاء بصحة جيدة", """
Untersuchung|الفحص|die|🩺
Versicherungskarte|بطاقة التأمين|die|🪪
allergisch|مصاب بالحساسية||🤧
gesund|سليم||🍏
Behandlung|العلاج|die|🏥
Nebenwirkung|أثر جانبي|die|⚠️
"""),
    ("home", "In der Schule", "في المدرسة", """
Schule|مدرسة|die|🏫
Buch|كتاب|das|📘
Heft|دفتر|das|📓
Stift|قلم|der|✏️
lesen|يقرأ||📖
schreiben|يكتب||✍️
"""),
    ("market", "Im Restaurant", "في المطعم", """
Speisekarte|قائمة الطعام|die|📋
Suppe|حساء|die|🥣
Reis|أرز|der|🍚
bestellen|يطلب||🗣️
zahlen|يدفع||💶
Teller|طبق|der|🍽️
"""),
    ("traffic", "Mit dem Fahrrad", "بالدراجة", """
Helm|خوذة|der|⛑️
Radweg|مسار الدراجات|der|🚲
langsam|ببطء||🐢
sicher|بأمان||🛡️
links|يسار||⬅️
rechts|يمين||➡️
"""),
    ("work", "Mein Arbeitstag", "يوم عملي", """
Feierabend|نهاية الدوام|der|🌇
pünktlich|في الوقت المحدد||⏰
anfangen|يبدأ||▶️
Kollege|زميل|der|👨‍💼
fertig|منتهٍ||✅
arbeiten|يعمل||💼
"""),
    ("health", "Bewegung und Sport", "الحركة والرياضة", """
Sport|رياضة|der|🏅
Fußball|كرة القدم|der|⚽
schwimmen|يسبح||🏊
laufen|يركض||👟
spielen|يلعب||🎲
fit|لائق بدنيًا||💪
"""),
    ("home", "Im Garten", "في الحديقة", """
Garten|حديقة|der|🌳
Blume|زهرة|die|🌸
Baum|شجرة|der|🌲
Gras|عشب|das|🌱
Gießkanne|إبريق سقي|die|🚿
gießen|يسقي||💧
"""),
    ("market", "Auf dem Wochenmarkt", "في السوق الأسبوعي", """
Markt|سوق|der|🏪
Stand|بسطة|der|⛺
Händler|بائع|der|🧑‍🌾
frisch|طازج||🥬
Korb|سلّة|der|🧺
probieren|يتذوّق||😋
"""),
    ("traffic", "Im Taxi", "في سيارة الأجرة", """
Taxifahrer|سائق أجرة|der|🚕
Fahrt|مشوار|die|🛣️
Ziel|وجهة|das|🎯
Koffer|حقيبة سفر|der|🧳
Trinkgeld|بقشيش|das|💰
anhalten|يتوقف||✋
"""),
    ("work", "Bewerbungsgespräch", "مقابلة العمل", """
Erfahrung|خبرة|die|⭐
Gehalt|راتب|das|💶
Team|فريق|das|👥
bewerben|يتقدّم لوظيفة||📝
freundlich|ودود||😊
Unterlagen|مستندات|die|📁
"""),
    ("health", "Beim Zahnarzt", "عند طبيب الأسنان", """
Zahn|سن|der|🦷
Zahnarzt|طبيب أسنان|der|🧑‍⚕️
Zahnschmerzen|ألم الأسنان|die|😖
Zahnbürste|فرشاة أسنان|die|🪥
Zahnpasta|معجون أسنان|die|🧴
Zunge|لسان|die|👅
"""),
    ("home", "Kochen in der Küche", "الطبخ في المطبخ", """
Küche|مطبخ|die|🍳
Herd|موقد|der|🔥
Topf|قدر|der|🍲
Messer|سكين|das|🔪
kochen|يطبخ||👩‍🍳
lecker|لذيذ||😋
"""),
    ("market", "Kleidung kaufen", "شراء الملابس", """
Jacke|سترة|die|🧥
Hose|بنطال|die|👖
Hemd|قميص|das|👔
Schuhe|حذاء|die|👞
anprobieren|يجرّب||🪞
Größe|مقاس|die|📏
"""),
    ("traffic", "Zu Fuß in der Stadt", "المشي في المدينة", """
Fußgänger|مشاة|der|🚶
Zebrastreifen|معبر مشاة|der|🦓
Bürgersteig|رصيف|der|🛣️
überqueren|يعبر||↔️
vorsichtig|حذر||⚠️
spazieren|يتنزه||🌳
"""),
    ("work", "Im Meeting", "في الاجتماع", """
Meeting|اجتماع|das|🗣️
Tagesordnung|جدول الأعمال|die|📋
Vorschlag|اقتراح|der|💡
zustimmen|يوافق||👍
diskutieren|يناقش||💬
Ergebnis|نتيجة|das|✅
"""),
    ("health", "Krank sein", "المرض", """
krank|مريض||🤒
Decke|بطانية|die|🛏️
Honig|عسل|der|🍯
ausruhen|يستريح||😴
besser|أفضل||📈
Thermometer|ميزان حرارة|das|🌡️
"""),
    ("home", "Sauber machen", "التنظيف", """
sauber|نظيف||✨
putzen|ينظّف||🧽
Besen|مكنسة|der|🧹
Seife|صابون|die|🧼
Wäsche|غسيل|die|👕
waschen|يغسل||🫧
"""),
    ("market", "Im Café", "في المقهى", """
Café|مقهى|das|☕
Torte|تورتة|die|🎂
Limonade|ليموناضة|die|🥤
Kellner|نادل|der|🤵
sitzen|يجلس||🪑
gemütlich|مريح||😌
"""),
    ("traffic", "Am Flughafen", "في المطار", """
Flughafen|مطار|der|✈️
Flug|رحلة جوية|der|🛫
Pass|جواز سفر|der|🛂
Gepäck|أمتعة|das|🧳
Abflug|إقلاع|der|🛩️
einchecken|يسجّل الوصول||🎫
"""),
    ("work", "Urlaub und Feiertage", "العطلة والأعياد", """
Urlaub|إجازة|der|🏖️
Feiertag|عطلة رسمية|der|🎉
frei|حر||🆓
reisen|يسافر||✈️
Strand|شاطئ|der|🏝️
erholen|يستريح||😌
"""),
    ("health", "Im Notfall", "في حالة الطوارئ", """
Notfall|حالة طارئة|der|🚨
Krankenwagen|سيارة إسعاف|der|🚑
Krankenhaus|مستشفى|das|🏥
Unfall|حادث|der|💥
rufen|يتصل||📞
schnell|سريع||🏃
"""),
    ("home", "Eine Wohnung suchen", "البحث عن شقة", """
Umzug|انتقال|der|📦
Wohnungssuche|البحث عن شقة|die|🔍
Miete|إيجار|die|💶
Kaution|مبلغ التأمين|die|💰
Vermieter|مالك العقار|der|👨‍💼
besichtigen|يعاين||🏠
"""),
    ("market", "Etwas reklamieren", "الاعتراض على منتج", """
Reklamation|شكوى|die|📝
defekt|معطّل||🔧
Kassenbon|إيصال الشراء|der|🧾
umtauschen|يستبدل||🔄
Garantie|ضمان|die|🛡️
beschädigt|تالف||⚠️
"""),
    ("traffic", "Verspätung und Entschuldigung", "التأخير والاعتذار", """
Entschuldigung|اعتذار|die|🙏
verspätet|متأخر||⏰
verpassen|يفوّت||🏃
Gleisänderung|تغيير الرصيف|die|🔀
Durchsage|إعلان|die|📢
warten|ينتظر||🕐
"""),
    ("work", "Sich krankmelden", "الإبلاغ عن المرض", """
Krankmeldung|إبلاغ عن المرض|die|📄
krankschreiben|يمنح إجازة مرضية||🩺
Attest|شهادة طبية|das|📋
anrufen|يتّصل||📞
vertreten|ينوب عن||🤝
Bescheid sagen|يُعلم||💬
"""),
    ("health", "Einen Arzttermin vereinbaren", "تحديد موعد عند الطبيب", """
Sprechstunde|ساعات العيادة|die|🕐
Wartezimmer|غرفة الانتظار|das|🪑
Anmeldung|الاستقبال|die|🏥
überweisen|يحوّل إلى طبيب مختص||➡️
Facharzt|طبيب مختص|der|🧑‍⚕️
absagen|يلغي موعداً||❌
"""),
    ("home", "Ärger mit den Nachbarn", "مشاكل مع الجيران", """
Nachbar|جار|der|👨
Lärm|ضجيج|der|🔊
beschweren|يشتكي||😠
laut|بصوت عالٍ||📢
Ruhezeit|وقت الهدوء|die|🤫
Hausordnung|نظام المنزل|die|📋
"""),
    ("market", "Preise vergleichen", "مقارنة الأسعار", """
Vergleich|مقارنة|der|⚖️
günstiger|أرخص||💰
Sonderangebot|عرض خاص|das|🏷️
Qualität|جودة|die|⭐
Menge|كمية|die|📦
entscheiden|يقرّر||🤔
"""),
    ("traffic", "Stau und Umleitung", "الازدحام والتحويلة", """
Stau|ازدحام مروري|der|🚗
Umleitung|تحويلة|die|🔀
Baustelle|موقع أعمال الطرق|die|🚧
Umweg|طريق بديل|der|↩️
stocken|يتباطأ||🛑
Navi|جهاز الملاحة|das|🗺️
"""),
    ("work", "Überstunden und Urlaubsantrag", "ساعات إضافية وطلب إجازة", """
Überstunden|ساعات إضافية|die|⏰
Urlaubsantrag|طلب إجازة|der|📝
genehmigen|يوافق على||✅
Vertretung|بديل|die|👥
ausgleichen|يعوّض||⚖️
Dienstplan|جدول العمل|der|🗓️
"""),
    ("health", "Symptome beschreiben", "وصف الأعراض", """
Symptom|عَرَض|das|🩺
Schwindel|دوار|der|😵‍💫
Appetit|شهية|der|🍽️
Erkältung|نزلة برد|die|🤧
messen|يقيس||🌡️
anhaltend|مستمر||⏳
"""),
    ("home", "Den Haushalt organisieren", "تنظيم شؤون المنزل", """
Haushalt|شؤون المنزل|der|🏠
Putzplan|جدول التنظيف|der|🗓️
aufteilen|يقسّم||✂️
Wocheneinkauf|التسوّق الأسبوعي|der|🛒
Staubsauger|مكنسة كهربائية|der|🧹
gemeinsam|معاً||👨‍👩‍👧
"""),
    ("market", "Online einkaufen", "التسوّق عبر الإنترنت", """
Bestellung|طلبية|die|📦
Lieferung|توصيل|die|🚚
Versandkosten|تكاليف الشحن|die|💶
Retoure|إرجاع|die|↩️
Konto|حساب|das|👤
liefern|يوصّل||📬
"""),
    ("traffic", "Den Führerschein machen", "الحصول على رخصة القيادة", """
Führerschein|رخصة قيادة|der|🪪
Fahrschule|مدرسة قيادة|die|🚗
Fahrstunde|درس قيادة|die|🕐
Prüfung|امتحان|die|📝
bestehen|ينجح في||✅
üben|يتدرّب||🔁
"""),
    ("work", "Eine Bewerbung schreiben", "كتابة طلب توظيف", """
Anschreiben|خطاب التقديم|das|✉️
Zeugnis|شهادة|das|📜
Anforderung|متطلب|die|📋
beifügen|يُرفق||📎
aussagekräftig|معبّر||⭐
Eignung|ملاءمة|die|✅
"""),
    ("health", "Medikamente richtig einnehmen", "تناول الأدوية بشكل صحيح", """
Dosierung|جرعة|die|💊
Packungsbeilage|نشرة الدواء|die|📄
einnehmen|يتناول||💧
nüchtern|على معدة فارغة||🌅
Wirkung|مفعول|die|✨
vergessen|ينسى||🧠
"""),
]

# Sentence building, gap filling, and dialogue content is authored per mission.
EXAMPLES = [
    ("Guten Morgen, ich heiße Sami.", "صباح الخير، اسمي سامي.", "___ Morgen!", "Guten", "Wie heißen Sie?", "ما اسمك؟", "Ich heiße Sami."),
    ("Mein Name ist Lina.", "اسمي لينا.", "Mein ___ ist Lina.", "Name", "Woher kommen Sie?", "من أين أنت؟", "Ich komme aus Syrien."),
    ("Das ist meine Wohnung.", "هذه شقتي.", "Das ist meine ___.", "Wohnung", "Haben Sie einen Schlüssel?", "هل لديك مفتاح؟", "Ja, hier ist er."),
    ("Der Tisch steht im Zimmer.", "الطاولة في الغرفة.", "Der ___ steht im Zimmer.", "Tisch", "Wo ist das Bett?", "أين السرير؟", "Im Schlafzimmer."),
    ("Wir frühstücken am Morgen.", "نتناول الفطور صباحاً.", "Wir frühstücken am ___.", "Morgen", "Wie spät ist es?", "كم الساعة؟", "Es ist acht Uhr."),
    ("Ich möchte zwei Äpfel.", "أريد تفاحتين.", "Ich möchte zwei ___.", "Äpfel", "Was möchten Sie?", "ماذا تريد؟", "Zwei Äpfel, bitte."),
    ("Die Tomate ist rund, rot und hat viele kleine Kerne.", "الطماطم مستديرة وحمراء وبها بذور صغيرة كثيرة.", "Die ___ ist frisch.", "Tomate", "Haben Sie Kartoffeln?", "هل لديكم بطاطا؟", "Ja, dort drüben."),
    ("Das Brot kostet drei Euro.", "الخبز يكلف ثلاثة يورو.", "Das ___ kostet drei Euro.", "Brot", "Was kostet das Brot?", "كم سعر الخبز؟", "Drei Euro."),
    ("Ich trinke ein Glas Wasser.", "أشرب كوب ماء.", "Ich trinke ein Glas ___.", "Wasser", "Möchten Sie etwas trinken?", "هل تريد شيئاً للشرب؟", "Ja, Wasser, bitte."),
    ("Wo ist die Kasse?", "أين صندوق الدفع؟", "Wo ist die ___?", "Kasse", "Brauchen Sie eine Tüte?", "هل تحتاج إلى كيس؟", "Ja, bitte."),
    ("Ich fahre mit dem Bus.", "أذهب بالحافلة.", "Ich fahre mit dem ___.", "Bus", "Fahren Sie mit dem Bus?", "هل تذهب بالحافلة؟", "Ja, zum Bahnhof."),
    ("Der Bahnhof ist dort.", "محطة القطار هناك.", "Der ___ ist dort.", "Bahnhof", "Wo ist die Haltestelle?", "أين الموقف؟", "Dort an der Straße."),
    ("Ich brauche ein Ticket.", "أحتاج إلى تذكرة.", "Ich brauche ein ___.", "Ticket", "Haben Sie eine Fahrkarte?", "هل لديك تذكرة سفر؟", "Ja, hier ist sie."),
    ("Gehen Sie zur Ampel.", "اذهب إلى إشارة المرور.", "Gehen Sie zur ___.", "Ampel", "Wo ist der Ausgang?", "أين المخرج؟", "Geradeaus und dann links."),
    ("Der Zug hat Verspätung.", "القطار متأخر.", "Der Zug hat ___.", "Verspätung", "Wann fährt der Zug?", "متى ينطلق القطار؟", "In zehn Minuten."),
    ("Ich arbeite im Büro.", "أعمل في المكتب.", "Ich arbeite im ___.", "Büro", "Wo arbeiten Sie?", "أين تعمل؟", "In einem Büro."),
    ("Ich schreibe eine E-Mail.", "أكتب بريداً إلكترونياً.", "Ich schreibe eine ___.", "E-Mail", "Ist der Computer frei?", "هل الحاسوب متاح؟", "Ja, bitte."),
    ("Der Geburtstag ist am Montag.", "عيد الميلاد يوم الاثنين.", "Der ___ ist am Montag.", "Geburtstag", "Wann haben wir Pause?", "متى الاستراحة؟", "Um zwölf Uhr."),
    ("Ich habe einen Lebenslauf.", "لدي سيرة ذاتية.", "Ich habe einen ___.", "Lebenslauf", "Suchen Sie eine Stelle?", "هل تبحث عن وظيفة؟", "Ja, ich bewerbe mich."),
    ("Ich habe eine Frage zum Projekt.", "لدي سؤال عن المشروع.", "Ich habe eine ___ zum Projekt.", "Frage", "Haben Sie die Aufgabe verstanden?", "هل فهمت المهمة؟", "Ja, danke."),
    ("Mein Kopf tut weh.", "رأسي يؤلمني.", "Mein ___ tut weh.", "Kopf", "Wo tut es weh?", "أين يؤلمك؟", "Am Kopf."),
    ("Nach dem Essen tut mir der Bauch weh.", "يؤلمني بطني بعد الأكل.", "Mein ___ tut weh.", "Bauch", "Wo haben Sie Schmerzen?", "أين تشعر بالألم؟", "Im Bauch."),
    ("Ich brauche einen Termin beim Arzt.", "أحتاج إلى موعد عند الطبيب.", "Ich brauche einen ___ beim Arzt.", "Termin", "Haben Sie einen Termin?", "هل لديك موعد؟", "Ja, um zehn Uhr."),
    ("Ich habe Fieber und Husten.", "لدي حمّى وسعال.", "Ich habe ___ und Husten.", "Fieber", "Was fehlt Ihnen?", "ما الذي تعاني منه؟", "Ich habe Fieber."),
    ("Ich brauche ein Medikament.", "أحتاج إلى دواء.", "Ich brauche ein ___.", "Medikament", "Brauchen Sie Hilfe?", "هل تحتاج إلى مساعدة؟", "Ja, bitte."),
    ("Heute besucht uns meine Familie.", "تزورنا عائلتي اليوم.", "Meine ___ kommt heute zu Besuch.", "Familie", "Wann kommt deine Familie?", "متى تأتي عائلتك؟", "Sie kommt heute Abend."),
    ("Das Angebot kostet zwei Euro pro Kilo.", "العرض يكلف يوروين للكيلو.", "Das Produkt ist heute im ___.", "Angebot", "Wie möchten Sie bezahlen?", "كيف تريد أن تدفع؟", "Mit Karte, bitte."),
    ("Ich möchte eine direkte Verbindung reservieren.", "أريد حجز رحلة مباشرة.", "Muss ich in Köln ___?", "umsteigen", "Was ist Ihr Reiseziel?", "ما هي وجهة سفرك؟", "Mein Reiseziel ist Berlin."),
    ("Wir vereinbaren einen Anruf für Dienstag.", "نحدد مكالمة ليوم الثلاثاء.", "Können Sie mich später ___?", "zurückrufen", "Ist Frau Keller erreichbar?", "هل يمكن الوصول إلى السيدة كيلر؟", "Nein, ich bitte um eine Rückmeldung."),
    ("Die Untersuchung ist Teil der Behandlung.", "الفحص جزء من العلاج.", "Bitte bringen Sie Ihre ___ mit.", "Versicherungskarte", "Sind Sie gegen Penicillin allergisch?", "هل لديك حساسية من البنسلين؟", "Nein, ich bin nicht allergisch."),
    ("Ich lerne heute in der Schule.", "أتعلم اليوم في المدرسة.", "Ich lese ein ___.", "Buch", "Was liest du heute?", "ماذا تقرأ اليوم؟", "Ich lese ein Buch."),
    ("Ich bestelle eine Suppe und Reis.", "أطلب حساءً وأرزاً.", "Ich möchte eine ___, bitte.", "Suppe", "Was möchten Sie essen?", "ماذا تريد أن تأكل؟", "Eine Suppe mit Reis, bitte."),
    ("Ich fahre langsam auf dem Radweg.", "أركب الدراجة ببطء على مسار الدراجات.", "Ich fahre auf dem ___.", "Radweg", "Fährst du gern Rad?", "هل تحب ركوب الدراجة؟", "Ja, aber ich trage einen Helm."),
    ("Wir fangen pünktlich um acht Uhr an.", "نبدأ في الساعة الثامنة في الوقت المحدد.", "Um vier Uhr ist ___.", "Feierabend", "Wann fängst du heute an?", "متى تبدأ اليوم؟", "Ich fange um acht Uhr an."),
    ("Am Nachmittag spiele ich Fußball.", "ألعب كرة القدم بعد الظهر.", "Im Sommer gehe ich gern ___.", "schwimmen", "Was machst du gern?", "ماذا تحب أن تفعل؟", "Ich spiele gern Fußball."),
    ("Ich gieße die Blumen im Garten.", "أسقي الزهور في الحديقة.", "Die ___ steht im Garten.", "Blume", "Was machst du im Garten?", "ماذا تفعل في الحديقة؟", "Ich gieße die Blumen."),
    ("Ich kaufe frisches Gemüse auf dem Markt.", "أشتري خضاراً طازجة من السوق.", "Der ___ verkauft frisches Gemüse.", "Händler", "Ist das Gemüse frisch?", "هل الخضار طازجة؟", "Ja, alles ist frisch."),
    ("Das Taxi fährt mich zum Bahnhof.", "سيارة الأجرة تأخذني إلى المحطة.", "Der ___ wartet vor dem Haus.", "Taxifahrer", "Wohin fahren Sie?", "إلى أين تذهب؟", "Zum Bahnhof, bitte."),
    ("Ich habe viel Erfahrung im Team.", "لدي خبرة كبيرة في الفريق.", "Das ___ ist sehr gut.", "Gehalt", "Haben Sie Erfahrung?", "هل لديك خبرة؟", "Ja, fünf Jahre."),
    ("Ich putze meine Zähne jeden Tag.", "أنظّف أسناني كل يوم.", "Der ___ tut weh.", "Zahn", "Tut der Zahn weh?", "هل يؤلمك السن؟", "Ja, seit gestern."),
    ("Ich koche heute in der Küche.", "أطبخ اليوم في المطبخ.", "Das Essen ist ___.", "lecker", "Kochst du gern?", "هل تحب الطبخ؟", "Ja, ich koche gern."),
    ("Ich kaufe eine neue Jacke.", "أشتري سترة جديدة.", "Die ___ passt gut.", "Jacke", "Welche Größe haben Sie?", "ما مقاسك؟", "Ich habe Größe M."),
    ("Wir gehen zu Fuß in die Stadt.", "نذهب مشياً إلى المدينة.", "Bitte ___ Sie die Straße vorsichtig.", "überqueren", "Gehen wir zu Fuß?", "هل نذهب مشياً؟", "Ja, die Stadt ist nah."),
    ("Wir diskutieren den Vorschlag im Meeting.", "نناقش الاقتراح في الاجتماع.", "Das ___ ist gut.", "Ergebnis", "Stimmen Sie dem Vorschlag zu?", "هل توافق على الاقتراح؟", "Ja, ich stimme zu."),
    ("Ich bin krank und bleibe im Bett.", "أنا مريض وأبقى في السرير.", "Mir geht es heute ___.", "besser", "Geht es dir besser?", "هل تشعر بتحسّن؟", "Ja, viel besser, danke."),
    ("Ich putze heute die Wohnung.", "أنظّف الشقة اليوم.", "Die Wohnung ist ___.", "sauber", "Hilfst du mir beim Putzen?", "هل تساعدني في التنظيف؟", "Ja, ich putze gern."),
    ("Wir sitzen im Café und trinken Kaffee.", "نجلس في المقهى ونشرب القهوة.", "Das Café ist sehr ___.", "gemütlich", "Was trinken Sie?", "ماذا تشرب؟", "Einen Kaffee, bitte."),
    ("Mein Flug geht um zehn Uhr.", "رحلتي الجوية تغادر في الساعة العاشرة.", "Der ___ ist um zehn Uhr.", "Abflug", "Haben Sie Ihren Pass?", "هل لديك جواز سفرك؟", "Ja, hier ist mein Pass."),
    ("Im Urlaub reisen wir ans Meer.", "في الإجازة نسافر إلى البحر.", "Ich habe im Sommer ___.", "Urlaub", "Wann haben Sie Urlaub?", "متى إجازتك؟", "Im Juli, zwei Wochen."),
    ("Rufen Sie schnell einen Krankenwagen!", "اتصل بسيارة إسعاف بسرعة!", "Das ist ein ___.", "Notfall", "Was ist passiert?", "ماذا حدث؟", "Ein Unfall auf der Straße."),
    ("Ich würde gern in der Nähe vom Bahnhof wohnen, weil ich dann schneller zur Arbeit komme.", "أودّ أن أسكن بالقرب من المحطة، لأنني سأصل إلى العمل بشكل أسرع.", "Die ___ ist hoch, weil die Wohnung neu und zentral liegt.", "Miete", "Haben Sie die Wohnung schon besichtigt?", "هل عاينت الشقة من قبل؟", "Ja, gestern. Sie ist hell und ruhig, aber die Miete ist hoch."),
    ("Der Toaster ist nach zwei Wochen kaputtgegangen, obwohl ich ihn kaum benutzt habe.", "تعطّل جهاز تحميص الخبز بعد أسبوعين، مع أنني بالكاد استخدمته.", "Der Toaster ist ___, deshalb bringe ich ihn zurück.", "defekt", "Was kann ich für Sie tun?", "كيف يمكنني مساعدتك؟", "Ich möchte den Toaster reklamieren, er ist defekt."),
    ("Es tut mir leid, dass ich zu spät komme, aber der Zug hatte eine halbe Stunde Verspätung.", "أعتذر عن تأخّري، لكن القطار تأخّر نصف ساعة.", "Der Zug ist heute 20 Minuten ___, deshalb verpasse ich meinen Anschluss.", "verspätet", "Warum sind Sie zu spät?", "لماذا تأخّرت؟", "Der Zug war verspätet, und ich habe den Anschluss verpasst."),
    ("Ich muss mich heute krankmelden, weil ich Fieber habe und nicht arbeiten kann.", "يجب أن أبلّغ عن مرضي اليوم، لأن لديّ حمّى ولا أستطيع العمل.", "Ab dem dritten Tag braucht mein Chef ein ___ vom Arzt.", "Attest", "Bis wann sind Sie krankgeschrieben?", "إلى متى أنت في إجازة مرضية؟", "Bis Freitag, das Attest schicke ich per E-Mail."),
    ("Ich möchte einen Termin vereinbaren, weil ich seit einer Woche starke Rückenschmerzen habe.", "أريد تحديد موعد، لأنني أعاني من آلام شديدة في الظهر منذ أسبوع.", "Meine Ärztin hat mich an einen ___ überwiesen, weil sie die Ursache nicht finden konnte.", "Facharzt", "Wann passt es Ihnen am besten?", "متى يناسبك أكثر؟", "Am Dienstagvormittag, wenn es geht."),
    ("Ich würde gern mit dem Nachbarn sprechen, bevor ich mich bei der Hausverwaltung beschwere.", "أودّ التحدث مع الجار قبل أن أشتكي لدى إدارة المبنى.", "Abends ist der ___ aus der Wohnung nebenan so laut, dass ich nicht schlafen kann.", "Lärm", "Stört Sie der Lärm auch?", "هل يزعجك الضجيج أيضاً؟", "Ja, besonders nachts, wenn alle schlafen wollen."),
    ("Ich vergleiche die Preise, bevor ich kaufe, weil ich für die gleiche Qualität nicht mehr zahlen will.", "أقارن الأسعار قبل أن أشتري، لأنني لا أريد أن أدفع أكثر مقابل الجودة نفسها.", "Im anderen Supermarkt ist der Käse ___, aber die Qualität ist schlechter.", "günstiger", "Was ist besser: der teure oder der billige Käse?", "ما الأفضل: الجبن الغالي أم الرخيص؟", "Der billige ist günstiger, aber der teure schmeckt mir besser."),
    ("Auf der Autobahn war ein langer Stau, obwohl wir sehr früh losgefahren sind.", "كان هناك ازدحام طويل على الطريق السريع، مع أننا انطلقنا مبكراً جداً.", "Wegen der Baustelle gibt es eine ___, deshalb fahren wir einen Umweg.", "Umleitung", "Warum sind wir so spät?", "لماذا تأخّرنا كثيراً؟", "Wegen der Baustelle mussten wir eine Umleitung fahren."),
    ("Ich habe im letzten Monat viele Überstunden gemacht, deshalb möchte ich sie im August mit Urlaub ausgleichen.", "عملت ساعات إضافية كثيرة في الشهر الماضي، لذلك أريد تعويضها بإجازة في أغسطس.", "Mein Chef muss den Urlaubsantrag noch ___, bevor ich die Reise buchen kann.", "genehmigen", "Wann möchten Sie Urlaub nehmen?", "متى تريد أن تأخذ إجازة؟", "In den ersten zwei Wochen im August, wenn das möglich ist."),
    ("Ich habe seit drei Tagen Husten und Fieber, obwohl ich viel trinke und mich ausruhe.", "أعاني من السعال والحمّى منذ ثلاثة أيام، مع أنني أشرب كثيراً وأستريح.", "Seit gestern habe ich ___ und mir ist oft übel.", "Schwindel", "Seit wann haben Sie diese Beschwerden?", "منذ متى تعاني من هذه الأعراض؟", "Seit drei Tagen, und es wird nicht besser."),
    ("Wenn wir die Aufgaben aufteilen, ist der Haushalt schneller fertig, als wenn einer alles allein macht.", "إذا قسّمنا المهام، ينتهي العمل المنزلي بشكل أسرع مما لو قام به شخص واحد وحده.", "Wir haben einen ___, damit jede Woche jemand anderes putzt.", "Putzplan", "Wer putzt diese Woche das Bad?", "من ينظّف الحمام هذا الأسبوع؟", "Ich, denn du hast letzte Woche die Küche geputzt."),
    ("Ich bestelle lieber online, weil ich dann nicht schwer tragen muss und die Auswahl größer ist.", "أفضّل الطلب عبر الإنترنت، لأنني لا أضطر إلى حمل أشياء ثقيلة، والاختيارات أوسع.", "Ab 50 Euro sind die ___ kostenlos, deshalb bestelle ich alles zusammen.", "Versandkosten", "Wann kommt meine Bestellung an?", "متى تصل طلبيتي؟", "Morgen, die Lieferung ist schon unterwegs."),
    ("Ich muss noch viele Fahrstunden nehmen, bevor ich die Prüfung machen kann, obwohl ich schon gut fahren kann.", "يجب أن آخذ دروس قيادة كثيرة قبل أن أتمكن من تقديم الامتحان، مع أنني أجيد القيادة بالفعل.", "Wenn ich die ___ bestehe, darf ich endlich allein Auto fahren.", "Prüfung", "Hast du die Prüfung bestanden?", "هل نجحت في الامتحان؟", "Ja, beim zweiten Mal! Ich habe so viel geübt."),
    ("Ich würde mich gern auf die Stelle bewerben, weil die Anforderungen genau zu meiner Erfahrung passen.", "أودّ التقدّم لهذه الوظيفة، لأن المتطلبات تناسب خبرتي تماماً.", "Im ___ schreibe ich, warum ich für die Stelle gut geeignet bin.", "Anschreiben", "Was muss ich der Bewerbung beifügen?", "ماذا يجب أن أرفق بطلب التوظيف؟", "Das Anschreiben, den Lebenslauf und Ihre Zeugnisse."),
    ("Ich nehme die Tabletten nach dem Essen ein, damit sie besser wirken und mein Magen sie verträgt.", "أتناول الأقراص بعد الأكل، لكي يكون مفعولها أفضل وتتحمّلها معدتي.", "Die ___ steht in der Packungsbeilage, und ich muss sie genau einhalten.", "Dosierung", "Habe ich die Tablette heute schon genommen?", "هل تناولت القرص اليوم؟", "Nein, nimm sie jetzt ein, bevor du es vergisst."),
]

LEGACY_OPTION_OVERRIDES = {
    "home-06": {
        "blank": ["Familie", "Verbindung", "Behandlung"],
        "dialogue": ["Sie kommt heute Abend.", "Heute regnet es stark.", "Das Wasser ist kalt."],
    },
    "market-06": {
        "blank": ["Kilo", "Angebot", "Besuch"],
        "dialogue": ["Das ist sehr teuer.", "Mit Karte, bitte.", "Ein Gramm, bitte."],
    },
    "traffic-06": {
        "blank": ["bezahlen", "helfen", "umsteigen"],
        "dialogue": ["Mein Reiseziel ist Berlin.", "Die Familie ist billig.", "Ich bin allergisch."],
    },
    "work-06": {
        "blank": ["zurückrufen", "umsteigen", "bezahlen"],
        "dialogue": ["Das Angebot ist billig.", "Nein, ich bitte um eine Rückmeldung.", "Das Reiseziel ist dort."],
    },
    "health-06": {
        "blank": ["Rückfahrt", "Rückmeldung", "Versicherungskarte"],
        "dialogue": ["Nein, ich bin nicht allergisch.", "Ich möchte zwei Kilo.", "Bitte rufen Sie zurück."],
    },
}

# Hand-reviewed gap sentences that differ from the short EXAMPLES sentence.
# The checked-in JSON is the source of truth; these overrides make the
# generator reproduce it instead of silently reverting the corrections.
BLANK_SENTENCE_OVERRIDES = {
    "home-04": "Der ___ hat eine große Platte. Darauf stehen Lampe und Bücher.",
    "market-02": "Die ___ ist rund, rot und hat viele kleine Kerne.",
    "market-03": "Das ___ ist ein großer Laib, den ich in Scheiben schneide.",
    "market-04": "Ich trinke ein Glas ___. Das Getränk ist klar und schmeckt nach nichts.",
    "traffic-01": "Ich fahre mit dem ___. Er fährt auf der Straße und hält an Bushaltestellen.",
    "traffic-06": "Muss ich in Köln in einen anderen Zug ___?",
    "work-04": "Ich habe einen ___ mit meinem beruflichen Werdegang geschrieben.",
    "work-05": "Ich möchte eine ___ zum Projekt stellen.",
    "health-01": "Ich habe starke Kopfschmerzen. Mein ___ tut weh.",
    "health-02": "Nach dem Essen tut mir der ___ weh.",
    "home-07": "Ich lese ein ___ mit vielen Kapiteln und einer langen Geschichte.",
    "market-07": "Ich möchte eine ___ essen, bitte.",
}

# Hand-reviewed blank options that the rotate() default would get wrong
# (a distractor that also fits the gap, or an option from another mission).
BLANK_OPTION_OVERRIDES = {
    "health-01": ["Kopf", "Bauch", "Bein"],
    "home-07": ["Buch", "Schule", "Stift"],
    "traffic-02": ["Bahnsteig", "Bahnhof", "Haltestelle"],
}

# Explicitly accepted alternative answers, keyed by (lesson, part).
ACCEPTED_ANSWERS = {
    ("home-02", "blank"): ["Vorname"],
    ("market-03", "dialogue"): ["Das kostet drei Euro."],
    ("work-07", "phrase"): ["Wir fangen um acht Uhr pünktlich an."],
}

ILLUSTRATIONS = {
    "home-03-03": "room", "home-04-01": "table", "home-04-02": "chair",
    "home-04-05": "wardrobe", "home-04-06": "lamp", "home-06-05": "visitor",
    "market-03-02": "bread-roll", "market-03-05": "flour", "market-04-06": "bottle",
    "market-05-02": "cash-register", "market-06-03": "gram", "market-06-06": "pay",
    "traffic-02-03": "platform", "traffic-02-05": "intersection", "traffic-03-03": "ticket-machine",
    "traffic-03-05": "departure", "traffic-03-06": "arrival", "traffic-04-02": "path",
    "traffic-04-04": "corner", "traffic-05-04": "driver", "traffic-05-05": "delay",
    "traffic-05-06": "transfer", "traffic-06-01": "destination", "traffic-06-05": "reserve",
    "work-04-01": "profession", "work-04-05": "interview", "work-06-04": "reschedule",
    "health-01-01": "head", "health-02-03": "abdomen", "health-02-04": "back",
    "health-03-06": "pharmacy", "health-04-01": "pain", "health-04-03": "cough",
    "health-05-01": "medicine", "health-05-02": "tablet", "health-06-03": "allergy",
    "health-06-04": "healthy",
}

WRONG_REPLIES = [
    "Gute Nacht.", "Das kostet drei Euro.", "Ich nehme den Bus.",
    "Ich habe Kopfschmerzen.", "Ich suche eine Wohnung.",
]


def rotate(options: list[str], shift: int) -> list[str]:
    """Move the correct answer away from a fixed slot so position 0 carries no signal."""
    offset = shift % len(options)
    return options[offset:] + options[:offset]


def build() -> None:
    if len(GROUPS) != 65 or len(EXAMPLES) != 65:
        raise ValueError("Expected exactly 65 authored missions")
    vocabulary: list[dict] = []
    lessons: list[dict] = []
    lesson_number_by_world: dict[str, int] = {}
    for index, ((world, title_de, title_ar, raw_words), example) in enumerate(zip(GROUPS, EXAMPLES, strict=True)):
        rows = [line.strip().split("|") for line in raw_words.strip().splitlines()]
        if len(rows) != 6 or any(len(row) != 4 for row in rows):
            raise ValueError(f"Mission {index + 1} needs six complete words")
        lesson_number = lesson_number_by_world.get(world, 0) + 1
        lesson_number_by_world[world] = lesson_number
        lesson_id = f"{world}-{lesson_number:02d}"
        word_ids = []
        for word_index, (german, arabic, article, icon) in enumerate(rows, start=1):
            word_id = f"{lesson_id}-{word_index:02d}"
            word_ids.append(word_id)
            word = {
                "id": word_id, "german": german, "arabic": arabic,
                "article": article or None, "icon": icon, "world": world,
            }
            if word_id in ILLUSTRATIONS:
                word["illustration"] = ILLUSTRATIONS[word_id]
            vocabulary.append(word)
        phrase, phrase_ar, blank_sentence, blank_answer, prompt, prompt_ar, reply = example
        blank_sentence = BLANK_SENTENCE_OVERRIDES.get(lesson_id, blank_sentence)
        distractors = [row[0] for row in rows if row[0] != blank_answer]
        if len(distractors) < 2:
            raise ValueError(f"Mission {lesson_id} needs two words that differ from the gap answer")
        wrong = [item for item in WRONG_REPLIES if item != reply][:2]
        if len(wrong) < 2:
            raise ValueError(f"Mission {lesson_id} needs two wrong replies")
        overrides = LEGACY_OPTION_OVERRIDES.get(lesson_id)
        if lesson_id in BLANK_OPTION_OVERRIDES:
            blank_options = BLANK_OPTION_OVERRIDES[lesson_id]
        elif overrides:
            blank_options = overrides["blank"]
        else:
            blank_options = rotate([blank_answer, *distractors[:2]], index)
        dialogue_options = overrides["dialogue"] if overrides else rotate([reply, *wrong], index + 1)
        if len(set(blank_options)) != 3 or len(set(dialogue_options)) != 3:
            raise ValueError(f"Mission {lesson_id} produced duplicate answer options")
        phrase_data: dict = {"german": phrase, "arabic": phrase_ar}
        blank_data: dict = {"sentence": blank_sentence, "answer": blank_answer,
                            "options": blank_options}
        dialogue_data: dict = {"prompt": prompt, "promptAr": prompt_ar,
                               "answer": reply, "options": dialogue_options}
        for part, data in (("phrase", phrase_data), ("blank", blank_data), ("dialogue", dialogue_data)):
            accepted = ACCEPTED_ANSWERS.get((lesson_id, part))
            if accepted:
                data["acceptedAnswers"] = accepted
        lessons.append({
            "id": lesson_id, "world": world, "order": index,
            "titleDe": title_de, "titleAr": title_ar, "wordIds": word_ids,
            "phrase": phrase_data,
            "blank": blank_data,
            "dialogue": dialogue_data,
        })
    if len(lesson_number_by_world) != len(WORLDS) or any(count != 13 for count in lesson_number_by_world.values()):
        raise ValueError("Expected thirteen missions for every world")
    if len(vocabulary) != 390 or len({word["id"] for word in vocabulary}) != 390:
        raise ValueError("Expected 390 unique vocabulary entries")
    OUT.mkdir(parents=True, exist_ok=True)
    for filename, data in (("worlds.json", WORLDS), ("vocabulary.json", vocabulary), ("lessons.json", lessons)):
        (OUT / filename).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(WORLDS)} worlds, {len(lessons)} lessons, {len(vocabulary)} words")


if __name__ == "__main__":
    build()
