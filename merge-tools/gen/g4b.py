import sys
sys.path.insert(0, '/tmp/work/gen')
from common import write_class

LG = "Lcom/oclock/liquidglass/"

# Register discipline: .locals 15 -> v0..v14 locals, p0 = v15. Non-range invokes need <= v15.
# v0=ctx v1=id v2=scratchObj v3=scratchObj2 v4=scratch v5/v6=lat v7/v8=lon
# v9/v10=temp-or-wide v11=code/builder v12=day v13=cacheObj v14=scratch2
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
    .locals 15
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
    if-eqz v4, :merge_geo_save
    new-instance v11, Ljava/lang/StringBuilder;
    invoke-direct {{v11}}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {{v11, v9}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v11
    const-string v12, ", "
    invoke-virtual {{v11, v12}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v11
    invoke-virtual {{v11, v10}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v11
    invoke-virtual {{v11}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    :merge_geo_save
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
    # cache object first (v13), fill from daily then current
    new-instance v13, Lorg/json/JSONObject;
    invoke-direct {{v13}}, Lorg/json/JSONObject;-><init>()V
    const-string v9, "daily"
    invoke-virtual {{v3, v9}}, Lorg/json/JSONObject;->optJSONObject(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v3
    sget-wide v9, Ljava/lang/Double;->NaN:D
    if-eqz v3, :merge_put_hi
    const-string v2, "temperature_2m_max"
    invoke-virtual {{v3, v2}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v2
    if-eqz v2, :merge_put_hi
    invoke-virtual {{v2}}, Lorg/json/JSONArray;->length()I
    move-result v14
    if-eqz v14, :merge_put_hi
    const/4 v14, 0x0
    const-wide/16 v11, 0x0
    invoke-virtual {{v2, v14, v11, v12}}, Lorg/json/JSONArray;->optDouble(ID)D
    move-result-wide v9
    :merge_put_hi
    const-string v2, "hi"
    invoke-virtual {{v13, v2, v9, v10}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    sget-wide v9, Ljava/lang/Double;->NaN:D
    if-eqz v3, :merge_put_lo
    const-string v2, "temperature_2m_min"
    invoke-virtual {{v3, v2}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v2
    if-eqz v2, :merge_put_lo
    invoke-virtual {{v2}}, Lorg/json/JSONArray;->length()I
    move-result v14
    if-eqz v14, :merge_put_lo
    const/4 v14, 0x0
    const-wide/16 v11, 0x0
    invoke-virtual {{v2, v14, v11, v12}}, Lorg/json/JSONArray;->optDouble(ID)D
    move-result-wide v9
    :merge_put_lo
    const-string v2, "lo"
    invoke-virtual {{v13, v2, v9, v10}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    # current temp/code/day were overwritten? v4 still holds current_weather obj
    const-string v2, "temperature"
    const-wide/16 v9, 0x0
    invoke-virtual {{v4, v2, v9, v10}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v9
    const-string v2, "temp"
    invoke-virtual {{v13, v2, v9, v10}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v13
    const-string v2, "weathercode"
    const/4 v14, 0x0
    invoke-virtual {{v4, v2, v14}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v11
    const-string v2, "code"
    invoke-virtual {{v13, v2, v11}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v13
    const-string v2, "is_day"
    const/4 v14, 0x1
    invoke-virtual {{v4, v2, v14}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v12
    const-string v2, "day"
    const/4 v14, 0x1
    if-ne v12, v14, :merge_day_false
    const/4 v14, 0x1
    goto :merge_day_put
    :merge_day_false
    const/4 v14, 0x0
    :merge_day_put
    invoke-virtual {{v13, v2, v14}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Z)Lorg/json/JSONObject;
    move-result-object v13
    const-string v2, "ts"
    invoke-static {{}}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v9
    invoke-virtual {{v13, v2, v9, v10}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v13
    const-string v2, "city"
    invoke-static {{v0, v1}}, {LG}MergeWeather;->cityName(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v9
    invoke-virtual {{v13, v2, v9}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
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
print("g4b done")
