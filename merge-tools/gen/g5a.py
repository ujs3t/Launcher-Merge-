import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class

LG = "Lcom/oclock/liquidglass/"

backup = f"""
.class public final {LG}MergeBackup;
.super Ljava/lang/Object;

.field private static pendingAct:Landroid/app/Activity;
.field private static pendingFiles:Ljava/util/HashMap;
.field private static pendingManifest:Lorg/json/JSONObject;
.field private static pendingPrefs:Lorg/json/JSONObject;
.field private static sBytes:J
.field private static sFiles:I

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static prefsNames()[Ljava/lang/String;
    .locals 3
    const/4 v0, 0x5
    new-array v0, v0, [Ljava/lang/String;
    const-string v1, "glass_home_v1"
    const/4 v2, 0x0
    aput-object v1, v0, v2
    const-string v1, "glass_home_widgets_v1"
    const/4 v2, 0x1
    aput-object v1, v0, v2
    const-string v1, "lock_glass_native_v1"
    const/4 v2, 0x2
    aput-object v1, v0, v2
    const-string v1, "oclock_lock"
    const/4 v2, 0x3
    aput-object v1, v0, v2
    const-string v1, "app_updates"
    const/4 v2, 0x4
    aput-object v1, v0, v2
    return-object v0
.end method

.method public static closeQuietly(Ljava/io/Closeable;)V
    .locals 2
    if-eqz p0, :merge_done
    :merge_try_start
    invoke-interface {{p0}}, Ljava/io/Closeable;->close()V
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static collectPrefs(Landroid/content/Context;)Lorg/json/JSONObject;
    .locals 15
    new-instance v0, Lorg/json/JSONObject;
    invoke-direct {{v0}}, Lorg/json/JSONObject;-><init>()V
    invoke-static {{}}, {LG}MergeBackup;->prefsNames()[Ljava/lang/String;
    move-result-object v1
    array-length v3, v1
    const/4 v2, 0x0
    :merge_file_loop
    if-ge v2, v3, :merge_done
    aget-object v4, v1, v2
    :merge_try_file
    const/4 v5, 0x0
    invoke-virtual {{p0, v4, v5}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v5
    invoke-interface {{v5}}, Landroid/content/SharedPreferences;->getAll()Ljava/util/Map;
    move-result-object v6
    new-instance v7, Lorg/json/JSONObject;
    invoke-direct {{v7}}, Lorg/json/JSONObject;-><init>()V
    invoke-interface {{v6}}, Ljava/util/Map;->keySet()Ljava/util/Set;
    move-result-object v8
    invoke-interface {{v8}}, Ljava/util/Set;->iterator()Ljava/util/Iterator;
    move-result-object v9
    :merge_key_loop
    invoke-interface {{v9}}, Ljava/util/Iterator;->hasNext()Z
    move-result v10
    if-eqz v10, :merge_after_keys
    invoke-interface {{v9}}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v10
    check-cast v10, Ljava/lang/String;
    invoke-interface {{v6, v10}}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;
    move-result-object v11
    if-eqz v11, :merge_key_loop
    new-instance v12, Lorg/json/JSONObject;
    invoke-direct {{v12}}, Lorg/json/JSONObject;-><init>()V
    const/4 v13, 0x0
    instance-of v13, v11, Ljava/lang/String;
    if-nez v13, :merge_is_string
    instance-of v13, v11, Ljava/lang/Boolean;
    if-nez v13, :merge_is_bool
    instance-of v13, v11, Ljava/lang/Integer;
    if-nez v13, :merge_is_int
    instance-of v13, v11, Ljava/lang/Long;
    if-nez v13, :merge_is_long
    instance-of v13, v11, Ljava/lang/Float;
    if-nez v13, :merge_is_float
    instance-of v13, v11, Ljava/util/Set;
    if-eqz v13, :merge_key_loop
    # ---- set ----
    const-string v5, "t"
    const-string v13, "set"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    check-cast v11, Ljava/util/Set;
    new-instance v13, Lorg/json/JSONArray;
    invoke-direct {{v13}}, Lorg/json/JSONArray;-><init>()V
    invoke-interface {{v11}}, Ljava/util/Set;->iterator()Ljava/util/Iterator;
    move-result-object v5
    :merge_set_loop
    invoke-interface {{v5}}, Ljava/util/Iterator;->hasNext()Z
    move-result v10
    if-eqz v10, :merge_set_done
    invoke-interface {{v5}}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v10
    invoke-virtual {{v13, v10}}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    move-result-object v13
    goto :merge_set_loop
    :merge_set_done
    const-string v5, "v"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    goto :merge_put_wrap
    :merge_is_string
    const-string v5, "t"
    const-string v13, "s"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    const-string v5, "v"
    invoke-virtual {{v12, v5, v11}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    goto :merge_put_wrap
    :merge_is_bool
    const-string v5, "t"
    const-string v13, "b"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    check-cast v11, Ljava/lang/Boolean;
    invoke-virtual {{v11}}, Ljava/lang/Boolean;->booleanValue()Z
    move-result v5
    const-string v13, "v"
    invoke-virtual {{v12, v13, v5}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Z)Lorg/json/JSONObject;
    move-result-object v12
    goto :merge_put_wrap
    :merge_is_int
    const-string v5, "t"
    const-string v13, "i"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    check-cast v11, Ljava/lang/Integer;
    invoke-virtual {{v11}}, Ljava/lang/Integer;->intValue()I
    move-result v5
    const-string v13, "v"
    invoke-virtual {{v12, v13, v5}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v12
    goto :merge_put_wrap
    :merge_is_long
    const-string v5, "t"
    const-string v13, "l"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    check-cast v11, Ljava/lang/Long;
    invoke-virtual {{v11}}, Ljava/lang/Long;->longValue()J
    move-result-wide v13
    const-string v5, "v"
    invoke-virtual {{v12, v5, v13, v14}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v12
    goto :merge_put_wrap
    :merge_is_float
    const-string v5, "t"
    const-string v13, "f"
    invoke-virtual {{v12, v5, v13}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v12
    check-cast v11, Ljava/lang/Float;
    invoke-virtual {{v11}}, Ljava/lang/Float;->floatValue()F
    move-result v13
    float-to-double v13, v13
    const-string v5, "v"
    invoke-virtual {{v12, v5, v13, v14}}, Lorg/json/JSONObject;->put(Ljava/lang/String;D)Lorg/json/JSONObject;
    move-result-object v12
    :merge_put_wrap
    invoke-virtual {{v7, v10, v12}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v7
    goto :merge_key_loop
    :merge_after_keys
    invoke-virtual {{v0, v4, v7}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    :merge_file_end
    const/4 v4, 0x1
    add-int/2addr v2, v4
    goto :merge_file_loop
    :merge_done
    return-object v0
.end method

.method public static applyPrefs(Landroid/content/Context;Lorg/json/JSONObject;)V
    .locals 13
    if-eqz p1, :merge_done
    invoke-static {{}}, {LG}MergeBackup;->prefsNames()[Ljava/lang/String;
    move-result-object v0
    array-length v2, v0
    const/4 v1, 0x0
    :merge_file_loop
    if-ge v1, v2, :merge_done
    aget-object v3, v0, v1
    invoke-virtual {{p1, v3}}, Lorg/json/JSONObject;->optJSONObject(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v4
    if-eqz v4, :merge_next_file
    const/4 v5, 0x0
    invoke-virtual {{p0, v3, v5}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v5
    invoke-interface {{v5}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    invoke-interface {{v5}}, Landroid/content/SharedPreferences$Editor;->clear()Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    invoke-virtual {{v4}}, Lorg/json/JSONObject;->keys()Ljava/util/Iterator;
    move-result-object v6
    :merge_key_loop
    invoke-interface {{v6}}, Ljava/util/Iterator;->hasNext()Z
    move-result v7
    if-eqz v7, :merge_commit
    invoke-interface {{v6}}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v7
    check-cast v7, Ljava/lang/String;
    invoke-virtual {{v4, v7}}, Lorg/json/JSONObject;->optJSONObject(Ljava/lang/String;)Lorg/json/JSONObject;
    move-result-object v8
    if-eqz v8, :merge_key_loop
    const-string v9, "t"
    invoke-virtual {{v8, v9}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v9
    const-string v10, "s"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-nez v10, :merge_put_s
    const-string v10, "b"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-nez v10, :merge_put_b
    const-string v10, "i"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-nez v10, :merge_put_i
    const-string v10, "l"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-nez v10, :merge_put_l
    const-string v10, "f"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-nez v10, :merge_put_f
    const-string v10, "set"
    invoke-virtual {{v10, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v10
    if-eqz v10, :merge_key_loop
    # ---- set ----
    const-string v9, "v"
    invoke-virtual {{v8, v9}}, Lorg/json/JSONObject;->optJSONArray(Ljava/lang/String;)Lorg/json/JSONArray;
    move-result-object v8
    new-instance v9, Ljava/util/HashSet;
    invoke-direct {{v9}}, Ljava/util/HashSet;-><init>()V
    if-eqz v8, :merge_set_apply
    invoke-virtual {{v8}}, Lorg/json/JSONArray;->length()I
    move-result v10
    const/4 v11, 0x0
    :merge_set_loop
    if-ge v11, v10, :merge_set_apply
    invoke-virtual {{v8, v11}}, Lorg/json/JSONArray;->optString(I)Ljava/lang/String;
    move-result-object v12
    invoke-interface {{v9, v12}}, Ljava/util/Set;->add(Ljava/lang/Object;)Z
    move-result v12
    const/4 v12, 0x1
    add-int/2addr v11, v12
    goto :merge_set_loop
    :merge_set_apply
    invoke-interface {{v5, v7, v9}}, Landroid/content/SharedPreferences$Editor;->putStringSet(Ljava/lang/String;Ljava/util/Set;)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_put_s
    const-string v9, "v"
    invoke-virtual {{v8, v9}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v9
    invoke-interface {{v5, v7, v9}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_put_b
    const-string v9, "v"
    const/4 v10, 0x0
    invoke-virtual {{v8, v9, v10}}, Lorg/json/JSONObject;->optBoolean(Ljava/lang/String;Z)Z
    move-result v9
    invoke-interface {{v5, v7, v9}}, Landroid/content/SharedPreferences$Editor;->putBoolean(Ljava/lang/String;Z)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_put_i
    const-string v9, "v"
    const/4 v10, 0x0
    invoke-virtual {{v8, v9, v10}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v9
    invoke-interface {{v5, v7, v9}}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_put_l
    const-string v9, "v"
    const-wide/16 v10, 0x0
    invoke-virtual {{v8, v9, v10, v11}}, Lorg/json/JSONObject;->optLong(Ljava/lang/String;J)J
    move-result-wide v9
    invoke-interface {{v5, v7, v9, v10}}, Landroid/content/SharedPreferences$Editor;->putLong(Ljava/lang/String;J)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_put_f
    const-string v9, "v"
    const-wide/16 v10, 0x0
    invoke-virtual {{v8, v9, v10, v11}}, Lorg/json/JSONObject;->optDouble(Ljava/lang/String;D)D
    move-result-wide v9
    double-to-float v9, v9
    invoke-interface {{v5, v7, v9}}, Landroid/content/SharedPreferences$Editor;->putFloat(Ljava/lang/String;F)Landroid/content/SharedPreferences$Editor;
    move-result-object v5
    goto :merge_key_loop
    :merge_commit
    invoke-interface {{v5}}, Landroid/content/SharedPreferences$Editor;->commit()Z
    move-result v5
    :merge_next_file
    const/4 v3, 0x1
    add-int/2addr v1, v3
    goto :merge_file_loop
    :merge_done
    return-void
.end method

.method private static fixLayoutWidgets(Landroid/content/Context;)I
    .locals 10
    const/4 v0, 0x0
    :merge_try_start
    const-string v1, "glass_home_v1"
    const/4 v2, 0x0
    invoke-virtual {{p0, v1, v2}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v1
    const-string v2, "layout"
    const/4 v3, 0x0
    invoke-interface {{v1, v2, v3}}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v2
    if-eqz v2, :merge_try_end
    new-instance v3, Lorg/json/JSONArray;
    invoke-direct {{v3, v2}}, Lorg/json/JSONArray;-><init>(Ljava/lang/String;)V
    invoke-static {{p0}}, Landroid/app/widget/AppWidgetManager;->getInstance(Landroid/content/Context;)Landroid/app/widget/AppWidgetManager;
    move-result-object v4
    new-instance v5, Lorg/json/JSONArray;
    invoke-direct {{v5}}, Lorg/json/JSONArray;-><init>()V
    invoke-virtual {{v3}}, Lorg/json/JSONArray;->length()I
    move-result v6
    const/4 v7, 0x0
    :merge_loop
    if-ge v7, v6, :merge_write_back
    invoke-virtual {{v3, v7}}, Lorg/json/JSONArray;->opt(I)Ljava/lang/Object;
    move-result-object v8
    instance-of v9, v8, Lorg/json/JSONObject;
    if-eqz v9, :merge_keep_raw
    move-object v9, v8
    check-cast v9, Lorg/json/JSONObject;
    const-string v2, "widgetId"
    const/4 v8, 0x0
    invoke-virtual {{v9, v2, v8}}, Lorg/json/JSONObject;->optInt(Ljava/lang/String;I)I
    move-result v2
    if-eqz v2, :merge_keep_obj
    invoke-virtual {{v4, v2}}, Landroid/app/widget/AppWidgetManager;->getAppWidgetInfo(I)Landroid/app/widget/AppWidgetProviderInfo;
    move-result-object v2
    if-eqz v2, :merge_drop
    invoke-virtual {{v5, v9}}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    move-result-object v5
    goto :merge_next_item
    :merge_drop
    const/4 v9, 0x1
    add-int/2addr v0, v9
    goto :merge_next_item
    :merge_keep_obj
    invoke-virtual {{v5, v9}}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    move-result-object v5
    goto :merge_next_item
    :merge_keep_raw
    invoke-virtual {{v5, v8}}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    move-result-object v5
    :merge_next_item
    const/4 v8, 0x1
    add-int/2addr v7, v8
    goto :merge_loop
    :merge_write_back
    if-eqz v0, :merge_try_end
    invoke-interface {{v1}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v1
    const-string v2, "layout"
    invoke-virtual {{v5}}, Lorg/json/JSONArray;->toString()Ljava/lang/String;
    move-result-object v5
    invoke-interface {{v1, v2, v5}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v1
    invoke-interface {{v1}}, Landroid/content/SharedPreferences$Editor;->commit()Z
    move-result v1
    :merge_try_end
    return v0
    goto :merge_fail
    :merge_catch
    move-exception v1
    :merge_fail
    const/4 v0, 0x0
    return v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method private static resolveSafe(Landroid/content/Context;Ljava/lang/String;)Ljava/io/File;
    .locals 4
    const/16 v0, 0x2f
    invoke-virtual {{p1, v0}}, Ljava/lang/String;->indexOf(I)I
    move-result v0
    if-ltz v0, :merge_null
    const/4 v1, 0x0
    invoke-virtual {{p1, v1, v0}}, Ljava/lang/String;->substring(II)Ljava/lang/String;
    move-result-object v1
    const/4 v2, 0x1
    add-int/2addr v0, v2
    invoke-virtual {{p1, v0}}, Ljava/lang/String;->substring(I)Ljava/lang/String;
    move-result-object v0
    const-string v2, ".."
    invoke-virtual {{v0, v2}}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I
    move-result v2
    if-ltz v2, :merge_null
    const-string v2, "files"
    invoke-virtual {{v2, v1}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v2
    if-nez v2, :merge_files
    const-string v2, "cache"
    invoke-virtual {{v2, v1}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v2
    if-eqz v2, :merge_null
    invoke-virtual {{p0}}, Landroid/content/Context;->getCacheDir()Ljava/io/File;
    move-result-object v1
    goto :merge_make
    :merge_files
    invoke-virtual {{p0}}, Landroid/content/Context;->getFilesDir()Ljava/io/File;
    move-result-object v1
    :merge_make
    new-instance v2, Ljava/io/File;
    invoke-direct {{v2, v1, v0}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    return-object v2
    :merge_null
    const/4 v0, 0x0
    return-object v0
.end method

.method public static applyAll(Landroid/app/Activity;Lorg/json/JSONObject;Ljava/util/HashMap;)V
    .locals 12
    :merge_try_start
    invoke-static {{p0, p1}}, {LG}MergeBackup;->applyPrefs(Landroid/content/Context;Lorg/json/JSONObject;)V
    invoke-static {{p0}}, {LG}MergeBackup;->fixLayoutWidgets(Landroid/content/Context;)I
    move-result v0
    if-eqz p2, :merge_after_files
    invoke-interface {{p2}}, Ljava/util/HashMap;->entrySet()Ljava/util/Set;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/util/Set;->iterator()Ljava/util/Iterator;
    move-result-object v1
    :merge_files_loop
    invoke-interface {{v1}}, Ljava/util/Iterator;->hasNext()Z
    move-result v2
    if-eqz v2, :merge_after_files
    invoke-interface {{v1}}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v2
    check-cast v2, Ljava/util/Map$Entry;
    invoke-interface {{v2}}, Ljava/util/Map$Entry;->getKey()Ljava/lang/Object;
    move-result-object v3
    check-cast v3, Ljava/lang/String;
    invoke-interface {{v2}}, Ljava/util/Map$Entry;->getValue()Ljava/lang/Object;
    move-result-object v2
    check-cast v2, [B
    invoke-static {{p0, v3}}, {LG}MergeBackup;->resolveSafe(Landroid/content/Context;Ljava/lang/String;)Ljava/io/File;
    move-result-object v3
    if-eqz v3, :merge_files_loop
    invoke-static {{v3, v2}}, {LG}MergeBackup;->writeFileAtomic(Ljava/io/File;[B)V
    goto :merge_files_loop
    :merge_after_files
    :merge_try_end
    goto :merge_ui
    :merge_catch
    move-exception v0
    :merge_ui
    return-void
.end method
"""
write_class("MergeBackup", backup)
print("g5a-part1 written (incomplete MergeBackup, continued in g5b)")
