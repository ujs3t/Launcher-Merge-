#!/usr/bin/env bash
# تطبيق رقعة «البند 2 — تجزئة رمز القفل» على نسخة نظيفة من مستودع مصدر OClock.
#
#   ./apply.sh --check  /path/to/oclock-liquid-glass-src   # تحقق فقط بلا تعديل
#   ./apply.sh /path/to/oclock-liquid-glass-src            # تطبيق فعلي
#
# يتوقف عند أول خطأ (set -e) ويطبع تحققًا بعد التطبيق.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PATCH="$HERE/02-passcode-hash.patch"
MODE="apply"
if [ "${1:-}" = "--check" ]; then MODE="check"; shift; fi
TARGET="${1:-}"

if [ -z "$TARGET" ] || [ ! -d "$TARGET" ]; then
  echo "الاستخدام: $0 [--check] /path/to/oclock-liquid-glass-src" >&2
  exit 2
fi
if [ ! -f "$TARGET/android/app/build.gradle" ]; then
  echo "خطأ: '$TARGET' لا يبدو مستودع مصدر OClock (لا يوجد android/app/build.gradle)." >&2
  exit 2
fi

cd "$TARGET"

echo "== 1) التحقق من إمكانية التطبيق (git apply --check) =="
git apply --check "$PATCH"

if [ "$MODE" = "check" ]; then
  echo "✔ الرقعة تُطبَّق بنظافة. (لم يُعدَّل أي ملف)"
  exit 0
fi

echo "== 2) التطبيق =="
git apply "$PATCH"

echo "== 3) تحقّقات ما بعد التطبيق =="
fail=0
check() { # check <description> <command...>
  local desc="$1"; shift
  if "$@" >/dev/null 2>&1; then echo "  ✔ $desc"; else echo "  ✘ $desc"; fail=1; fi
}
check "لم تبقَ أي إشارة إلى getExpectedPin" \
  bash -c "! grep -rq 'getExpectedPin' android/app/src"
check "لم يبقَ حقل passcodePin في LockConfig" \
  bash -c "! grep -q 'var passcodePin' android/app/src/main/java/com/oclock/liquidglass/AppState.kt"
check "لم يبقَ put(\"passcodePin\") في StateStore.save" \
  bash -c "! grep -q 'put(\"passcodePin\"' android/app/src/main/java/com/oclock/liquidglass/AppState.kt"
check "ملف PinVault.kt موجود" \
  test -f android/app/src/main/java/com/oclock/liquidglass/PinVault.kt
check "اختبار PasscodeHashTest.kt موجود" \
  test -f android/app/src/test/java/com/oclock/liquidglass/PasscodeHashTest.kt
check "الترحيل موصول في MainActivity" \
  grep -q "migrateLegacyIfNeeded(store.rawConfigJson())" android/app/src/main/java/com/oclock/liquidglass/MainActivity.kt
check "التكرارات = 150000" \
  grep -q "DEFAULT_ITERATIONS = 150_000" android/app/src/main/java/com/oclock/liquidglass/PinVault.kt
check "اختبار العقد الجديد موجود (never cleartext)" \
  grep -q "never cleartext" scripts/app.test.mjs
check "اختبار العقد القديم عُكس إلى غياب السطر النصّي" \
  grep -q "!state.includes('put(" scripts/app.test.mjs

echo
if [ "$fail" -ne 0 ]; then
  echo "✘ التحقق فشل — راجع الملفات أعلاه قبل الدفع." >&2
  exit 1
fi

echo "✔ الرقعة مطبَّقة وكل التحققات ناجحة."
echo
echo "الخطوات التالية (انظر README.md §5):"
echo "  git checkout -b arena/b2-passcode-hash"
echo "  git add -A && git commit -m 'security(pin): store the lock code as a salted PBKDF2 digest'"
echo "  git push -u origin arena/b2-passcode-hash"
echo "  # ثم افتح Pull Request قاعدته arena/82e52d0e-oclock-liquid-glass لاستعادة موقّع التحديث الحقيقي"
