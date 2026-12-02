# ترتيب الـAudit (8 صفحات ثابتة)

ده نفس ترتيب الـAudits اللي محمد بيبعتها. العناوين ثابتة بالإنجليزي، والمحتوى مصري + English Business Terms. كل صفحة فيها فقرات قصيرة، وتنتهي بـ**Goal Box** (سطر واحد بيقول الهدف).

| # | العنوان (ثابت) | المفتاح في الـJSON | إيه اللي يتكتب |
|---|---|---|---|
| غلاف | Personal Brand & Content Audit + الاسم + سطر الدور | `lead.name`, `lead.role_line` | سطر الدور بالإنجليزي، زي "Performance Marketing & Media Buying · Egypt & GCC". |
| 01 | Current Strengths & Positioning | `strengths` | أقوى 3 حاجات عنده فعلًا (خبرة، Proof، Niche). Goal: "الفرصة هنا إننا نخلي المحتوى يعكس حجم الخبرة والـResults اللي عندك فعلًا." |
| 02 | Content Consistency | `consistency` | الاستمرارية الحالية بالأرقام (Stats Box بـ3 أرقام)، وإيه اللي ناقص، وفكرة الـContent System اللي بيحول شغله لمصادر محتوى. |
| 03 | Short-Form Content & Scripting | `short_form` | الـBio والـPinned والـHooks. اقتبس Hook حقيقي من محتواه أو اقترح Hook من نتيجة حقيقية عنده (Quote Box)، وبعدين 4 نقاط تحسين بعناوين English. |
| 04 | Content Strategy & Personal POV | `pov` | اتجاه عجبك في محتواه، وملاحظة مبنية على رقم، و5 موضوعات بتوري تجربته ووجهة نظره. |
| 05 | Business-First Content Positioning | `positioning` | الـPositioning الحالي (Bio، اللقب) مقابل قيمته الحقيقية، و5 موضوعات Business-First. |
| 06 | YouTube & Long-Form Content Ecosystem | `long_form` | المادة الطويلة اللي عنده أو ممكن تبقى عنده، وFlow Box: "One X → Multiple Content Formats"، و4 نقاط. Goal ثابت تقريبًا: "Short-form للـDiscovery والـReach، وLong-form لبناء الـDepth والـTrust والـAuthority." |
| 07 | Final Opportunity | `final` | يبدأ بـ"<الاسم الأول>، أنا شايف إن عندك ..."، وبعدين "الفرصة الأساسية اللي شايفها مش ... لكن إننا:" و5 نقاط مرقمة، وفي الآخر **خطوة واحدة يقدر يبدأ بيها بكرة** (Goal Box). |
| 08 | Next Step | ثابت | بيتكتب أوتوماتيك: Audit مبدئي + اقتراح Meeting + زرار "احجز Meeting الآن" (من `BOOKING_URL`) + Thanks Mohamed. |

## النبرة

- الافتراضي مصري + English Business Terms.
- لو الليد خليجي (سعودي مثلًا) أو محمد طلب نبرة رسمية: حط `"tone": "formal"` في الـJSON، واكتب كل الصفحات بالفصحى (أبرزها، يسعدنا، نرى)، والصفحة 08 هتطلع بالفصحى أوتوماتيك. خاطبه بلقبه (د. / أ.).

## أنواع البلوكات المتاحة في كل صفحة

- `{"p": "نص"}` فقرة. استخدم `**كلمة**` للـBold و`==كلمة==` للون البرتقالي.
- `{"stats": [{"value": "594", "label": "بوست على Instagram"}, ...]}` 3 أرقام بالظبط.
- `{"quote": {"text": "...", "note": "..."}}` اقتباس Hook.
- `{"ul": ["...", "..."]}` نقاط. ممكن تبدأ النقطة بـ`**Title:** ` للعنوان.
- `{"ol": ["...", "..."]}` نقاط مرقمة (للصفحة 07).
- `{"flow": ["One Lecture", "Multiple Content Formats"]}` (للصفحة 06).
- `{"goal": "نص"}` الـGoal Box. **آخر بلوك في كل صفحة.**

## طول الصفحة

كل صفحة لازم تخلص في صفحة واحدة: حوالي 3–5 فقرات قصيرة + بلوك واحد خاص (Stats أو Quote أو Flow) + قائمة واحدة + Goal. لو `build_audit.py` قال إن عدد الصفحات مش 8، اختصر.
