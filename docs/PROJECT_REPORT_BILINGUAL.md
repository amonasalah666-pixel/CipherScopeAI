# CipherScope AI — Project Report / تقرير المشروع

## Submission Details / بيانات التسليم

| Field / البيان | Details / التفاصيل |
|---|---|
| Course / المقرر | [Course name / اسم المقرر] |
| Instructor / المدرس | [Instructor name / اسم المدرس] |
| Team / الفريق | [Team name / اسم الفريق] |
| Team members / أعضاء الفريق | Add 5–8 names and student IDs, or attach the instructor's approval for an exception. / أضيفوا أسماء وأرقام 5–8 طلاب، أو أرفقوا موافقة المدرس على الاستثناء. |
| Submission date / تاريخ التسليم | [Date / التاريخ] |

> **Before submission / قبل التسليم:** Fill in the course, instructor, team, and member fields. The assignment requires teams of 5–8 unless the instructor approves an exception. / يرجى استكمال بيانات المقرر والفريق. التكليف يشترط فريقًا من 5 إلى 8 طلاب ما لم يوافق المدرس على استثناء.

---

## Abstract / الملخص

**English.** CipherScope AI is an educational security application that combines a graphical interface for cryptographic operations with working AI-based phishing-email and malicious-URL detection. A React/Vite frontend communicates with a FastAPI backend. The project demonstrates classical ciphers, authenticated symmetric encryption, public-key cryptography, hashing, digital signatures, password hashing, and machine-learning workflows. Automated tests cover normal use, malformed input, invalid keys, altered ciphertext, modified signed messages, and model-cache behavior.

**العربية.** CipherScope AI تطبيق تعليمي للأمن السيبراني يجمع واجهة رسومية لعمليات التشفير مع ميزتين فعالتين قائمتين على الذكاء الاصطناعي: اكتشاف رسائل التصيد والروابط الضارة. تتواصل واجهة React/Vite مع خادم FastAPI. يعرض المشروع الشفرات التقليدية والتشفير المتماثل الموثّق وتشفير المفتاح العام والتجزئة والتوقيعات الرقمية وتجزئة كلمات المرور ومسارات تعلم الآلة. وتغطي الاختبارات الاستخدام الطبيعي والمدخلات غير الصحيحة والمفاتيح الخاطئة والبيانات المشفّرة المعدّلة والرسائل الموقّعة المعدّلة وسلوك Cache النماذج.

## 1. Objectives and Requirements / الأهداف والمتطلبات

| Requirement / المتطلب | Implementation / التنفيذ |
|---|---|
| Cryptographic algorithms / خوارزميات التشفير | Classical ciphers, AES, ChaCha20, DES demonstration, RSA, ElGamal, ECDH, SHA-256, digital signatures, Argon2 and PBKDF2. / شفرات تقليدية وAES وChaCha20 وعرض تعليمي لـDES وRSA وElGamal وECDH وSHA-256 والتوقيعات الرقمية وArgon2 وPBKDF2. |
| Functional GUI / واجهة عملية | A navigable React interface for choosing tools, entering data, and viewing results and errors. / واجهة React للتنقل واختيار الأدوات وإدخال البيانات وعرض النتائج والأخطاء. |
| Implemented AI feature / ميزة ذكاء اصطناعي منفذة | Text classification for phishing messages and feature-based URL classification; both are callable in the app. / تصنيف نصوص رسائل التصيد وتصنيف الروابط بالاعتماد على الخصائص، وكلاهما يعمل داخل التطبيق. |
| Testing / الاختبارات | Backend audit, Python regression tests, and browser E2E tests include positive and negative cases. / تدقيق للخادم واختبارات Python واختبارات متصفح تشمل حالات صحيحة وخاطئة. |
| Security discussion / اعتبارات أمنية | Educational limitations, authentication gaps, model uncertainty, and sensitive-data handling are documented. / توثيق حدود الاستخدام التعليمي ونقص توثيق الهوية وعدم يقين النماذج والتعامل مع البيانات الحساسة. |

## 2. System Design / تصميم النظام

**English.** The browser UI is built with React and Vite. It sends HTTP requests to a FastAPI service, which validates request schemas and calls Python modules for cryptography or machine learning. Scikit-learn and TF-IDF implement the phishing classifier; a pre-trained URL model is loaded from `ai_security/models/url_detector.joblib`. Datasets are stored separately under `ai_security/`.

**العربية.** بُنيت واجهة المتصفح باستخدام React وVite. وترسل طلبات HTTP إلى خدمة FastAPI التي تتحقق من بنية الطلب ثم تستدعي وحدات Python للتشفير أو تعلم الآلة. يستخدم مصنف التصيد Scikit-learn وTF-IDF، بينما يُحمّل نموذج الروابط المدرّب مسبقًا من `ai_security/models/url_detector.joblib`. وتُحفظ مجموعات البيانات ضمن مجلد `ai_security/`.

**Main flow / المسار الرئيسي**

```text
User / المستخدم → React + Vite UI → FastAPI endpoints → Python crypto / ML modules
                                              ├── phishing email dataset
                                              └── pre-trained URL model
```

### GUI / الواجهة

**English.** The sidebar separates the dashboard, classical cryptography, cryptanalysis, modern cryptography, phishing detection, URL detection, password security, hashing/signatures, and model evaluation. Results are presented beside the relevant input, with validation and error feedback. Model benchmarking is user-triggered so opening the comparison page does not unexpectedly train models or delay message analysis.

**العربية.** تفصل القائمة الجانبية لوحة المعلومات والتشفير التقليدي وتحليل الشفرات والتشفير الحديث واكتشاف التصيد والروابط وأمن كلمات المرور والتجزئة والتوقيعات ومقارنة النماذج. وتظهر النتائج قرب المدخلات مع التحقق من الأخطاء. تشغيل Benchmark يدوي حتى لا يؤدي فتح صفحة المقارنة إلى تدريب غير متوقع أو تعطيل تحليل الرسائل.

## 3. Cryptographic Algorithms / خوارزميات التشفير

| Family / الفئة | Demonstrations / التطبيقات | Key idea / الفكرة الأساسية |
|---|---|---|
| Classical / تقليدية | Caesar, Additive, Multiplicative, Vigenère, Playfair, Affine, Hill, Rail Fence. / قيصر، الجمع، الضرب، فيجينير، بلايفير، أفين، هيل، والسياج الحديدي. | Transformations using small keys; useful for learning, not modern confidentiality. / تحويلات بمفاتيح صغيرة للتعلم وليست لحماية البيانات الحديثة. |
| Symmetric / متماثل | AES-GCM, ChaCha20-Poly1305, and a DES demonstration. / AES-GCM وChaCha20-Poly1305 وعرض لـDES. | A shared secret key encrypts and decrypts. AEAD modes also authenticate ciphertext. / مفتاح سري مشترك للتشفير وفكّه؛ وتوثّق أنماط AEAD سلامة النص المشفّر أيضًا. |
| Public-key / مفتاح عام | RSA-OAEP, educational ElGamal, ECDH. / RSA-OAEP وElGamal التعليمي وECDH. | Public/private key operations or agreement on a shared secret. / عمليات بمفتاح عام وخاص أو اشتقاق سر مشترك. |
| Hashing / تجزئة | SHA-256. / SHA-256. | A one-way digest supports integrity comparison; it is not encryption and cannot be decrypted. / بصمة أحادية الاتجاه لمقارنة السلامة؛ ليست تشفيرًا ولا يمكن فكّها. |
| Signatures / توقيعات | RSA-PSS, ECDSA, Ed25519. / RSA-PSS وECDSA وEd25519. | A private key signs; a public key verifies authenticity and integrity. / يوقّع المفتاح الخاص وتتحقق العامة من الأصالة والسلامة. |
| Password storage / تخزين كلمات المرور | Argon2 and PBKDF2. / Argon2 وPBKDF2. | Slow, salted password hashing for verification, rather than reversible storage. / تجزئة بطيئة ومملّحة للتحقق بدل تخزين قابل للعكس. |

## 4. AI Security Features / ميزات الذكاء الاصطناعي الأمني

### Phishing email classification / تصنيف رسائل التصيد

**English.** TF-IDF converts message text into sparse token features. The user selects Logistic Regression, Multinomial Naive Bayes, or Linear SVM. Interactive analysis trains only the selected model on a deterministic, balanced sample of 12,000 labeled emails (6,000 per class) drawn from the training and validation partitions; the final test partition is excluded. The SVM uses sigmoid calibration; its displayed score is an estimate, not a guaranteed real-world probability. The optional benchmark uses a stratified 60/20/20 train/validation/test split. Models are selected using validation F1, then refit on train plus validation; reported comparison metrics and confusion matrices use the untouched test partition.

**العربية.** يحوّل TF-IDF نص الرسالة إلى خصائص رمزية متناثرة. ويمكن للمستخدم اختيار Logistic Regression أو Multinomial Naive Bayes أو Linear SVM. يدرّب التحليل التفاعلي النموذج المختار فقط على عينة متوازنة وحتمية من 12,000 رسالة معنونة (6,000 من كل فئة) مأخوذة من جزأي التدريب والتحقق، ولا يستخدم مجموعة الاختبار النهائية. يستخدم SVM معايرة Sigmoid؛ والدرجة المعروضة تقدير وليست احتمالًا مضمونًا للواقع. تستخدم المقارنة الاختيارية تقسيمًا طبقيًا بنسبة 60/20/20 للتدريب والتحقق والاختبار. يُختار النموذج وفق F1 على التحقق، ثم يعاد تدريبه على التدريب والتحقق؛ أما المقاييس ومصفوفات الالتباس المعروضة فتحسب على مجموعة الاختبار غير المستخدمة في الاختيار.

### Malicious URL classification / تصنيف الروابط الضارة

**English.** The URL detector extracts 15 URL characteristics and uses trained classification models, including a bundled Random Forest artifact. Nested `StratifiedGroupKFold` splits keep every registered domain within a single partition, with approximately 60/20/20 train/validation/test proportions by URL row. Candidate models are selected by validation F1, refit on train plus validation, and evaluated on the untouched test set. Grouping reduces domain leakage but does not eliminate dataset bias or guarantee detection of new threats.

**العربية.** يستخرج كاشف الروابط 15 خاصية ويستخدم نماذج تصنيف، من بينها Random Forest مرفق. يستخدم تقسيمًا متداخلًا بـ`StratifiedGroupKFold` لإبقاء كل نطاق مسجّل في قسم واحد فقط، وبنسب تقارب 60/20/20 للتدريب والتحقق والاختبار بحسب عدد الروابط. يُختار النموذج وفق F1 على التحقق، ثم يعاد تدريبه على التدريب والتحقق ويُقيّم على اختبار لم يُستخدم في الاختيار. يقلل تجميع النطاقات التسرب لكنه لا يزيل كل تحيز البيانات ولا يضمن اكتشاف التهديدات الجديدة.

### Recorded model metrics / مقاييس النماذج المسجلة

The following are recorded project evaluation results, not guarantees and not a newly repeated benchmark in this report. / النتائج التالية مسجلة في تقييم المشروع، وليست ضمانًا أو Benchmark أُعيد تشغيله لأجل هذا التقرير.

**Evaluation limits / حدود التقييم.** The phishing corpus contains no source, campaign, or sender identifiers, so source-level grouping is unavailable. The live phishing model uses a separate balanced 12,000-message sample from train plus validation; its behavior is not measured by the benchmark table. URL selection is based on validation F1, while the reported metrics use a distinct grouped test split. Neither task has been validated here on a separate external dataset.

The phishing corpus is primarily English-language, and performance on Arabic or other non-English messages has not been independently evaluated. The held-out test results are one dataset-specific evaluation, not a guarantee of real-world performance.

**حدود التقييم.** لا تحتوي بيانات التصيد على معلومات المصدر أو الحملة أو المرسل، لذا يتعذر التجميع على هذا الأساس. يستخدم نموذج التصيد التفاعلي عينة متوازنة مستقلة من 12,000 رسالة من التدريب والتحقق، ولا يقيسه جدول المقارنة مباشرة. ويعتمد اختيار نموذج الروابط على F1 في التحقق، بينما تحسب المقاييس على مجموعة اختبار مجمعة منفصلة. لم يُختبر أي من النموذجين هنا على بيانات خارجية مستقلة. مجموعة التصيد إنجليزية بالأساس، والنتائج النهائية خاصة بهذه البيانات وليست ضمانًا للأداء الواقعي.

**Manual URL spot checks / فحوص يدوية للروابط.** Before the validation and domain-warning changes, the bundled URL model returned Phishing scores of 84.73% for `amazon.com/dp/B000`, 81.33% for `github.com/login`, and 89.07% for the invalid text `not a url`; the rules simultaneously called these inputs Low Risk. The deceptive host `accounts.google.com.verify-user.tk/login` was also only Low Risk from the old rules, while `xn--pypal-4ve.com` was not reliably flagged. These examples show that feature-only benchmark results do not establish reliable URL reputation or real-world detection. The updated API rejects malformed/non-HTTP(S) inputs, flags punycode and brand/domain mismatches, and marks disagreement for recognized provider domains instead of presenting it as an unqualified safe verdict.

قبل تحديث التحقق من الرابط وتحذيرات النطاق، أعاد نموذج الروابط المرفق درجة تصيد 84.73% للرابط `amazon.com/dp/B000` و81.33% لـ`github.com/login` و89.07% للنص غير الصالح `not a url`، بينما صنفتها القواعد في الوقت نفسه منخفضة المخاطر. كما صنفت القواعد القديمة النطاق المخادع `accounts.google.com.verify-user.tk/login` منخفض المخاطر، ولم تكتشف `xn--pypal-4ve.com` بصورة موثوقة. توضح هذه الأمثلة أن نتائج Benchmark المعتمدة على الخصائص لا تثبت سمعة النطاق أو موثوقية الكشف الواقعي. يرفض API المحدّث المدخلات غير الصالحة أو غير HTTP(S)، ويرصد Punycode واختلاف العلامة عن النطاق المسجل، ويعرض تعارض النموذج مع النطاقات المعروفة بوضوح بدل تقديم حكم أمان غير مشروط.

| Task / المهمة | Model / النموذج | Validation F1 / F1 التحقق | Test Accuracy / دقة الاختبار | Test F1 / F1 الاختبار |
|---|---|---:|---:|---:|
| Phishing / التصيد | Logistic Regression | 98.88% | 98.82% | 98.88% |
| Phishing / التصيد | Naive Bayes | 97.45% | 97.11% | 97.17% |
| Phishing / التصيد | Linear SVM | 99.23% | 99.31% | 99.34% |
| URL / الروابط | Logistic Regression | 98.74% | 98.93% | 99.15% |
| URL / الروابط | Random Forest | 99.50% | 99.33% | 99.47% |

## 5. Testing and Results / الاختبارات والنتائج

Tests were run in the project virtual environment on Windows with Python 3.12.10 and scikit-learn 1.9.1. / شُغّلت الاختبارات داخل البيئة الافتراضية للمشروع على Windows باستخدام Python 3.12.10 وscikit-learn 1.9.1.

| Suite / المجموعة | Result / النتيجة | Representative coverage / أمثلة التغطية |
|---|---:|---|
| Backend full-system audit / تدقيق الخادم الشامل | 37 passed, 0 failed / نجاح 37، إخفاق 0 | API routes, compatibility ASGI entry point, crypto round trips, signatures, password verification, AI endpoints and invalid inputs. / مسارات API ومدخل ASGI البديل والتشفير والتوقيعات والتحقق من كلمات المرور وAI والمدخلات غير الصحيحة. |
| Python regressions / اختبارات Python | 27 passed, 0 failed / نجاح 27، إخفاق 0 | Train/validation/test split integrity, domain-disjoint URL splits, API metadata, cache separation/concurrency and crypto regressions. / سلامة تقسيم التدريب والتحقق والاختبار، وفصل النطاقات وبيانات API، واختبارات Cache والتشفير. |
| Browser E2E / اختبارات المتصفح | 29 passed, 0 failed / نجاح 29، إخفاق 0 | Navigation, crypto, security tools, confusion matrices and mobile scrolling for phishing, URL and AI performance tables. / التنقل والتشفير وأدوات الأمن ومصفوفات الالتباس وتمرير جداول التصيد والروابط والأداء على الهاتف. |
| Frontend lint and production build / فحص الواجهة وبناؤها | Passed / نجاح | ESLint and Vite production build; reported separately from functional tests. / ESLint وبناء Vite؛ منفصلان عن الاختبارات الوظيفية. |

**Total automated functional tests / إجمالي الاختبارات الوظيفية الآلية: 93 passed, 0 failed / نجاح 93، إخفاق 0.** ESLint and production build are tracked separately as quality checks. The backend audit includes 37 functional checks; its frontend build is recorded separately as one quality check. / يُتابع ESLint وبناء الإنتاج كفحوص جودة منفصلة. يتضمن تدقيق الخادم 37 فحصًا وظيفيًا، ويُسجل بناء الواجهة فيه كفحص جودة منفصل.

### Performance observation / ملاحظة الأداء

Phishing API timing was measured using the Linear SVM analysis endpoint on one local Windows machine (Intel Core i7-10850H, 31.8 GB RAM, Python 3.12.10, scikit-learn 1.9.1). Three requests with the model-analysis cache cleared took **7.780, 7.750, and 7.797 seconds** (median **7.780 s**). Ten subsequent cached requests took **0.0467–0.0835 seconds** (median **0.0493 s**). These are local observations from a small sample, not a service-level guarantee; other hardware, load, datasets, and dependency versions will differ.

قيس زمن API للتصيد باستخدام Linear SVM على جهاز Windows محلي واحد (Intel Core i7-10850H وذاكرة 31.8 GB وPython 3.12.10 وscikit-learn 1.9.1). استغرقت ثلاثة طلبات بعد تفريغ Cache النموذج **7.780 و7.750 و7.797 ثانية** (الوسيط **7.780 ثانية**). واستغرقت عشرة طلبات لاحقة مع Cache **0.0467–0.0835 ثانية** (الوسيط **0.0493 ثانية**). هذه ملاحظات محلية من عينة صغيرة وليست ضمان أداء للخدمة؛ وقد تختلف حسب الجهاز والضغط والبيانات وإصدارات المكتبات.

## 6. Security Considerations and Limitations / الاعتبارات الأمنية والحدود

- **Educational scope / نطاق تعليمي:** The application is a teaching demonstration, not production security software. / التطبيق للتعليم والعرض وليس برنامج حماية إنتاجيًا.
- **Legacy algorithms / خوارزميات قديمة:** Classical ciphers and DES are insecure for modern confidentiality. / الشفرات التقليدية وDES غير آمنين لحماية البيانات الحديثة.
- **ElGamal / ElGamal:** The implementation uses a simplified 256-bit educational setup; do not use it to protect real data. / يستخدم إعدادًا تعليميًا مبسطًا بطول 256 بت ولا ينبغي استخدامه لحماية بيانات حقيقية.
- **ECDH authentication / توثيق ECDH:** ECDH derives a shared secret but does not prove the peer's identity; a production protocol needs authenticated key exchange. / يشتق ECDH سرًا مشتركًا لكنه لا يثبت هوية الطرف الآخر؛ ويتطلب الاستخدام الإنتاجي تبادل مفاتيح موثقًا.
- **AI uncertainty / عدم يقين AI:** Scores and labels depend on training data and thresholds. Attackers can adapt wording or URLs; false positives and false negatives are possible. / تعتمد النتائج على بيانات التدريب والحدود، ويمكن للمهاجمين تغيير النص أو الرابط، كما يمكن حدوث إنذارات خاطئة أو تهديدات غير مكتشفة.
- **URL feature limitations / حدود خصائص الروابط:** The trained model uses URL-shape features, not live domain reputation, DNS, page contents, or redirect-chain inspection. Brand and punycode warnings are heuristics and may also flag legitimate internationalized domains. / يعتمد نموذج الروابط على خصائص شكل الرابط ولا يفحص السمعة الحية أو DNS أو محتوى الصفحة أو سلسلة التحويلات. وتحذيرات العلامة التجارية وPunycode قواعد تقريبية وقد تشير أيضًا إلى نطاقات دولية سليمة.
- **Privacy / الخصوصية:** Phishing messages may contain personal or confidential information. Use synthetic examples in demonstrations and follow institutional rules for the included dataset. / قد تحتوي الرسائل على بيانات شخصية أو سرية؛ استخدموا أمثلة مصطنعة في العرض والتزموا بسياسات المؤسسة للبيانات المرفقة.
- **Keys and deployment / المفاتيح والنشر:** The project is not a key-management service. Do not expose private keys, secrets, or real credentials during a demo. / المشروع ليس نظامًا لإدارة المفاتيح؛ لا تكشفوا مفاتيح خاصة أو أسرارًا أو بيانات دخول حقيقية في العرض.

## 7. Demonstration Plan / خطة العرض العملي

1. **Successful encryption / تشفير ناجح:** Encrypt then decrypt a short sample with AES-GCM; explain key, nonce, ciphertext, and authentication tag. / شفّروا ثم فكّوا نصًا قصيرًا باستخدام AES-GCM واشرحوا المفتاح وNonce والنص المشفّر ووسم التوثيق.
2. **Failure case / حالة فشل:** Show that an altered ciphertext or wrong key is rejected; do not display a real secret. / اعرضوا رفض النص المشفّر المعدّل أو المفتاح الخاطئ دون كشف سر حقيقي.
3. **Digital signature / توقيع رقمي:** Sign a synthetic message, verify it, then modify the message and show verification fails. / وقّعوا رسالة مصطنعة وتحققوا منها، ثم غيّروها وأظهروا فشل التحقق.
4. **AI phishing detection / اكتشاف التصيد:** Analyze a synthetic suspicious message and discuss indicators, uncertainty, and why the score is not a guarantee. / حللوا رسالة تصيد مصطنعة واشرحوا المؤشرات وعدم اليقين وأن الدرجة ليست ضمانًا.
5. **URL and performance / الرابط والأداء:** Analyze a safe illustrative URL and, if time permits, explicitly launch the model benchmark. Explain the measured cold versus cached API timings. / حللوا رابطًا توضيحيًا آمنًا، وشغّلوا مقارنة النماذج يدويًا عند توفر الوقت، واشرحوا فرق زمن التدريب وCache.

## 8. Conclusion / الخلاصة

**English.** CipherScope AI meets the assignment's core implementation goals: a usable GUI, classical and modern cryptographic demonstrations, hashing and signatures, and working AI-based threat detection. Automated evidence includes positive and negative cases and a measured local performance observation. The report and companion presentation are bilingual. Before submission, the team must complete the cover fields, confirm the required 5–8 members (or attach approval), rehearse the demo, and ensure the claims match the version being presented.

**العربية.** يحقق CipherScope AI الأهداف الأساسية للتكليف: واجهة عملية وعروض للتشفير التقليدي والحديث والتجزئة والتوقيعات وميزات فعلية لاكتشاف التهديدات بالذكاء الاصطناعي. وتشمل أدلة الاختبار حالات نجاح وفشل وملاحظة أداء محلية مقاسة. التقرير والعرض المرافق ثنائيا اللغة. قبل التسليم، يجب استكمال بيانات الغلاف والتأكد من عدد الفريق (5–8 أو إرفاق موافقة) والتدرب على العرض ومطابقة الادعاءات مع النسخة المقدمة.

## References / المراجع

- Project source, datasets and automated tests in this repository. / الشيفرة ومجموعات البيانات والاختبارات الآلية في هذا المستودع.
- Python `cryptography` and scikit-learn libraries used by the project; algorithm behavior should be explained from the implementation and library documentation during the presentation. / مكتبتا `cryptography` وscikit-learn المستخدمتان؛ يُشرح سلوك الخوارزميات من التنفيذ ووثائق المكتبات أثناء العرض.
