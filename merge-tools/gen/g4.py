import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class

LG = "Lcom/oclock/liquidglass/"

weather = f"""
.class public final {LG}MergeWeather;
.super Ljava/lang/Object;

.field private static executor:Ljava/util/concurrent/ExecutorService;
.field private static fetching:Ljava/util/Set;

.method static constructor <clinit>()V
    .locals 1
    new-instance v0, Ljava/util/HashSet;
    invoke-direct {{v0}}, Ljava/util/HashSet;-><init>()V
    invoke-static {{v0}}, Ljava/util/Collections;->synchronizedSet(Ljava/util/Set;)Ljava/util/Set;
    move-result-object v0
    sput-object v0, {LG}MergeWeather;->fetching:Ljava/util/Set;
    return-void
.end method

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static declared-synchronized executor()Ljava/util/concurrent/ExecutorService;
    .locals 2
    sget-object v0, {LG}MergeWeather;->executor:Ljava/util/concurrent/ExecutorService;
    if-eqz v0, :merge_create
    return-object v0
    :merge_create
    invoke-static {{}}, Ljava/util/concurrent/Executors;->newSingleThreadExecutor()Ljava/util/concurrent/ExecutorService;
    move-result-object v0
    sput-object v0, {LG}MergeWeather;->executor:Ljava/util/concurrent/ExecutorService;
    return-object v0
.end method

.method public static prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    .locals 3
    const-string v0, "glass_home_widgets_v1"
    const/4 v1, 0x0
    invoke-virtual {{p0, v0, v1}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    return-object v0
.end method

.method public static cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    .locals 5
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "wx_city_"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1, p1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    const-string v2, ""
    invoke-interface {{v0, v1, v2}}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    :merge_try_end
    return-object v0
    :merge_catch
    move-exception v0
    const-string v0, ""
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static hasCoords(Landroid/content/Context;Ljava/lang/String;)Z
    .locals 4
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "wx_lat_"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1, p1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    invoke-interface {{v0, v1}}, Landroid/content/SharedPreferences;->contains(Ljava/lang/String;)Z
    move-result v0
    :merge_try_end
    return v0
    :merge_catch
    move-exception v0
    const/4 v0, 0x0
    return v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static cacheObj(Landroid/content/Context;Ljava/lang/String;)Lorg/json/JSONObject;
    .locals 5
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "wx_cache_"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1, p1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    const/4 v2, 0x0
    invoke-interface {{v0, v1, v2}}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    if-eqz v1, :merge_null
    new-instance v0, Lorg/json/JSONObject;
    invoke-direct {{v0, v1}}, Lorg/json/JSONObject;-><init>(Ljava/lang/String;)V
    :merge_try_end
    return-object v0
    :merge_catch
    move-exception v0
    :merge_null
    const/4 v0, 0x0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static httpGetJson(Ljava/lang/String;)Lorg/json/JSONObject;
    .locals 9
    const/4 v1, 0x0
    :merge_try_start
    new-instance v2, Ljava/net/URL;
    invoke-direct {{v2, p0}}, Ljava/net/URL;-><init>(Ljava/lang/String;)V
    invoke-virtual {{v2}}, Ljava/net/URL;->openConnection()Ljava/net/URLConnection;
    move-result-object v2
    check-cast v2, Ljava/net/HttpURLConnection;
    move-object v1, v2
    const/16 v2, 0x2710
    invoke-virtual {{v1, v2}}, Ljava/net/HttpURLConnection;->setConnectTimeout(I)V
    const/16 v2, 0x2710
    invoke-virtual {{v1, v2}}, Ljava/net/HttpURLConnection;->setReadTimeout(I)V
    const-string v2, "User-Agent"
    const-string v3, "OClockLauncher/1.0"
    invoke-virtual {{v1, v2, v3}}, Ljava/net/URLConnection;->setRequestProperty(Ljava/lang/String;Ljava/lang/String;)V
    invoke-virtual {{v1}}, Ljava/net/HttpURLConnection;->getResponseCode()I
    move-result v2
    const/16 v3, 0xc8
    if-ne v2, v3, :merge_bad
    invoke-virtual {{v1}}, Ljava/net/HttpURLConnection;->getInputStream()Ljava/io/InputStream;
    move-result-object v2
    new-instance v3, Ljava/io/ByteArrayOutputStream;
    invoke-direct {{v3}}, Ljava/io/ByteArrayOutputStream;-><init>()V
    const/16 v4, 0x1000
    new-array v4, v4, [B
    const/4 v5, 0x0
    :merge_read_loop
    invoke-virtual {{v2, v4}}, Ljava/io/InputStream;->read([B)I
    move-result v6
    if-lez v6, :merge_read_done
    const/4 v7, 0x0
    invoke-virtual {{v3, v4, v7, v6}}, Ljava/io/ByteArrayOutputStream;->write([BII)V
    add-int/2addr v5, v6
    const v6, 0x80000
    if-gt v5, v6, :merge_read_done
    goto :merge_read_loop
    :merge_read_done
    invoke-virtual {{v3}}, Ljava/io/ByteArrayOutputStream;->toByteArray()[B
    move-result-object v3
    const-string v4, "UTF-8"
    new-instance v5, Ljava/lang/String;
    invoke-direct {{v5, v3, v4}}, Ljava/lang/String;-><init>([BLjava/lang/String;)V
    invoke-virtual {{v1}}, Ljava/net/HttpURLConnection;->disconnect()V
    new-instance v0, Lorg/json/JSONObject;
    invoke-direct {{v0, v5}}, Lorg/json/JSONObject;-><init>(Ljava/lang/String;)V
    :merge_try_end
    return-object v0
    goto :merge_cleanup
    :merge_bad
    goto :merge_cleanup
    :merge_catch
    move-exception v0
    :merge_cleanup
    if-eqz v1, :merge_null
    invoke-virtual {{v1}}, Ljava/net/HttpURLConnection;->disconnect()V
    :merge_null
    const/4 v0, 0x0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static ensure(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    .locals 8
    invoke-static {{p0, p1}}, {LG}MergeWeather;->cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/String;->length()I
    move-result v0
    if-eqz v0, :merge_done
    sget-object v0, {LG}MergeWeather;->fetching:Ljava/util/Set;
    invoke-interface {{v0, p1}}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :merge_done
    invoke-static {{p0, p1}}, {LG}MergeWeather;->hasCoords(Landroid/content/Context;Ljava/lang/String;)Z
    move-result v0
    if-eqz v0, :merge_geo
    invoke-static {{p0, p1}}, {LG}MergeWeather;->cacheObj(Landroid/content/Context;Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v0
    if-eqz v0, :merge_fetch
    const-string v1, "ts"
    const-wide/16 v2, 0x0
    invoke-virtual {{v0, v1, v2, v3}}, Lorg/json/JSONObject;->optLong(Ljava/lang/String;J)J
    move-result-wide v0
    invoke-static {{}}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v2
    sub-long v0, v2, v0
    const-wide/32 v2, 0x36ee80
    cmp-long v0, v0, v2
    if-lez v0, :merge_done
    :merge_fetch
    invoke-static {{p0, p1, p2}}, {LG}MergeWeather;->forceRefresh(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    :merge_done
    return-void
    :merge_geo
    invoke-static {{p0, p1, p2}}, {LG}MergeWeather;->forceRefresh(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    return-void
.end method

.method public static forceRefresh(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    .locals 5
    sget-object v0, {LG}MergeWeather;->fetching:Ljava/util/Set;
    invoke-interface {{v0, p1}}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :merge_done
    invoke-static {{p0, p1}}, {LG}MergeWeather;->hasCoords(Landroid/content/Context;Ljava/lang/String;)Z
    move-result v0
    const/4 v1, 0x0
    if-nez v0, :merge_mode1
    const/4 v1, 0x1
    :merge_mode1
    sget-object v0, {LG}MergeWeather;->fetching:Ljava/util/Set;
    invoke-interface {{v0, p1}}, Ljava/util/Set;->add(Ljava/lang/Object;)Z
    move-result v0
    invoke-static {{}}, {LG}MergeWeather;->executor()Ljava/util/concurrent/ExecutorService;
    move-result-object v0
    new-instance v2, {LG}MergeWeather$FetchRun;
    invoke-virtual {{p0}}, Landroid/content/Context;->getApplicationContext()Landroid/content/Context;
    move-result-object v3
    if-eqz v3, :merge_skipctx
    move-object p0, v3
    :merge_skipctx
    invoke-direct {{v2, p0, p1, p2, v1}}, {LG}MergeWeather$FetchRun;-><init>(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;I)V
    invoke-interface {{v0, v2}}, Ljava/util/concurrent/ExecutorService;->execute(Ljava/lang/Runnable;)V
    :merge_done
    return-void
.end method

.method public static describe(I)Ljava/lang/String;
    .locals 2
    const/4 v0, 0x0
    if-ne p0, v0, :d1
    const-string v0, {esc("صافٍ")}
    return-object v0
    :d1
    const/4 v0, 0x1
    if-ne p0, v0, :d2
    const-string v0, {esc("صافٍ غالباً")}
    return-object v0
    :d2
    const/4 v0, 0x2
    if-ne p0, v0, :d3
    const-string v0, {esc("غائم جزئياً")}
    return-object v0
    :d3
    const/4 v0, 0x3
    if-ne p0, v0, :d45
    const-string v0, {esc("غائم كلياً")}
    return-object v0
    :d45
    const/16 v0, 0x2d
    if-ne p0, v0, :d48
    const-string v0, {esc("ضباب")}
    return-object v0
    :d48
    const/16 v0, 0x30
    if-ne p0, v0, :d51
    const-string v0, {esc("ضباب متجمّد")}
    return-object v0
    :d51
    const/16 v0, 0x33
    if-ne p0, v0, :d53
    const-string v0, {esc("رذاذ خفيف")}
    return-object v0
    :d53
    const/16 v0, 0x35
    if-ne p0, v0, :d55
    const-string v0, {esc("رذاذ")}
    return-object v0
    :d55
    const/16 v0, 0x37
    if-ne p0, v0, :d56
    const-string v0, {esc("رذاذ غزير")}
    return-object v0
    :d56
    const/16 v0, 0x38
    if-ne p0, v0, :d57
    const-string v0, {esc("رذاذ متجمّد")}
    return-object v0
    :d57
    const/16 v0, 0x39
    if-ne p0, v0, :d61
    const-string v0, {esc("رذاذ متجمّد")}
    return-object v0
    :d61
    const/16 v0, 0x3d
    if-ne p0, v0, :d63
    const-string v0, {esc("مطر خفيف")}
    return-object v0
    :d63
    const/16 v0, 0x3f
    if-ne p0, v0, :d65
    const-string v0, {esc("مطر")}
    return-object v0
    :d65
    const/16 v0, 0x41
    if-ne p0, v0, :d80
    const-string v0, {esc("مطر غزير")}
    return-object v0
    :d80
    const/16 v0, 0x50
    if-ne p0, v0, :d81
    const-string v0, {esc("زخات مطر خفيفة")}
    return-object v0
    :d81
    const/16 v0, 0x51
    if-ne p0, v0, :d82
    const-string v0, {esc("زخات مطر")}
    return-object v0
    :d82
    const/16 v0, 0x52
    if-ne p0, v0, :d71
    const-string v0, {esc("زخات مطر غزيرة")}
    return-object v0
    :d71
    const/16 v0, 0x47
    if-ne p0, v0, :d73
    const-string v0, {esc("ثلج خفيف")}
    return-object v0
    :d73
    const/16 v0, 0x49
    if-ne p0, v0, :d75
    const-string v0, {esc("ثلج")}
    return-object v0
    :d75
    const/16 v0, 0x4b
    if-ne p0, v0, :d77
    const-string v0, {esc("ثلوج غزيرة")}
    return-object v0
    :d77
    const/16 v0, 0x4d
    if-ne p0, v0, :d85
    const-string v0, {esc("حبيبات ثلجية")}
    return-object v0
    :d85
    const/16 v0, 0x55
    if-ne p0, v0, :d86
    const-string v0, {esc("زخات ثلج خفيفة")}
    return-object v0
    :d86
    const/16 v0, 0x56
    if-ne p0, v0, :d95
    const-string v0, {esc("زخات ثلج")}
    return-object v0
    :d95
    const/16 v0, 0x5f
    if-ne p0, v0, :d66
    const-string v0, {esc("عاصفة رعدية")}
    return-object v0
    :d66
    const/16 v0, 0x42
    if-ne p0, v0, :d67
    const-string v0, {esc("مطر متجمّد خفيف")}
    return-object v0
    :d67
    const/16 v0, 0x43
    if-ne p0, v0, :d99
    const-string v0, {esc("مطر متجمّد")}
    return-object v0
    :d99
    const/16 v0, 0x60
    if-ne p0, v0, :ddef
    const-string v0, {esc("رعد وبَرَد")}
    return-object v0
    :ddef
    const/16 v0, 0x63
    if-ne p0, v0, :dunk
    const-string v0, {esc("رعد وبَرَد")}
    return-object v0
    :dunk
    const-string v0, "—"
    return-object v0
.end method

.method public static onTap(Landroid/app/Activity;Ljava/lang/String;Landroid/view/View;)V
    .locals 13
    new-instance v0, Landroid/widget/EditText;
    invoke-direct {{v0, p0}}, Landroid/widget/EditText;-><init>(Landroid/content/Context;)V
    const-string v1, {esc("اسم المدينة (مثال: بغداد)")}
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setHint(Ljava/lang/CharSequence;)V
    invoke-static {{p0, p1}}, {LG}MergeWeather;->cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setText(Ljava/lang/CharSequence;)V
    new-instance v1, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v1, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v2, {esc("طقس المدينة")}
    invoke-virtual {{v1, v2}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    const-string v2, {esc("يتحدث الطقس تلقائياً كل ساعة طالما الويدجت ظاهر. بلا موقع وبلا مفتاح API.")}
    invoke-virtual {{v1, v2}}, Landroid/app/AlertDialog$Builder;->setMessage(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    invoke-virtual {{v1, v0}}, Landroid/app/AlertDialog$Builder;->setView(Landroid/view/View;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    new-instance v2, {LG}MergeWeather$CityClick;
    move-object v3, p0
    move-object v4, p1
    move-object v5, v0
    move-object v6, p2
    const/4 v7, 0x0
    invoke-direct/range {{v2 .. v7}}, {LG}MergeWeather$CityClick;-><init>(Landroid/content/Context;Ljava/lang/String;Landroid/widget/EditText;Landroid/view/View;I)V
    const-string v3, {esc("حفظ المدينة")}
    invoke-virtual {{v1, v3, v2}}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    new-instance v2, {LG}MergeWeather$CityClick;
    move-object v3, p0
    move-object v4, p1
    move-object v5, v0
    move-object v6, p2
    const/4 v7, 0x1
    invoke-direct/range {{v2 .. v7}}, {LG}MergeWeather$CityClick;-><init>(Landroid/content/Context;Ljava/lang/String;Landroid/widget/EditText;Landroid/view/View;I)V
    const-string v3, {esc("تحديث الآن")}
    invoke-virtual {{v1, v3, v2}}, Landroid/app/AlertDialog$Builder;->setNeutralButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    const-string v2, {esc("إلغاء")}
    const/4 v3, 0x0
    invoke-virtual {{v1, v2, v3}}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    invoke-virtual {{v1}}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;
    move-result-object v1
    return-void
.end method
"""
write_class("MergeWeather", weather)

fetch_run = f"""
.class public final {LG}MergeWeather$FetchRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final ctx:Landroid/content/Context;
.field private final itemId:Ljava/lang/String;
.field private final mode:I
.field private final view:Landroid/view/View;

.method public constructor <init>(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;I)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeWeather$FetchRun;->ctx:Landroid/content/Context;
    iput-object p2, p0, {LG}MergeWeather$FetchRun;->itemId:Ljava/lang/String;
    iput-object p3, p0, {LG}MergeWeather$FetchRun;->view:Landroid/view/View;
    iput p4, p0, {LG}MergeWeather$FetchRun;->mode:I
    return-void
.end method

.method public run()V
    .locals 22
    :merge_try_start
    iget-object v0, p0, {LG}MergeWeather$FetchRun;->ctx:Landroid/content/Context;
    iget-object v1, p0, {LG}MergeWeather$FetchRun;->itemId:Ljava/lang/String;
    iget v2, p0, {LG}MergeWeather$FetchRun;->mode:I
    if-eqz v2, :merge_have_coords
    # ---- geocode by city name ----
    invoke-static {{v0, v1}}, {LG}MergeWeather;->cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/String;->length()I
    move-result v4
    if-eqz v4, :merge_finish
    new-instance v4, Ljava/lang/StringBuilder;
    invoke-direct {{v4}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v5, "https://geocoding-api.open-meteo.com/v1/search?name="
    invoke-virtual {{v4, v5}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    const-string v5, "UTF-8"
    invoke-static {{v3, v5}}, Ljava/net/URLEncoder;->encode(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v3
    invoke-virtual {{v4, v3}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    const-string v3, "&count=1&language=ar"
    invoke-virtual {{v4, v3}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    invoke-virtual {{v4}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v4
    invoke-static {{v4}}, {LG}MergeWeather;->httpGetJson(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v3
    if-eqz v3, :merge_finish
    const-string v4, "results"
    invoke-virtual {{v3, v4}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v3
    if-eqz v3, :merge_finish
    invoke-virtual {{v3}}, Lorg/json/JSONArray;->length()I
    move-result v4
    if-eqz v4, :merge_finish
    const/4 v4, 0x0
    invoke-virtual {{v3, v4}}, Lorg/json/JSONArray;->optJSONObject(I)Lorg/json/JSONObject;
    move-result-object v3
    if-eqz v3, :merge_finish
    const-string v4, "latitude"
    const-wide/16 v5, 0x0
    invoke-virtual {{v3, v4, v5, v6}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v5
    const-string v4, "longitude"
    const-wide/16 v7, 0x0
    invoke-virtual {{v3, v4, v7, v8}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v7
    const-string v4, "name"
    const-string v9, ""
    invoke-virtual {{v3, v4, v9}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v9
    const-string v4, "country"
    const-string v10, ""
    invoke-virtual {{v3, v4, v10}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v10
    invoke-virtual {{v10}}, Ljava/lang/String;->length()I
    move-result v4
    if-eqz v4, :merge_save_geo
    new-instance v4, Ljava/lang/StringBuilder;
    invoke-direct {{v4}}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {{v4, v9}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    const-string v11, ", "
    invoke-virtual {{v9, v11}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual {{v9, v10}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual {{v9}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    goto :merge_save_geo_name
    :merge_save_geo
    move-object v9, v9
    :merge_save_geo_name
    invoke-static {{v0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v2
    invoke-interface {{v2}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_city_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    invoke-interface {{v2, v3, v9}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_lat_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    double-to-float v4, v5
    invoke-interface {{v2, v3, v4}}, Landroid/content/SharedPreferences$Editor;->putFloat(Ljava/lang/String;F)Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_lon_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    double-to-float v4, v7
    invoke-interface {{v2, v3, v4}}, Landroid/content/SharedPreferences$Editor;->putFloat(Ljava/lang/String;F)Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_cache_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    invoke-interface {{v2, v3}}, Landroid/content/SharedPreferences$Editor;->remove(Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    invoke-interface {{v2}}, Landroid/content/SharedPreferences$Editor;->apply()V
    goto :merge_have_coords
    :merge_have_coords
    # ---- read coords from prefs (float) -> double ----
    invoke-static {{v0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_lat_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    const/4 v4, 0x0
    invoke-interface {{v2, v3, v4}}, Landroid/content/SharedPreferences;->getFloat(Ljava/lang/String;F)F
    move-result v3
    float-to-double v5, v3
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_lon_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    const/4 v4, 0x0
    invoke-interface {{v2, v3, v4}}, Landroid/content/SharedPreferences;->getFloat(Ljava/lang/String;F)F
    move-result v3
    float-to-double v7, v3
    # ---- forecast ----
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "https://api.open-meteo.com/v1/forecast?latitude="
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-static {{v5}}, Ljava/lang/String;->valueOf(D)Ljava/lang/String;
    move-result-object v4
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    const-string v4, "&longitude="
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-static {{v7}}, Ljava/lang/String;->valueOf(D)Ljava/lang/String;
    move-result-object v4
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    const-string v4, "&current_weather=true&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    invoke-static {{v3}}, {LG}MergeWeather;->httpGetJson(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v3
    if-eqz v3, :merge_finish
    const-string v4, "current_weather"
    invoke-virtual {{v3, v4}}, Lorg/json/JSONObject;->optJSONObject(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v4
    if-eqz v4, :merge_finish
    const-string v9, "temperature"
    const-wide/16 v10, 0x0
    invoke-virtual {{v4, v9, v10, v11}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v9
    const-string v11, "weathercode"
    const/4 v12, 0x0
    invoke-virtual {{v4, v11, v12}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v11
    const-string v12, "is_day"
    const/4 v13, 0x1
    invoke-virtual {{v4, v12, v13}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v12
    const-string v13, "daily"
    invoke-virtual {{v3, v13}}, Lorg/json/JSONObject;->optJSONObject(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v13
    const-wide v14, 0x7ff8000000000000
    const-wide v16, 0x7ff8000000000000
    if-eqz v13, :merge_build_cache
    const-string v4, "temperature_2m_max"
    invoke-virtual {{v13, v4}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v4
    if-eqz v4, :merge_check_min
    invoke-virtual {{v4}}, Lorg/json/JSONArray;->length()I
    move-result v18
    if-eqz v18, :merge_check_min
    const/4 v18, 0x0
    const-wide/16 v19, 0x0
    invoke-virtual {{v4, v18, v19, v20}}, Lorg/json/JSONArray;->optDouble(ID)D
    move-result-wide v14
    :merge_check_min
    const-string v4, "temperature_2m_min"
    invoke-virtual {{v13, v4}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v4
    if-eqz v4, :merge_build_cache
    invoke-virtual {{v4}}, Lorg/json/JSONArray;->length()I
    move-result v18
    if-eqz v18, :merge_build_cache
    const/4 v18, 0x0
    const-wide/16 v19, 0x0
    invoke-virtual {{v4, v18, v19, v20}}, Lorg/json/JSONArray;->optDouble(ID)D
    move-result-wide v16
    :merge_build_cache
    new-instance v13, Lorg/json/JSONObject;
    invoke-direct {{v13}}, Lorg/json/JSONObject;-><init>()V
    const-string v4, "temp"
    invoke-virtual {{v13, v4, v9, v10}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "code"
    invoke-virtual {{v13, v4, v11}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "day"
    const/4 v18, 0x1
    if-ne v12, v18, :merge_day_false
    const/4 v18, 0x1
    goto :merge_day_put
    :merge_day_false
    const/4 v18, 0x0
    :merge_day_put
    invoke-virtual {{v13, v4, v18}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Z)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "hi"
    invoke-virtual {{v13, v4, v14, v15}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "lo"
    invoke-virtual {{v13, v4, v16, v17}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "ts"
    invoke-static {{}}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v18
    invoke-virtual {{v13, v4, v18, v19}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v13
    const-string v4, "city"
    invoke-static {{v0, v1}}, {LG}MergeWeather;->cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v9
    invoke-virtual {{v13, v4, v9}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v13
    invoke-static {{v0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v2
    invoke-interface {{v2}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "wx_cache_"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    invoke-virtual {{v13}}, Lorg/json/JSONObject;->toString()Ljava/lang/String;
    move-result-object v4
    invoke-interface {{v2, v3, v4}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v2
    invoke-interface {{v2}}, Landroid/content/SharedPreferences$Editor;->apply()V
    :merge_try_end
    goto :merge_finish
    :merge_catch
    move-exception v0
    :merge_finish
    sget-object v0, {LG}MergeWeather;->fetching:Ljava/util/Set;
    iget-object v1, p0, {LG}MergeWeather$FetchRun;->itemId:Ljava/lang/String;
    invoke-interface {{v0, v1}}, Ljava/util/Set;->remove(Ljava/lang/Object;)Z
    move-result v0
    iget-object v0, p0, {LG}MergeWeather$FetchRun;->view:Landroid/view/View;
    if-eqz v0, :merge_done
    invoke-virtual {{v0}}, Landroid/view/View;->invalidate()V
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method
"""
write_class("MergeWeather$FetchRun", fetch_run)

city_click = f"""
.class public final {LG}MergeWeather$CityClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final ctx:Landroid/content/Context;
.field private final edit:Landroid/widget/EditText;
.field private final itemId:Ljava/lang/String;
.field private final mode:I
.field private final view:Landroid/view/View;

.method public constructor <init>(Landroid/content/Context;Ljava/lang/String;Landroid/widget/EditText;Landroid/view/View;I)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeWeather$CityClick;->ctx:Landroid/content/Context;
    iput-object p2, p0, {LG}MergeWeather$CityClick;->itemId:Ljava/lang/String;
    iput-object p3, p0, {LG}MergeWeather$CityClick;->edit:Landroid/widget/EditText;
    iput-object p4, p0, {LG}MergeWeather$CityClick;->view:Landroid/view/View;
    iput p5, p0, {LG}MergeWeather$CityClick;->mode:I
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 6
    iget-object v0, p0, {LG}MergeWeather$CityClick;->ctx:Landroid/content/Context;
    iget-object v1, p0, {LG}MergeWeather$CityClick;->itemId:Ljava/lang/String;
    iget-object v2, p0, {LG}MergeWeather$CityClick;->view:Landroid/view/View;
    iget v3, p0, {LG}MergeWeather$CityClick;->mode:I
    if-nez v3, :merge_refresh
    iget-object v3, p0, {LG}MergeWeather$CityClick;->edit:Landroid/widget/EditText;
    invoke-virtual {{v3}}, Landroid/widget/EditText;->getText()Landroid/text/Editable;
    move-result-object v3
    invoke-interface {{v3}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/String;->trim()Ljava/lang/String;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/String;->length()I
    move-result v4
    if-eqz v4, :merge_empty
    invoke-static {{v0}}, {LG}MergeWeather;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v4
    invoke-interface {{v4}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    new-instance v5, Ljava/lang/StringBuilder;
    invoke-direct {{v5}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v0, "wx_city_"
    invoke-virtual {{v5, v0}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5
    invoke-interface {{v4, v5, v3}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    new-instance v5, Ljava/lang/StringBuilder;
    invoke-direct {{v5}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v0, "wx_lat_"
    invoke-virtual {{v5, v0}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5
    invoke-interface {{v4, v5}}, Landroid/content/SharedPreferences$Editor;->remove(Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    new-instance v5, Ljava/lang/StringBuilder;
    invoke-direct {{v5}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v0, "wx_lon_"
    invoke-virtual {{v5, v0}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5
    invoke-interface {{v4, v5}}, Landroid/content/SharedPreferences$Editor;->remove(Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    new-instance v5, Ljava/lang/StringBuilder;
    invoke-direct {{v5}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v0, "wx_cache_"
    invoke-virtual {{v5, v0}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual {{v5}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5
    invoke-interface {{v4, v5}}, Landroid/content/SharedPreferences$Editor;->remove(Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    invoke-interface {{v4}}, Landroid/content/SharedPreferences$Editor;->apply()V
    iget-object v0, p0, {LG}MergeWeather$CityClick;->ctx:Landroid/content/Context;
    const-string v1, {esc("جارٍ جلب الطقس…")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    iget-object v1, p0, {LG}MergeWeather$CityClick;->itemId:Ljava/lang/String;
    iget-object v2, p0, {LG}MergeWeather$CityClick;->view:Landroid/view/View;
    invoke-static {{v0, v1, v2}}, {LG}MergeWeather;->forceRefresh(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    if-eqz v2, :merge_done
    invoke-virtual {{v2}}, Landroid/view/View;->invalidate()V
    return-void
    :merge_empty
    iget-object v0, p0, {LG}MergeWeather$CityClick;->ctx:Landroid/content/Context;
    const-string v1, {esc("اكتب اسم المدينة أولاً")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    return-void
    :merge_refresh
    iget-object v0, p0, {LG}MergeWeather$CityClick;->ctx:Landroid/content/Context;
    const-string v1, {esc("جارٍ تحديث الطقس…")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    iget-object v1, p0, {LG}MergeWeather$CityClick;->itemId:Ljava/lang/String;
    iget-object v2, p0, {LG}MergeWeather$CityClick;->view:Landroid/view/View;
    invoke-static {{v0, v1, v2}}, {LG}MergeWeather;->forceRefresh(Landroid/content/Context;Ljava/lang/String;Landroid/view/View;)V
    return-void
    :merge_done
    return-void
.end method
"""
write_class("MergeWeather$CityClick", city_click)
print("g4 done")
