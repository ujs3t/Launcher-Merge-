# البند 2 — تجزئة رمز القفل (Passcode Hashing) · رقعة جاهزة للتطبيق

> **المسار المختار:** A — رقعة Kotlin في المصدر + بناء CI.
> **التكرارات:** 150,000 (كما اخترت).
> **القاعدة:** مأخوذة من `oclock-liquid-glass-` عند الالتزام `542de8e` (فرع `main` وقت إنشاء الرقعة).
> **الحالة:** الرقعة **لم تُصرَّف Kotlin فيها** (لا Android SDK ولا Gradle هنا)، لكن **طبقة Node/العقد** من الـCI شُغّلت محليًا:
> `npm ci && npm test` ⇒ **110/110 اختبار ناجح** + `kotlin guard: ok`.
> **دورة CI الأولى (#1095) فشلت** في `npm test` بسبب اختبار عقد يفرض وجود السطر النصّي القديم — أُصلح في هذه النسخة (v2)، التفاصيل في §2.1. كل ما تحققتُ منه آليًا: أن الرقعة تُطبَّق بنظافة على نسخة نظيفة (`git apply --check` + `apply` فعلي)، وتوازن الأقواس، وعدم بقاء أي إشارة إلى الواجهة القديمة.

---

## 1) ما تفعله الرقعة

| # | قبل (1.9.100) | بعد |
|---|---|---|
| 1 | الرمز يُخزَّن **نصًّا صريحًا** في `SharedPreferences("lock_glass_native_v1")` تحت المفتاح `config` ← `{"…","passcodePin":"1234"}` | الرمز يُخزَّن **تجزئة PBKDF2-HMAC-SHA256** مع ملح عشوائي في `SharedPreferences("oclock_lock")` تحت: `pin_ver / pin_salt / pin_hash / pin_iter / pin_len` |
| 2 | المقارنة `code == getExpectedPin()` (نصّية) | `PinVaultCrypto.sameDigest(...)` بـ`MessageDigest.isEqual` (ثابتة الزمن) |
| 3 | المفتاح `passcodePin` يُكتب في JSON الإعدادات | حُذف من `LockConfig` ومن `load()` ومن `save()` نهائيًا |
| 4 | «الرمز الافتراضي `000000`» يعني «لا رمز» | `PinVault.hasPin()` تقرّر ذلك بوجود تجزئة صالحة |
| 5 | التحقّق على الخيط الرئيسي | على عامل واحد مشترك (`oclock-pin-verify`)، مع جيل جلسة يُبطل أي نتيجة متأخرة |
| 6 | حفظ رمز جديد يكتبه فورًا على الخيط الرئيسي | `setPinAsync` (PBKDF2 على العامل، الردّ على الخيط الرئيسي) |

**ما لا تلمسه الرقعة إطلاقًا:** `PasscodeAttemptPolicy` (4 محاولات / 30 ثانية)، `PinSetupSession` (رفض `000000`)، مسار الرسم والزجاج (`FrostedGlassFallback` / `PerfMonitor` / `LiquidGlassShaders`)، أي أذونات، أي شبكة.

---

## 2) الملفات المتغيّرة (8 ملفات: ‎+490 / ‎−32)

| الملف | النوع | التغيير |
|---|---|---|
| `android/app/src/main/java/com/oclock/liquidglass/PinVault.kt` | **جديد** | مخزن الرمز + `PinVaultCrypto` (PBKDF2/Salt/Hex/ثابت الزمن) + `PinMigration` |
| `android/app/src/main/java/com/oclock/liquidglass/AppState.kt` | تعديل | حذف `passcodePin` من `LockConfig`/`clamp`/`load`/`save` + إضافة `StateStore.rawConfigJson()` |
| `android/app/src/main/java/com/oclock/liquidglass/MainActivity.kt` | تعديل | حقل `pinVault`، الترحيل عند الإقلاع، `verifyPin/pinLength/hasPin`، `setPinAsync`، `requireUnlocked…`، `openForSetup(pinLength())` |
| `android/app/src/main/java/com/oclock/liquidglass/PasscodeOverlayView.kt` | تعديل | استبدال `getExpectedPin` بـ`verifyPin/pinLength/hasPin`، تحقّق غير متزامن بـ`verifyGen`، عامل مشترك |
| `android/app/src/test/java/com/oclock/liquidglass/PasscodeHashTest.kt` | **جديد** | 10 اختبارات JVM نقية (PBKDF2، الملح، المقارنة، شرعية الرمز، قرار الترحيل) |
| `android/app/src/test/java/com/oclock/liquidglass/PinUnlockFlowTest.kt` | تعديل | تحديث بناء الـView (3 معاملات جديدة + `runVerification` مُضمَّن) |
| `android/app/src/test/java/com/oclock/liquidglass/PasscodeOverlaySetupTest.kt` | تعديل | نفس السبب |
| `scripts/app.test.mjs` | تعديل | اختبارات العقد التي كانت **تفرض وجود السطر النصّي** `put("passcodePin", …)` صارت تفرض **غيابه**، وأُضيف اختبار عقد جديد لضمان التجزئة والتحقّق خارج الخيط الرئيسي |

### الترحيل (مرة واحدة، عند أول تشغيل بعد الترقية)
1. `MainActivity` يُنشئ `PinVault` ثم `migrateLegacyIfNeeded(store.rawConfigJson())`.
2. إن كان في JSON رمز صالح 4/6 أرقام ≠ `000000` ⇒ يُجزَّأ ويُخزَّن، ويُضبط `pin_ver=2`.
3. يُعيد `true` ⇒ يُنادى `store.save(cfg)` فيُعاد كتابة JSON **بلا** `passcodePin` ⇒ يُمحى النص الصريح من القرص.
4. عند التكرار التالي: `pin_ver=2` ⇒ لا شيء (Idempotent).
5. `"000000"` أو رمز غير صالح ⇒ «لا رمز» (ومن ثمّ لا مطالبة، تمامًا كالسابق).

### 2.1 دورة CI الأولى (#1095) — الفشل والإصلاح

| البند | التفصيل |
|---|---|
| التشغيل | [run 51973299028](https://github.com/ujs3t/oclock-liquid-glass-/actions/runs/51973299028) (PR #114، run number 1095) |
| الخطوة الفاشلة | **`npm ci && npm test`** — الخطوة الرابعة، **قبل** أي Gradle/Kotlin أو توقيع |
| السبب الجذري | `scripts/app.test.mjs` اختبار «عقد مصدري» كان يؤكد حرفيًا: `assert.ok(state.includes('put("passcodePin", cfg.passcodePin)'))` (السطر 1024) — أي أنه **يفرض وجود الثغرة نفسها** التي أزلناها. وأيضًا السطر 213 كان يؤكد وجود `passcodePin` في `AppState.kt` |
| طبيعة الخطأ | ليس خطأ تصريف Kotlin ولا خللًا في الرقعة — بل **حرس مصدري** يحمي الشيفرة القديمة |
| الإصلاح | عُكس التأكيد إلى **غياب** السطر، وأُضيف اختبار عقد جديد `v1.9.101: the lock code is a salted PBKDF2 digest, never cleartext` يثبّت: PBKDF2/SecureRandom/isEqual/150k، غياب `getExpectedPin` من الـView، وجود `verifyPin(code)` و`PIN_VERIFY_WORKER` و`gen != verifyGen`، وربط `PinVault(this)` + `migrateLegacyIfNeeded(store.rawConfigJson())`، وبقاء `MAX_ATTEMPTS = 4` و`COOLDOWN_MS = 30_000L` |
| التحقق المحلي بعد الإصلاح | `node scripts/kotlin-guard.mjs` ⇒ ok، و`node --test scripts/*.test.mjs` ⇒ **110/110 pass, 0 fail** (كان 108/1) |

**إن كانت نسختك المحلية هي v1 (التي دُفعت في `09f2f32`)**، فلا تُعِد التطبيق من الصفر — طبّق رقعة الإصلاح الصغيرة فقط:

```bash
cd /tmp/oclock-pr
curl -fL -o /tmp/fix-01.patch \
  https://raw.githubusercontent.com/ujs3t/Launcher-Merge-/arena/b82131df-launcher-merge/patches/02-passcode-hash/fix-01-contract-tests.patch
git apply --check /tmp/fix-01.patch && git apply /tmp/fix-01.patch
git add -A && git commit -m "fix(tests): update the source-contract tests for the digested PIN"
git push origin feat/passcode-hash
```

وللنسخ النظيفة استخدم `02-passcode-hash.patch` (v2، يشمل الإصلاح).

---

## 3) التطبيق

```bash
# 1) نسخة نظيفة من المصدر
git clone https://github.com/ujs3t/oclock-liquid-glass-.git
cd oclock-liquid-glass-

# 2) تحقق فقط بلا تعديل
/home/user/Launcher-Merge-/patches/02-passcode-hash/apply.sh --check .

# 3) تطبيق + تحققات آلية
/home/user/Launcher-Merge-/patches/02-passcode-hash/apply.sh .
```

بديل يدوي: `git apply patches/02-passcode-hash/02-passcode-hash.patch`.

---

## 4) ما يجب أن يمرّ محليًا (إن كان عندك Android SDK)

```bash
cd android
gradle :app:testDebugUnitTest :app:assembleDebug :app:lintDebug
```
- الاختبارات المتوقعة: `PasscodeHashTest` (10 حالات) + بقاء 42 ملف اختبار قائمًا أخضر — وبالأخص `PinUnlockFlowTest` و`PasscodeOverlaySetupTest` بعد تحديثهما.
- `lintDebug` يجب أن يبقى بلا `Error/Fatal` (بوابة الـworkflow تفشل عليها).

---

## 5) تشغيل الـCI (الخطوات الدقيقة — هنا موضع الحذر)

الـworkflow `.github/workflows/android.yml` **لا يوقّع بمفتاح التحديث الحقيقي إلا** إذا تحقق شرط `OCLOCK_UPDATE_SIGNER_RUN`، وهو صحيح فقط في:

| الحالة | الشروط |
|---|---|
| `push` أو `workflow_dispatch` | الفرع **`arena/82e52d0e-oclock-liquid-glass`** |
| `workflow_dispatch` | الفرع **`arena/a6b94c16-oclock-liquid-glass`** |
| `pull_request` | الفرع المصدر داخل نفس المستودع، و**قاعدة الـPR = `arena/82e52d0e-oclock-liquid-glass`** |

في كل حالة أخرى يُنشئ الـCI **مفتاحًا مؤقتًا** (`CN=OClock Test Only`) ويصدر الـAPK باسم `OClock-Test-APK-not-an-update` — أي أنه **لن يُثبَّت فوق نسختك الحالية** ولن يُقبل في قناة التحديث.

### التسلسل الموصى به
```bash
git checkout -b arena/b2-passcode-hash
git add -A
git commit -m "security(pin): store the lock code as a salted PBKDF2 digest, drop the cleartext passcodePin field"
git push -u origin arena/b2-passcode-hash
gh pr create --base arena/82e52d0e-oclock-liquid-glass --head arena/b2-passcode-hash \
  --title "security(pin): salted PBKDF2 digest instead of cleartext passcodePin" \
  --body "…"
```
**اسم الـartifact يتبع نوع التشغيل** (آخر `upload-artifact` في الـworkflow):

| نوع التشغيل | اسم الـartifact | الموقّع |
|---|---|---|
| **PR** (حالتنا: من نفس المستودع إلى `arena/82e52d0e-…`) | **`OClock-PR-Test-APK-not-an-update`** | **مفتاح التحديث الحقيقي `CN=Android Debug`** (الاسم يعني «ليس نشرًا في قناة التحديث»، لا «مفتاح مؤقت») |
| `push` / `workflow_dispatch` على فرع المرساة | `OClock-Android-APK` | مفتاح التحديث الحقيقي |
| أي حالة أخرى | `OClock-Test-APK-not-an-update` | مؤقت `CN=OClock Test Only` ⇒ لا يُثبَّت فوق نسختك الحالية |

وللتأكد من الشهادة، اقرأ خطوة «Verify APK signature, alignment and manifest» في سجل التشغيل: يجب أن تظهر
`certificate DN: CN=Android Debug,O=Android,C=US`، وفي «Build installable test APK» نجد `versionCode='…'`.

### عن `versionCode`
`android/app/build.gradle:14` يحسبه `1000 + GITHUB_RUN_NUMBER`. نسختك المثبَّتة حاليًا `versionCode=2094`، لذا يجب أن يكون رقم تشغيل الـCI **> 1094** كي يُقبل التحديث في المكان (وإلا: `INSTALL_FAILED_VERSION_DOWNGRADE`). رقم التشغيل الحالي للمستودع أعلى بكثير على الأرجح — تحقّق قبل التثبيت:
```bash
aapt2 dump badging app-debug.apk | head -n 1     # اقرأ versionCode
```

---

## 6) معايير القبول (تحقّق بعد التثبيت)

> البناء `debuggable=true`، لذا `run-as` يعمل ويمكن التحقّق بلا روت.

```bash
# 1) لم يبقَ أي نص صريح للرمز في الإعدادات
adb shell run-as com.oclock.liquidglass cat shared_prefs/lock_glass_native_v1.xml | grep -c passcodePin
#    المتوقع: 0
adb shell run-as com.oclock.liquidglass grep -E 'passcodePin|"pin_(ver|salt|hash|iter|len)"' shared_prefs/oclock_lock.xml
#    المتوقع: وجود pin_ver/pin_salt/pin_hash/pin_iter/pin_len فقط

# 2) قفل النسخة القديمة يعمل برمزك القديم (ترقية شفافة)
#    افتح القفل برمزك الحالي → يجب أن يفتح من أول محاولة

# 3) ميزانية المحاولات كما هي
#    4 رموز خاطئة → رسالة الإيقاف 30 ثانية

# 4) الطول محفوظ: عيّن 4 أرقام → 4 نقاط بعد إعادة التشغيل، ثم 6 → 6

# 5) تغيير الرمز يعمل من «تغيير الرمز» في محرّر القفل
```

---

## 7) قياس الأداء على الجهاز (مطلوب مرة واحدة)

الرقم 150,000 **غير مُقاس على جهاز هنا**. لقياسه بلا تغيير الرقعة، أضف سطرًا واحدًا مؤقتًا داخل `PinVault.verify` (بعد `val candidate = …`):

```kotlin
android.util.Log.d("OClockPin", "verify took ${System.nanoTime() - t0} ns") // مع val t0 = System.nanoTime() في أول الدالة
```
ثم: `adb logcat -s OClockPin`.

**قاعدة القرار المتفق عليها:** إن كان الوسيط > 400ms على الجهاز الضعيف ⇒ أنزل `PinVaultCrypto.DEFAULT_ITERATIONS` إلى `100_000` (لا يكسر شيئًا: كل تجزئة تحمل `pin_iter` الخاص بها).

⚠️ **ملاحظة صادقة:** خانة «جهاز الاختبار» وصلتني في رسالتك كنصّ قالب `[نعم عندي / لا ما عندي]` بلا اختيار — لم أفترض أي شيء. البنود 6 و7 تحتاج جهازًا؛ أخبرني لاحقًا لأضبط خطة الاختبار.

---

## 8) التراجع

```bash
git revert <commit>          # أو
git apply -R patches/02-passcode-hash/02-passcode-hash.patch
```
التراجع آمن: التجزئة تبقى في `oclock_lock` بلا استخدام، والنسخة القديمة تقرأ غياب `passcodePin` ⇒ تعتبره `000000` ⇒ **قفل معطّل** لا قفل زائف (سلوك مقصود ومُوثَّق).

---

## 9) حدود هذه الرقعة (تأكيد صريح)

1. **لم تُصرَّف ولم تُختبر** — لا Kotlin/Gradle/Android SDK ولا `javac` في هذه البيئة. أول تصريف حقيقي هو CI عندك.
2. **لا تشفير على مستوى Keystore** — هذا بند «المرحلة 2» في `PLAN_02_PASSCODE_HASH.md` §3.6، لم يُنفَّذ.
3. **الفضاء 10⁶** — التجزئة تُزيل النص الصريح وترفع كلفة كل تخمين، ولا تجعل هجومًا خارجيًا على ملف مسروق مستحيلًا. الحماية الفعلية من التخمين هي ميزانية المحاولات القائمة.
4. **مساحة `pin_len`** — إزالتها ممكنة لكنها تكسر تحديد عدد النقاط قبل الإدخال؛ أُبقيت لأنها غير حسّاسة.
