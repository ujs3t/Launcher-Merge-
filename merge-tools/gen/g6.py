import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc

LG = "Lcom/oclock/liquidglass/"
BASE = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/"

def load(name):
    with open(BASE + name, encoding='utf-8') as f:
        return f.read()

def save(name, s):
    with open(BASE + name, 'w', encoding='utf-8') as f:
        f.write(s)

def replace_once(s, old, new, tag):
    n = s.count(old)
    assert n == 1, f"{tag}: anchor count={n}"
    return s.replace(old, new)

def method_bounds(s, header):
    i = s.index(header)
    j = s.index("\n.method ", i + 1)
    return i, j

# ---------- P1: MainActivity.onCreate -> MergeApp.init ----------
ma = load("MainActivity.smali")
old = """    invoke-super/range {p0 .. p1}, Landroidx/fragment/app/FragmentActivity;->onCreate(Landroid/os/Bundle;)V
"""
new = old + f"""
    invoke-static {{p0}}, {LG}MergeApp;->init(Landroid/app/Activity;)V
"""
ma = replace_once(ma, old, new, "P1 onCreate init")

# ---------- P2: MainActivity.onActivityResult -> MergeBackup.handleResult ----------
old = """    invoke-super {p0, p1, p2, p3}, Landroidx/fragment/app/FragmentActivity;->onActivityResult(IILandroid/content/Intent;)V
"""
new = old + f"""
    invoke-static {{p0, p1, p2, p3}}, {LG}MergeBackup;->handleResult(Landroid/app/Activity;IILandroid/content/Intent;)Z
    move-result v0
    if-nez v0, :merge_bk_ret
    return-void
    :merge_bk_ret
"""
ma = replace_once(ma, old, new, "P2 onActivityResult")
save("MainActivity.smali", ma)
print("P1,P2 done")

# ---------- P3: LauncherHomeView.makeItem$lambda$134 weather/note tap ----------
lh = load("LauncherHomeView.smali")
i0, i1 = method_bounds(lh, ".method private static final makeItem$lambda$134(")
seg = lh[i0:i1]
anchor = "    :cond_3\n"
assert seg.count(anchor) == 1, f"P3 cond_3 count={seg.count(anchor)}"
block = f"""    invoke-virtual {{v0}}, {LG}HomeItem;->getKind()Ljava/lang/String;
    move-result-object v1
    const-string v2, "weather"
    invoke-virtual {{v1, v2}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v1
    if-nez v1, :merge_weather_tap
    invoke-virtual {{v0}}, {LG}HomeItem;->getKind()Ljava/lang/String;
    move-result-object v1
    const-string v2, "note"
    invoke-virtual {{v1, v2}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v1
    if-nez v1, :merge_note_tap
    goto :merge_orig_switch
    :merge_weather_tap
    invoke-virtual {{p0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v1
    invoke-static {{v1}}, {LG}MergeApp;->activityOf(Landroid/content/Context;)Landroid/app/Activity;
    move-result-object v1
    if-eqz v1, :merge_orig_switch
    invoke-virtual {{v0}}, {LG}HomeItem;->getId()Ljava/lang/String;
    move-result-object v2
    move-object v3, p1
    invoke-static {{v1, v2, v3}}, {LG}MergeWeather;->onTap(Landroid/app/Activity;Ljava/lang/String;Landroid/view/View;)V
    goto/16 :goto_4
    :merge_note_tap
    invoke-virtual {{p0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v1
    invoke-static {{v1}}, {LG}MergeApp;->activityOf(Landroid/content/Context;)Landroid/app/Activity;
    move-result-object v1
    if-eqz v1, :merge_orig_switch
    invoke-virtual {{v0}}, {LG}HomeItem;->getId()Ljava/lang/String;
    move-result-object v2
    move-object v3, p1
    invoke-static {{v1, v2, v3}}, {LG}MergeNote;->openEditor(Landroid/app/Activity;Ljava/lang/String;Landroid/view/View;)V
    goto/16 :goto_4
    :merge_orig_switch
"""
seg = seg.replace(anchor, anchor + block)
lh = lh[:i0] + seg + lh[i1:]
print("P3 done")

# ---------- P4: Spotlight ensureIndex filter ----------
old = """    invoke-virtual {v4}, Lcom/oclock/liquidglass/LauncherController;->getApps()Ljava/util/List;

    move-result-object v4

    .line 9187
    .local v4, "cur":Ljava/util/List;
"""
new = old + f"""    invoke-virtual {{v0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v5
    invoke-static {{v5, v4}}, {LG}MergeHidden;->filterApps(Landroid/content/Context;Ljava/util/List;)Ljava/util/List;
    move-result-object v4
"""
assert lh.count(old) == 1, f"P4 anchor count={lh.count(old)}"
lh = lh.replace(old, new)
print("P4 done")

# ---------- P6: showHomeMenu(Z) settings rows ----------
i0, i1 = method_bounds(lh, ".method private final showHomeMenu(Z)V")
seg = lh[i0:i1]
anchor = "    .line 3994\n    nop\n"
assert seg.count(anchor) == 1, f"P6 anchor count={seg.count(anchor)}"

def hairline():
    return f"""    const/4 v6, 0x1
    invoke-direct {{p0, v6}}, {LG}LauncherHomeView;->settingsHairline(Z)Landroid/view/View;
    move-result-object v6
    invoke-virtual {{v3, v6}}, {LG}SettingsGlassSectionCard;->addView(Landroid/view/View;)V
"""

def row(glyph, color, title, sub, lam):
    return f"""    sget-object v12, {LG}MenuGlyph;->{glyph}:{LG}MenuGlyph;
    new-instance v16, {LG}{lam};
    invoke-direct {{v16, p0}}, {LG}{lam};-><init>({LG}LauncherHomeView;)V
    const v13, {color}
    const-string v14, {esc(title)}
    const-string v15, {esc(sub)}
    move-object v11, p0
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

seg = seg.replace(anchor, rows + anchor)
lh = lh[:i0] + seg + lh[i1:]
save("LauncherHomeView.smali", lh)
print("P3,P4,P6 done")

# ---------- P5: HomeAppDrawerView.updateApps filter ----------
hd = load("HomeAppDrawerView.smali")
i0, i1 = method_bounds(hd, ".method public final updateApps(Ljava/util/List;)V")
seg = hd[i0:i1]
anchor = """    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V
"""
assert seg.count(anchor) == 1, f"P5 anchor count={seg.count(anchor)}"
block = f"""    invoke-virtual {{p0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v0
    invoke-static {{v0, p1}}, {LG}MergeHidden;->filterApps(Landroid/content/Context;Ljava/util/List;)Ljava/util/List;
    move-result-object p1
"""
seg = seg.replace(anchor, anchor + block)
hd = hd[:i0] + seg + hd[i1:]
save("HomeAppDrawerView.smali", hd)
print("P5 done")
print("g6 ALL DONE")
