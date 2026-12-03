# Agent 07 — Content Ideas من الـBreakdown (لرسالة الـFollow-up)

الـAgent ده بيشتغل **بعد** ما الـBreakdown (الـAudit بتاع Agent 06) يتبعت للـLead. بياخد ملف الـAudit JSON بتاع الشخص، ويحلله، ويطلع **أفكار محتوى مخصوصة للشخص ده**، مبنية على الفجوة والحل والقوة اللي الـAudit لقاها. بعدها بيكتب **مسودة Follow-up** بتديله فكرة أو اتنين منهم كقيمة جديدة.

الهدف: الـFollow-up ما يبقاش "شفت الـAudit؟"، يبقى قيمة حقيقية مبنية على شغله هو، تثبت إننا فاهمين البيزنس بتاعه وتفتح الكلام للـMeeting.

الـAgent ما بيبعتش حاجة لحد. كل حاجة `DRAFT` لحد ما ياسين يراجع ويبعت يدويًا.

## الملفات

| الملف | وظيفته |
|---|---|
| `method.md` | إزاي نطلع الأفكار من الـBreakdown. **اقرأه كله قبل كل تشغيل.** |
| `ideas-output.schema.json` | شكل ملف الأفكار اللي الـAgent بيكتبه. |
| `../../scripts/check_content_ideas.py` | بيراجع ملف الأفكار على الـAudit (العدد، المصادر، الممنوعات) وبيطلع نسخة Markdown لياسين. |
| `../../examples/example-content-ideas.json` | مثال كامل مبني على `examples/example-audit.json` (Lead وهمي). |

## المدخلات

1. ملف الـAudit JSON بتاع الـLead (اللي Agent 06 كتبه، خارج الريبو).
2. حالة الـLead: لازم تكون `AUDIT_SENT` (ياسين أكد إنه بعت الـAudit يدويًا). لو الحالة لسه `DRAFT` أو `AUDIT_REQUESTED`: وقّف، الأفكار بتتبني على Audit اتبعت فعلًا.
3. آخر رسالة اتبعتت فعلًا للـLead وآخر رد منه لو فيه (نص بس، من ياسين). ده عشان الـFollow-up يكمل من آخر نقطة. لو مش متاح: اكتب كده في `uncertainties` واكتب المسودة على إن آخر حاجة اتبعتت هي الـAudit.
4. القناة: WhatsApp أو Instagram.

## خطوات التشغيل

1. **اقرأ** `method.md` و`context/brand-and-voice.md` و`agents/05-chat-analysis/followup-playbook.md` و`agents/06-audit/sequence.md`.
2. **حلّل الـBreakdown:** طلّع من الـJSON: القوة الأساسية، الفجوة الأساسية، الحل الواحد، الخامات اللي عنده فعلًا (عملاء، Case Studies، محاضرات، Hits قديمة، قناة YouTube...)، والأرقام اللي اتشافت. اكتبهم في `breakdown_analysis`. أي حاجة مش في الـAudit: ممنوع تستخدمها.
3. **طلّع 5 أفكار** بالقواعد اللي في `method.md`. كل فكرة مربوطة بجزء معين من الـAudit (`source_section` + `source_quote` منقول حرفيًا).
4. **اختار فكرة أو اتنين** للـFollow-up (`followup.ideas_used`)، الأقرب لخطوة بكرة اللي في صفحة 07.
5. **اكتب مسودة الـFollow-up** بالقواعد اللي في `method.md` قسم 5.
6. **اكتب الملف** `<lead>-content-ideas.json` **خارج فولدر الريبو** جنب الـAudit JSON.
7. **راجع:**
   ```bash
   python3 scripts/check_content_ideas.py ../outreach-data/audits/<lead>-content-ideas.json --audit ../outreach-data/audits/<lead>-audit.json
   ```
   بيطلع `<Name> — Content Ideas.md` جنب الملف. لو طلع أخطاء: صلّح وشغّل تاني.
8. **سلّم لياسين:** مسار ملف الـMarkdown + 3 سطور: الفكرتين اللي في الـFollow-up، ليه دول بالذات، وأي حاجة محتاجة تأكيد. حالة الرسالة `DRAFT`.

## قواعد ثابتة

- الأفكار للشخص نفسه، عن بيزنسه هو، مش أفكار عامة تنفع لأي حد.
- كل فكرة جاية من الـBreakdown. ممنوع أرقام أو عملاء أو قصص مش موجودة في الـAudit.
- كل الأفكار بتخدم **الحل الواحد** اللي في الـAudit. مش بنفتح مشاكل جديدة.
- أفكار، مش Strategy: مفيش Content Calendar ولا عدد بوستات في الأسبوع ولا Scripts كاملة. التفاصيل مكانها الـMeeting.
- الـFollow-up فيه فكرة أو اتنين بس. باقي الأفكار تفضل عند ياسين ومحمد للمكالمة.
- ممنوع ذكر الـAI أو الأدوات، وممنوع الشرطات الطويلة.
- نفس نبرة الـAudit: لو `"tone": "formal"` في الـAudit، الأفكار والرسالة بالفصحى.
- بيانات العميل والملفات **خارج الريبو دائمًا** (الريبو Public).
