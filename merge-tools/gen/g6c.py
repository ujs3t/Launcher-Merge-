import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc

LG = "Lcom/oclock/liquidglass/"
BASE = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/"

# ---------- fix P1: MainActivity.onCreate init -> range form ----------
path = BASE + "MainActivity.smali"
s = open(path, encoding='utf-8').read()
old = f"    invoke-static {{p0}}, {LG}MergeApp;->init(Landroid/app/Activity;)V\n"
new = f"    invoke-static/range {{p0 .. p0}}, {LG}MergeApp;->init(Landroid/app/Activity;)V\n"
assert s.count(old) == 1, f"P1 fix count={s.count(old)}"
s = s.replace(old, new)
open(path, 'w', encoding='utf-8').write(s)
print("P1 fixed")

# ---------- fix P6 rows: replace inserted region ----------
path = BASE + "LauncherHomeView.smali"
s = open(path, encoding='utf-8').read()
start_anchor = f"    sget-object v12, {LG}MenuGlyph;->SHIELD:{LG}MenuGlyph;\n    new-instance v16, {LG}MergeLambdaBackup;\n"
end_anchor = "    .line 3994\n    nop\n"
assert s.count(start_anchor) == 1, f"P6 start count={s.count(start_anchor)}"
assert s.count(end_anchor) == 1, f"P6 end count={s.count(end_anchor)}"
i0 = s.index(start_anchor)
i1 = s.index(end_anchor)

def hairline():
    return f"""    const/4 v12, 0x1
    move-object/from16 v11, p0
    invoke-direct/range {{v11 .. v12}}, {LG}LauncherHomeView;->settingsHairline(Z)Landroid/view/View;
    move-result-object v6
    invoke-virtual {{v3, v6}}, {LG}SettingsGlassSectionCard;->addView(Landroid/view/View;)V
"""

def row(glyph, color, title, sub, lam):
    return f"""    sget-object v12, {LG}MenuGlyph;->{glyph}:{LG}MenuGlyph;
    new-instance v16, {LG}{lam};
    move-object/from16 v17, p0
    invoke-direct/range {{v16 .. v17}}, {LG}{lam};-><init>({LG}LauncherHomeView;)V
    const v13, {color}
    const-string v14, {esc(title)}
    const-string v15, {esc(sub)}
    move-object/from16 v11, p0
    invoke-direct/range {{v11 .. v16}}, {LG}LauncherHomeView;->settingsActionRow({LG}MenuGlyph;ILjava/lang/String;Ljava/lang/String;Lkotlin/jvm/functions/Function0;)Landroid/widget/LinearLayout;
    move-result-object v6
    check-cast v6, Landroid/view/View;
    invoke-virtual {{v3, v6}}, {LG}SettingsGlassSectionCard;->addView(Landroid/view/View;)V
"""

rows = ""
rows += row("SHIELD", "-0xb8d4a", "نسخة احتياطية", "تصدير كل الإعدادات والتخطيط إلى ملف ZIP", "MergeLambdaBackup")
rows += hairline()
rows += row("FOLDER", "-0xa1152c", "استعادة نسخة", "استيراد نسخة محفوظة واستبدال الحالي", "MergeLambdaRestore")
rows += hairline()
rows += row("APPS", "-0x48e7b", "إخفاء التطبيقات", "إخفاء تطبيقات من الدرج وبحث Spotlight", "MergeLambdaHidden")
rows += hairline()
rows += row("BELL", "-0x587406", "اللقطة اليومية", "استعادة أو حذف اللقطات التلقائية", "MergeLambdaDaily")

s = s[:i0] + rows + s[i1:]
open(path, 'w', encoding='utf-8').write(s)
print("P6 rows fixed")
