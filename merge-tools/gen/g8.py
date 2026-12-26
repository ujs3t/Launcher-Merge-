import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc

LG = "Lcom/oclock/liquidglass/"
HB = LG + "HomeBuiltinView"
BASE = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/"
path = BASE + "HomeBuiltinView.smali"
s = open(path, encoding='utf-8').read()
SB = "Ljava/lang/StringBuilder;"

def sb_chain(target, sbreg, strreg, items):
    out = []
    out.append(f"    new-instance {sbreg}, {SB}")
    out.append(f"    invoke-direct {{{sbreg}}}, {SB}-><init>()V")
    for kind, val in items:
        if kind == 's':
            out.append(f"    const-string {strreg}, {esc(val)}")
            out.append(f"    invoke-virtual {{{sbreg}, {strreg}}}, {SB}->append(Ljava/lang/String;){SB}")
        elif kind == 'r':
            out.append(f"    invoke-virtual {{{sbreg}, {val}}}, {SB}->append(Ljava/lang/String;){SB}")
        elif kind == 'i':
            out.append(f"    invoke-virtual {{{sbreg}, {val}}}, {SB}->append(I){SB}")
        out.append(f"    move-result-object {sbreg}")
    out.append(f"    invoke-virtual {{{sbreg}}}, {SB}->toString()Ljava/lang/String;")
    out.append(f"    move-result-object {target}")
    return "\n".join(out) + "\n"

def mtext(text_reg, tf_reg, cx_reg, cy_reg, size_reg, color_reg):
    return f"""    move-object/from16 v18, v0
    move-object/from16 v19, v1
    move-object/from16 v20, {text_reg}
    move-object/from16 v21, {tf_reg}
    move/from16 v22, {cx_reg}
    move/from16 v23, {cy_reg}
    move/from16 v24, {size_reg}
    move/from16 v25, {color_reg}
    invoke-direct/range {{v18 .. v25}}, {HB};->mergeText(Landroid/graphics/Canvas;Ljava/lang/String;Landroid/graphics/Typeface;FFFI)V
"""

def prelude_amiri_sans():
    # v4=ink v5=ctx v13=amiri v14=sansBold ; assumes v0=this
    return f"""    invoke-direct {{v0}}, {HB};->getEffectiveInk()I
    move-result v4
    invoke-virtual {{v0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v5
    sget-object v12, {LG}HomeWidgetsContent;->INSTANCE:{LG}HomeWidgetsContent;
    invoke-virtual {{v12, v5}}, {LG}HomeWidgetsContent;->amiriFont(Landroid/content/Context;)Landroid/graphics/Typeface;
    move-result-object v13
    sget-object v12, Landroid/graphics/Typeface;->SANS_SERIF:Landroid/graphics/Typeface;
    const/4 v15, 0x1
    invoke-static {{v12, v15}}, Landroid/graphics/Typeface;->create(Landroid/graphics/Typeface;I)Landroid/graphics/Typeface;
    move-result-object v14
"""

helpers = f"""
.method private final mergePad2(I)Ljava/lang/String;
    .locals 3
    const/16 v0, 0xa
    if-lt p1, v0, :merge_small
    invoke-static {{p1}}, Ljava/lang/Integer;->toString(I)Ljava/lang/String;
    move-result-object v0
    return-object v0
    :merge_small
    new-instance v0, {SB}
    invoke-direct {{v0}}, {SB}-><init>()V
    const-string v1, "0"
    invoke-virtual {{v0, v1}}, {SB}->append(Ljava/lang/String;){SB}
    move-result-object v0
    invoke-virtual {{v0, p1}}, {SB}->append(I){SB}
    move-result-object v0
    invoke-virtual {{v0}}, {SB}->toString()Ljava/lang/String;
    move-result-object v0
    return-object v0
.end method

.method private final mergeText(Landroid/graphics/Canvas;Ljava/lang/String;Landroid/graphics/Typeface;FFFI)V
    .locals 10
    move-object/from16 v0, p1
    move-object/from16 v1, p2
    move-object/from16 v2, p3
    move/from16 v3, p4
    move/from16 v4, p5
    move/from16 v5, p6
    move/from16 v6, p7
    iget-object v7, p0, {HB};->p:Landroid/graphics/Paint;
    sget-object v8, Landroid/graphics/Paint$Align;->CENTER:Landroid/graphics/Paint$Align;
    invoke-virtual {{v7, v8}}, Landroid/graphics/Paint;->setTextAlign(Landroid/graphics/Paint$Align;)V
    invoke-virtual {{v7, v2}}, Landroid/graphics/Paint;->setTypeface(Landroid/graphics/Typeface;)Landroid/graphics/Typeface;
    invoke-virtual {{v7, v5}}, Landroid/graphics/Paint;->setTextSize(F)V
    invoke-virtual {{v7, v6}}, Landroid/graphics/Paint;->setColor(I)V
    const v8, 0x3ecccccd
    mul-float v8, v5, v8
    add-float v8, v4, v8
    invoke-virtual {{v0, v1, v3, v8, v7}}, Landroid/graphics/Canvas;->drawText(Ljava/lang/String;FFLandroid/graphics/Paint;)V
    return-void
.end method

.method private final mergeLayoutText(Landroid/graphics/Canvas;Ljava/lang/String;Landroid/graphics/Typeface;IFFFF)V
    .locals 18
    move-object/from16 v0, p1
    move-object/from16 v1, p2
    move-object/from16 v2, p3
    move/from16 v3, p4
    move/from16 v4, p5
    move/from16 v5, p6
    move/from16 v6, p7
    move/from16 v7, p8
    move-object/from16 v8, p0
    move-object/from16 v9, v1
    move-object/from16 v10, v2
    move/from16 v11, v3
    float-to-int v12, v6
    move/from16 v13, v7
    const/high16 v14, 0x41200000
    const/high16 v15, 0x41900000
    const/16 v16, 0x6
    const v17, 0x3f9eb852
    invoke-direct/range {{v8 .. v17}}, {HB};->fitCenteredArabicLayout(Ljava/lang/String;Landroid/graphics/Typeface;IIFFFIF)Landroid/text/StaticLayout;
    move-result-object v9
    invoke-virtual {{v0}}, Landroid/graphics/Canvas;->save()I
    move-result v10
    invoke-virtual {{v9}}, Landroid/text/StaticLayout;->getWidth()I
    move-result v11
    int-to-float v11, v11
    sub-float v11, v6, v11
    const/high16 v12, 0x40000000
    div-float/2addr v11, v12
    add-float v11, v4, v11
    invoke-virtual {{v9}}, Landroid/text/StaticLayout;->getHeight()I
    move-result v12
    int-to-float v12, v12
    sub-float v12, v7, v12
    const/high16 v13, 0x40000000
    div-float/2addr v12, v13
    add-float v12, v5, v12
    invoke-virtual {{v0, v11, v12}}, Landroid/graphics/Canvas;->translate(FF)V
    invoke-virtual {{v9, v0}}, Landroid/text/StaticLayout;->draw(Landroid/graphics/Canvas;)V
    invoke-virtual {{v0}}, Landroid/graphics/Canvas;->restore()V
    return-void
.end method
"""

weather = f"""
.method private final drawMergeWeatherWidget(Landroid/graphics/Canvas;FF)V
    .locals 26
    move-object/from16 v0, p0
    move-object/from16 v1, p1
    move/from16 v2, p2
    move/from16 v3, p3
{prelude_amiri_sans()}    iget-object v6, v0, {HB};->itemId:Ljava/lang/String;
    invoke-static {{v5, v6, v0}}, {LG}MergeWeather;->ensure(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    invoke-static {{v5, v6}}, {LG}MergeWeather;->cacheObj(Landroid/content/Context;Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v7
    if-eqz v7, :merge_w_empty
    const-string v8, "temp"
    invoke-virtual {{v7, v8}}, Lorg/json/JSONObject;->has(Ljava/lang/String;)Z
    move-result v8
    if-eqz v8, :merge_w_empty
    const-string v8, "temp"
    move-object/from16 v15, v7
    move-object/from16 v16, v8
    const-wide/16 v17, 0x0
    invoke-virtual/range {{v15 .. v18}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v15
    double-to-int v8, v15
{sb_chain("v9", "v15", "v8", [('i', 'v8'), ('s', "°")])}    const-string v8, "code"
    const/4 v12, -0x1
    invoke-virtual {{v7, v8, v12}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v12
    invoke-static {{v12}}, {LG}MergeWeather;->describe(I)Ljava/lang/String;
    move-result-object v11
    const-string v8, "day"
    const-string v12, ""
    invoke-virtual {{v7, v8, v12}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v12
    invoke-virtual {{v12}}, Ljava/lang/String;->length()I
    move-result v8
    if-eqz v8, :merge_w_dayless
{sb_chain("v10", "v15", "v8", [('r', 'v12'), ('s', " "), ('r', 'v11')])}    goto :merge_w_linedone
    :merge_w_dayless
    move-object/from16 v10, v11
    :merge_w_linedone
    const-string v8, "city"
    const-string v11, ""
    invoke-virtual {{v7, v8, v11}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11
    const-string v8, "hi"
    move-object/from16 v15, v7
    move-object/from16 v16, v8
    const-wide/16 v17, 0x0
    invoke-virtual/range {{v15 .. v18}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v15
    double-to-int v8, v15
    const-string v12, "lo"
    move-object/from16 v15, v7
    move-object/from16 v16, v12
    const-wide/16 v17, 0x0
    invoke-virtual/range {{v15 .. v18}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v15
    double-to-int v12, v15
{sb_chain("v12", "v15", "v7", [('r', 'v11'), ('s', "  "), ('i', 'v8'), ('s', "° / "), ('i', 'v12'), ('s', "°")])}    iget v8, v0, {HB};->d:F
    const/high16 v17, 0x3f000000
    mul-float v17, v2, v17
    const v15, 0x3ecccccd
    mul-float v15, v3, v15
    const/high16 v16, 0x41f00000
    mul-float v16, v16, v8
{mtext("v9", "v14", "v17", "v15", "v16", "v4")}    const v15, 0x3f28f5c3
    mul-float v15, v3, v15
    const/high16 v16, 0x41800000
    mul-float v16, v16, v8
{mtext("v10", "v13", "v17", "v15", "v16", "v4")}    const v15, 0x3f57147b
    mul-float v15, v3, v15
    const/high16 v16, 0x41a00000
    mul-float v16, v16, v8
{mtext("v12", "v13", "v17", "v15", "v16", "v4")}    goto :merge_w_end
    :merge_w_empty
    iget v8, v0, {HB};->d:F
    const/high16 v17, 0x3f000000
    mul-float v17, v2, v17
    const-string v9, {esc("الطقس")}
    const v15, 0x3f28f5c3
    mul-float v15, v3, v15
    const/high16 v16, 0x41b00000
    mul-float v16, v16, v8
{mtext("v9", "v13", "v17", "v15", "v16", "v4")}    const-string v9, {esc("اضغط لتعيين المدينة")}
    const v15, 0x3f47ae14
    mul-float v15, v3, v15
    const/high16 v16, 0x41a00000
    mul-float v16, v16, v8
{mtext("v9", "v13", "v17", "v15", "v16", "v4")}    :merge_w_end
    return-void
.end method
"""

note = f"""
.method private final drawMergeNoteWidget(Landroid/graphics/Canvas;FF)V
    .locals 27
    move-object/from16 v0, p0
    move-object/from16 v1, p1
    move/from16 v2, p2
    move/from16 v3, p3
    invoke-direct {{v0}}, {HB};->getEffectiveInk()I
    move-result v4
    invoke-virtual {{v0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v5
    sget-object v12, {LG}HomeWidgetsContent;->INSTANCE:{LG}HomeWidgetsContent;
    invoke-virtual {{v12, v5}}, {LG}HomeWidgetsContent;->amiriFont(Landroid/content/Context;)Landroid/graphics/Typeface;
    move-result-object v6
    iget-object v7, v0, {HB};->itemId:Ljava/lang/String;
    invoke-static {{v5, v7}}, {LG}MergeNote;->text(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v8
    invoke-virtual {{v8}}, Ljava/lang/String;->length()I
    move-result v9
    if-eqz v9, :merge_n_empty
    iget v9, v0, {HB};->d:F
    const/high16 v10, 0x41800000
    mul-float v9, v10, v9
    const/high16 v10, 0x40000000
    mul-float v10, v9, v10
    sub-float v25, v2, v10
    sub-float v26, v3, v10
    move-object/from16 v18, v0
    move-object/from16 v19, v1
    move-object/from16 v20, v8
    move-object/from16 v21, v6
    move/from16 v22, v4
    move/from16 v23, v9
    move/from16 v24, v9
    invoke-direct/range {{v18 .. v26}}, {HB};->mergeLayoutText(Landroid/graphics/Canvas;Ljava/lang/String;Landroid/graphics/Typeface;IFFFF)V
    goto :merge_n_end
    :merge_n_empty
    iget v8, v0, {HB};->d:F
    const/high16 v17, 0x3f000000
    mul-float v17, v2, v17
    const-string v9, {esc("ملاحظة")}
    const v15, 0x3f0a3d71
    mul-float v15, v3, v15
    const/high16 v16, 0x41a00000
    mul-float v16, v16, v8
    # mergeText uses v18..v25 block but tf here is v6; mtext() expects this in v0 - ok
{mtext("v9", "v6", "v17", "v15", "v16", "v4")}    const-string v9, {esc("اضغط للكتابة")}
    const v15, 0x3f28f5c3
    mul-float v15, v3, v15
    const/high16 v16, 0x41a00000
    mul-float v16, v16, v8
{mtext("v9", "v6", "v17", "v15", "v16", "v4")}    :merge_n_end
    return-void
.end method
"""

compass = f"""
.method private final drawMergeCompassWidget(Landroid/graphics/Canvas;FF)V
    .locals 26
    move-object/from16 v0, p0
    move-object/from16 v1, p1
    move/from16 v2, p2
    move/from16 v3, p3
    invoke-direct {{v0}}, {HB};->getEffectiveInk()I
    move-result v4
    invoke-virtual {{v0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v5
    sget-object v12, {LG}HomeWidgetsContent;->INSTANCE:{LG}HomeWidgetsContent;
    invoke-virtual {{v12, v5}}, {LG}HomeWidgetsContent;->amiriFont(Landroid/content/Context;)Landroid/graphics/Typeface;
    move-result-object v6
    invoke-static {{v5}}, {LG}MergeCompass;->register(Landroid/content/Context;)V
    sget v8, {LG}MergeCompass;->azimuthDeg:F
    invoke-virtual {{v0}}, Landroid/view/View;->isAttachedToWindow()Z
    move-result v9
    if-eqz v9, :merge_c_nopost
    const-wide/16 v15, 0x96
    invoke-virtual {{v0, v15}}, Landroid/view/View;->postInvalidateDelayed(J)Z
    move-result v9
    :merge_c_nopost
    const/high16 v12, 0x3f000000
    mul-float v9, v2, v12
    mul-float v10, v3, v12
    invoke-static {{v2, v3}}, Ljava/lang/Math;->min(FF)F
    move-result v7
    mul-float v7, v7, v12
    iget v12, v0, {HB};->d:F
    const/high16 v15, 0x41b00000
    mul-float v15, v15, v12
    sub-float v7, v7, v15
    iget-object v11, v0, {HB};->p:Landroid/graphics/Paint;
    sget-object v13, Landroid/graphics/Paint$Style;->STROKE:Landroid/graphics/Paint$Style;
    invoke-virtual {{v11, v13}}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V
    const/high16 v13, 0x40000000
    mul-float v13, v13, v12
    invoke-virtual {{v11, v13}}, Landroid/graphics/Paint;->setStrokeWidth(F)V
    invoke-virtual {{v11, v4}}, Landroid/graphics/Paint;->setColor(I)V
    invoke-virtual {{v1, v9, v10, v7, v11}}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    const v15, 0x3f4ccccd
    mul-float v15, v7, v15
    const/high16 v12, 0x41a00000
    iget v13, v0, {HB};->d:F
    mul-float v12, v12, v13
    const-string v16, {esc("شمال")}
    sub-float v17, v10, v15
{mtext("v16", "v6", "v9", "v17", "v12", "v4")}    const-string v16, {esc("جنوب")}
    add-float v17, v10, v15
{mtext("v16", "v6", "v9", "v17", "v12", "v4")}    const-string v16, {esc("شرق")}
    add-float v17, v9, v15
{mtext("v16", "v6", "v17", "v10", "v12", "v4")}    const-string v16, {esc("غرب")}
    sub-float v17, v9, v15
{mtext("v16", "v6", "v17", "v10", "v12", "v4")}    const v14, 0x3c8efa35
    mul-float v14, v8, v14
    float-to-double v15, v14
    invoke-static/range {{v15 .. v16}}, Ljava/lang/Math;->sin(D)D
    move-result-wide v15
    double-to-float v13, v15
    float-to-double v15, v14
    invoke-static/range {{v15 .. v16}}, Ljava/lang/Math;->cos(D)D
    move-result-wide v15
    double-to-float v14, v15
    const v12, 0x3f57ae14
    mul-float v12, v7, v12
    mul-float v15, v12, v13
    add-float v15, v9, v15
    mul-float v16, v12, v14
    sub-float v16, v10, v16
    iget v13, v0, {HB};->d:F
    const/high16 v12, 0x40400000
    mul-float v12, v12, v13
    invoke-virtual {{v11, v12}}, Landroid/graphics/Paint;->setStrokeWidth(F)V
    const v12, -0xb8d4a
    invoke-direct {{v0, v12}}, {HB};->accentOf(I)I
    move-result v12
    invoke-virtual {{v11, v12}}, Landroid/graphics/Paint;->setColor(I)V
    move-object/from16 v18, v1
    move/from16 v19, v9
    move/from16 v20, v10
    move/from16 v21, v15
    move/from16 v22, v16
    move-object/from16 v23, v11
    invoke-virtual/range {{v18 .. v23}}, Landroid/graphics/Canvas;->drawLine(FFFFLandroid/graphics/Paint;)V
    const v12, 0x3e99999a
    mul-float v12, v7, v12
    mul-float v15, v12, v13
    sub-float v15, v9, v15
    mul-float v16, v12, v14
    add-float v16, v10, v16
    move-object/from16 v18, v1
    move/from16 v19, v9
    move/from16 v20, v10
    move/from16 v21, v15
    move/from16 v22, v16
    move-object/from16 v23, v11
    invoke-virtual/range {{v18 .. v23}}, Landroid/graphics/Canvas;->drawLine(FFFFLandroid/graphics/Paint;)V
    sget-object v13, Landroid/graphics/Paint$Style;->FILL:Landroid/graphics/Paint$Style;
    invoke-virtual {{v11, v13}}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V
    const v12, 0x40600000
    iget v13, v0, {HB};->d:F
    mul-float v12, v12, v13
    invoke-virtual {{v1, v9, v10, v12, v11}}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    invoke-static {{v8}}, Ljava/lang/Math;->round(F)I
    move-result v12
{sb_chain("v15", "v14", "v13", [('i', 'v12'), ('s', "°")])}    const v17, 0x3f19999a
    mul-float v17, v7, v17
    add-float v17, v10, v17
    const/high16 v12, 0x41400000
    iget v13, v0, {HB};->d:F
    mul-float v12, v12, v13
{mtext("v15", "v6", "v9", "v17", "v12", "v4")}    return-void
.end method
"""

digital = f"""
.method private final drawMergeDigitalWidget(Landroid/graphics/Canvas;FF)V
    .locals 26
    move-object/from16 v0, p0
    move-object/from16 v1, p1
    move/from16 v2, p2
    move/from16 v3, p3
{prelude_amiri_sans()}    invoke-virtual {{v0}}, Landroid/view/View;->isAttachedToWindow()Z
    move-result v7
    if-eqz v7, :merge_d_nopost
    const-wide/16 v15, 0x3e8
    invoke-virtual {{v0, v15}}, Landroid/view/View;->postInvalidateDelayed(J)Z
    move-result v7
    :merge_d_nopost
    invoke-static {{}}, Ljava/util/Calendar;->getInstance()Ljava/util/Calendar;
    move-result-object v7
    const/16 v8, 0xb
    invoke-virtual {{v7, v8}}, Ljava/util/Calendar;->get(I)I
    move-result v8
    const/16 v9, 0xc
    invoke-virtual {{v7, v9}}, Ljava/util/Calendar;->get(I)I
    move-result v9
    const/16 v10, 0xd
    invoke-virtual {{v7, v10}}, Ljava/util/Calendar;->get(I)I
    move-result v10
    invoke-direct {{v0, v8}}, {HB};->mergePad2(I)Ljava/lang/String;
    move-result-object v11
    invoke-direct {{v0, v9}}, {HB};->mergePad2(I)Ljava/lang/String;
    move-result-object v12
    invoke-direct {{v0, v10}}, {HB};->mergePad2(I)Ljava/lang/String;
    move-result-object v13
    const-string v15, ":"
    invoke-virtual {{v11, v15}}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11
    invoke-virtual {{v11, v12}}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11
    invoke-virtual {{v11, v15}}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11
    invoke-virtual {{v11, v13}}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11
    const/4 v9, 0x7
    invoke-virtual {{v7, v9}}, Ljava/util/Calendar;->get(I)I
    move-result v9
    packed-switch v9, :merge_dow_data
    const-string v12, ""
    goto :merge_dow_done
    :merge_dow_1
    const-string v12, {esc("الأحد")}
    goto :merge_dow_done
    :merge_dow_2
    const-string v12, {esc("الاثنين")}
    goto :merge_dow_done
    :merge_dow_3
    const-string v12, {esc("الثلاثاء")}
    goto :merge_dow_done
    :merge_dow_4
    const-string v12, {esc("الأربعاء")}
    goto :merge_dow_done
    :merge_dow_5
    const-string v12, {esc("الخميس")}
    goto :merge_dow_done
    :merge_dow_6
    const-string v12, {esc("الجمعة")}
    goto :merge_dow_done
    :merge_dow_7
    const-string v12, {esc("السبت")}
    :merge_dow_done
    const/4 v9, 0x5
    invoke-virtual {{v7, v9}}, Ljava/util/Calendar;->get(I)I
    move-result v13
    const/4 v9, 0x2
    invoke-virtual {{v7, v9}}, Ljava/util/Calendar;->get(I)I
    move-result v15
    const/4 v9, 0x1
    add-int/2addr v15, v9
    const/4 v9, 0x1
    invoke-virtual {{v7, v9}}, Ljava/util/Calendar;->get(I)I
    move-result v10
{sb_chain("v12", "v8", "v9", [('r', 'v12'), ('s', " "), ('i', 'v13'), ('s', "/"), ('i', 'v15'), ('s', "/"), ('i', 'v10')])}    iget v8, v0, {HB};->d:F
    const/high16 v17, 0x3f000000
    mul-float v17, v2, v17
    const v15, 0x3f570a3d
    mul-float v15, v3, v15
    const/high16 v16, 0x42000000
    mul-float v16, v16, v8
{mtext("v11", "v14", "v17", "v15", "v16", "v4")}    const v15, 0x3f3eb852
    mul-float v15, v3, v15
    const/high16 v16, 0x41700000
    mul-float v16, v16, v8
{mtext("v12", "v13", "v17", "v15", "v16", "v4")}    const-string v12, {esc("ساعة رقمية")}
    const v15, 0x3f61f275
    mul-float v15, v3, v15
    const/high16 v16, 0x41300000
    mul-float v16, v16, v8
{mtext("v12", "v13", "v17", "v15", "v16", "v4")}    return-void
    :merge_dow_data
    .packed-switch 0x1
        :merge_dow_1
        :merge_dow_2
        :merge_dow_3
        :merge_dow_4
        :merge_dow_5
        :merge_dow_6
        :merge_dow_7
    .end packed-switch
.end method
"""

detach = f"""
.method protected onDetachedFromWindow()V
    .locals 3
    invoke-super {{p0}}, Landroid/view/View;->onDetachedFromWindow()V
    iget-object v0, p0, {HB};->kind:Ljava/lang/String;
    const-string v1, "compass"
    invoke-virtual {{v0, v1}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :merge_det_done
    invoke-virtual/range {{p0 .. p0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v0
    invoke-static {{v0}}, {LG}MergeCompass;->unregister(Landroid/content/Context;)V
    :merge_det_done
    return-void
.end method
"""

# ---------- append methods ----------
if not s.endswith("\n"):
    s += "\n"
s += helpers + weather + note + compass + digital + detach

# ---------- onDraw dispatch ----------
i0 = s.index(".method protected onDraw(Landroid/graphics/Canvas;)V")
i1 = s.index("\n.method ", i0 + 1)
seg = s[i0:i1]
anchor = "    :cond_0\n"
assert seg.count(anchor) == 1, f"cond_0 count={seg.count(anchor)}"

def dispatch_case(kind, meth, label):
    return f"""    iget-object v0, v9, {HB};->kind:Ljava/lang/String;
    const-string v1, "{kind}"
    invoke-virtual {{v0, v1}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, {label}
"""

block = ""
block += dispatch_case("weather", "drawMergeWeatherWidget", ":merge_dw_weather")
block += dispatch_case("compass", "drawMergeCompassWidget", ":merge_dw_compass")
block += dispatch_case("note", "drawMergeNoteWidget", ":merge_dw_note")
block += dispatch_case("digiclock", "drawMergeDigitalWidget", ":merge_dw_digi")
block += "    goto :merge_orig_dispatch\n"
for meth, label in [("drawMergeWeatherWidget", ":merge_dw_weather"),
                    ("drawMergeCompassWidget", ":merge_dw_compass"),
                    ("drawMergeNoteWidget", ":merge_dw_note"),
                    ("drawMergeDigitalWidget", ":merge_dw_digi")]:
    block += f"""    {label}
    invoke-direct {{v9, v10, v13, v14}}, {HB};->{meth}(Landroid/graphics/Canvas;FF)V
    goto/16 :goto_9
"""
block += "    :merge_orig_dispatch\n"
seg = seg.replace(anchor, anchor + block)
s = s[:i0] + seg + s[i1:]
open(path, 'w', encoding='utf-8').write(s)
print("g8 done")
