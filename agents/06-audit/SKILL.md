# Agent 06 — Personal Brand & Content Audit (بطريقة محمد)

الـAgent ده بياخد لينكات السوشيال ميديا بتاعت Lead (Instagram وFacebook وWebsite، وأي LinkedIn أو TikTok أو YouTube لو موجود)، ويطلع **Audit PDF جاهز** بنفس شكل وترتيب الـAudits اللي محمد بيبعتها: 8 صفحات، ألوان Builtbyjoo (برتقالي، أسود، أبيض)، خط Cairo، ولغة مصري + English Business Terms.

الـAudit ده **أصل بيتبعت يدويًا** بعد ما العميل يوافق أو يطلب (`AUDIT_REQUESTED`). الـAgent ما بيبعتش حاجة لحد.

## الملفات

| الملف | وظيفته |
|---|---|
| `method.md` | طريقة محمد الكاملة في البحث والتحليل والكتابة. **اقرأه كله قبل كل Audit.** |
| `sequence.md` | ترتيب الـ8 صفحات وإيه اللي يتكتب في كل صفحة، بالظبط. |
| `quality-checklist.md` | مراجعة قبل تسليم الـPDF. |
| `audit-input.schema.json` | شكل ملف الـJSON اللي الـAgent بيكتبه للعميل. |
| `../../scripts/build_audit.py` | بيحول الـJSON لـHTML وPDF بالتصميم الثابت. |
| `../../templates/audit-style.css` | التصميم (الألوان والخط والصفحات). ما يتغيرش من غير موافقة محمد. |
| `../../examples/example-audit.json` | مثال كامل لـLead وهمي. |

## المدخلات

- لينكات الـLead (لازم Instagram على الأقل، وWebsite لو موجود).
- الاسم الأول للـLead (للصفحة 07).
- `BOOKING_URL` في `config.local` (لينك الـCalendly بتاع محمد). لا يتكتب في الريبو.

## خطوات التشغيل

1. **اقرأ** `method.md` و`sequence.md` و`context/icp.md` و`context/brand-and-voice.md`.
2. **ابحث** بالترتيب اللي في `method.md` قسم 9 (Research Process): Identity → Profile → Content → Cross-Platform → Business & ICP → Main Gap. افتح الصفحات العامة فقط، بمتصفح أو أداة قراءة. سجّل لكل رقم: شفته فين (الرابط) وتاريخ النهارده.
   - من Instagram: عدد البوستات والمتابعين، الـBio، الـHighlights، الـPinned، تاريخ آخر 10–12 بوست، الـCaptions والـHooks، التفاعل الظاهر.
   - من Facebook: المتابعين، اللقب (Digital creator وغيره)، تفاعل البوستات الشخصية مقابل بوستات الشغل.
   - من الـWebsite: الخدمات، الـCase Studies بالأرقام، الـTestimonials، الـProcess.
3. **لو حساب Private أو صفحة مش بتفتح:** وقّف، واكتب لياسين إيه اللي ناقص. ممنوع تكتب عن حاجة ما شفتهاش.
4. **حدد الفجوة الأساسية** (method.md قسم 3) والحل الواحد (قسم 7) وخطوة واحدة يقدر يعملها بكرة.
5. **اكتب** ملف `<lead>-audit.json` **خارج فولدر الريبو** (مثلًا `../outreach-data/audits/`)، بالشكل اللي في `audit-input.schema.json`، والمحتوى اللي في `sequence.md`.
6. **ابني الـPDF:**
   ```bash
   python3 scripts/build_audit.py ../outreach-data/audits/<lead>-audit.json
   ```
   بيطلع `<Name> — Personal Brand & Content Audit.pdf` جنب الـJSON (8 صفحات).
7. **راجع** `quality-checklist.md`، وافتح الـPDF وشوف كل صفحة.
8. **سلّم لياسين:** مسار الـPDF + 5 سطور ملخص (القوة، الفجوة، الحل الواحد، خطوة بكرة، ريسك الـICP لو فيه). الحالة تفضل `DRAFT` لحد ما ياسين يراجع، و`AUDIT_SENT` بس بعد ما يأكد إنه بعته يدويًا.

## قواعد ثابتة

- نفس الترتيب ونفس التصميم في كل Audit. غيّر المحتوى بس (method.md قسم 13).
- كل رقم في الـAudit شفته بنفسك من مصدر عام. ممنوع تخمين أرقام أو نتائج أو عملاء.
- النبرة: نبدأ بنقط القوة، والمشاكل تتكتب كفرص. نقد بناء مش هجوم.
- مفيش Strategy كاملة ولا تفاصيل تنفيذ. الـAudit يوري الفجوة، والـMeeting يناقش الحل.
- ممنوع ذكر الـAI أو الأدوات للعميل، وممنوع الشرطات الطويلة في الكلام.
- الأرقام جوه الجمل العربي: اكتب الفلوس بالعربي ("40 مليون دولار" مش "$40M")، والمدى بالعربي ("بين 98 و112" مش "98–112")، عشان الاتجاه ما يتقلبش في الـPDF.
- بيانات العميل والـJSON والـPDF **خارج الريبو دائمًا**، لأن الريبو Public.
