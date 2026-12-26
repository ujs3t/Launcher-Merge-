import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc

LG = "Lcom/oclock/liquidglass/"
BASE = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/"
path = BASE + "HomeWidgetsContent.smali"
s = open(path, encoding='utf-8').read()

i0 = s.index(".method static constructor <clinit>()V")
i1 = s.index("\n.method ", i0 + 1)
seg = s[i0:i1]

# 12 -> 16 entries
old = "    const/16 v0, 0xc\n"
assert seg.count(old) == 1, f"array size count={seg.count(old)}"
seg = seg.replace(old, "    const/16 v0, 0x10\n")

def entry(idx, kind, title, sub, cat, sx, sy):
    return f"""    new-instance v3, {LG}BuiltinWidgetMeta;
    const/16 v26, {sx}
    const/16 v27, {sy}
    const-string v22, "{kind}"
    const-string v23, {esc(title)}
    const-string v24, {esc(sub)}
    const-string v25, "{cat}"
    move-object/from16 v21, v3
    invoke-direct/range {{v21 .. v27}}, {LG}BuiltinWidgetMeta;-><init>(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;II)V
    const/16 v21, {idx}
    aput-object v3, v1, v21
"""

anchor = "    const/16 v21, 0xb\n\n    aput-object v3, v1, v21\n"
assert seg.count(anchor) == 1, f"music aput count={seg.count(anchor)}"
add = ""
add += entry("0xc", "weather", "الطقس", "اضغط لتعيين المدينة وتحديثها", "core", "0x4", "0x2")
add += entry("0xd", "compass", "البوصلة", "اتجاه الشمال لحظياً", "core", "0x2", "0x2")
add += entry("0xe", "note", "ملاحظة", "نص محلي — اضغط للتحرير", "core", "0x4", "0x2")
add += entry("0xf", "digiclock", "ساعة رقمية", "وقتك الآن بأرقام كبيرة", "core", "0x4", "0x2")
seg = seg.replace(anchor, anchor + add)

s = s[:i0] + seg + s[i1:]
open(path, 'w', encoding='utf-8').write(s)
print("g7 catalog done")
