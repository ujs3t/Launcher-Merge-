import sys
sys.path.insert(0, '/tmp/work/gen')

LG = "Lcom/oclock/liquidglass/"
BASE = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/"
path = BASE + "HomeAppDrawerView.smali"
s = open(path, encoding='utf-8').read()

i0 = s.index(".method public final updateApps(Ljava/util/List;)V")
seg = s[i0:]
anchor = """    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V
"""
assert seg.count(anchor) == 1, f"P5 anchor count={seg.count(anchor)}"
block = f"""    invoke-virtual {{p0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v0
    invoke-static {{v0, p1}}, {LG}MergeHidden;->filterApps(Landroid/content/Context;Ljava/util/List;)Ljava/util/List;
    move-result-object p1
"""
seg = seg.replace(anchor, anchor + block)
s = s[:i0] + seg
open(path, 'w', encoding='utf-8').write(s)
print("P5 done")
