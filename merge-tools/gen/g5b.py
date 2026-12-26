import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc

LG = "Lcom/oclock/liquidglass/"
path = "/tmp/work/base/smali_classes3/com/oclock/liquidglass/MergeBackup.smali"
src = open(path, encoding='utf-8').read()

# --- fix 1: pending*/s* fields to public (inner-class access without accessors)
for fld in ["pendingAct:Landroid/app/Activity;", "pendingFiles:Ljava/util/HashMap;",
            "pendingManifest:Lorg/json/JSONObject;", "pendingPrefs:Lorg/json/JSONObject;",
            "sBytes:J", "sFiles:I"]:
    old = ".field private static " + fld
    assert src.count(old) == 1, fld
    src = src.replace(old, ".field public static " + fld)

# --- fix 2: StringSet encoding loop must not clobber the key register v10
old = """    invoke-interface {v5}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v10
    invoke-virtual {v13, v10}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;"""
new = """    invoke-interface {v5}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v8
    invoke-virtual {v13, v8}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;"""
assert src.count(old) == 1, "set loop pattern"
src = src.replace(old, new)

# --- truncate stub applyAll to EOF
idx = src.index(".method public static applyAll(")
src = src[:idx]

rest = f"""
.method private static writeFileAtomic(Ljava/io/File;[B)V
    .locals 8
    :merge_try_start
    invoke-virtual {{p0}}, Ljava/io/File;->getParentFile()Ljava/io/File;
    move-result-object v0
    if-eqz v0, :merge_no_parent
    invoke-virtual {{v0}}, Ljava/io/File;->mkdirs()Z
    move-result v0
    :merge_no_parent
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct {{v0}}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {{p0}}, Ljava/io/File;->getPath()Ljava/lang/String;
    move-result-object v1
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, ".tmp"
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    new-instance v1, Ljava/io/File;
    invoke-direct {{v1, v0}}, Ljava/io/File;-><init>(Ljava/lang/String;)V
    new-instance v0, Ljava/io/FileOutputStream;
    invoke-direct {{v0, v1}}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V
    invoke-virtual {{v0, p1}}, Ljava/io/FileOutputStream;->write([B)V
    invoke-virtual {{v0}}, Ljava/io/FileOutputStream;->close()V
    invoke-virtual {{v1, p0}}, Ljava/io/File;->renameTo(Ljava/io/File;)Z
    move-result v0
    if-nez v0, :merge_ok
    invoke-virtual {{p0}}, Ljava/io/File;->delete()Z
    move-result v0
    invoke-virtual {{v1, p0}}, Ljava/io/File;->renameTo(Ljava/io/File;)Z
    move-result v0
    if-nez v0, :merge_ok
    # copy fallback
    new-instance v0, Ljava/io/FileInputStream;
    invoke-direct {{v0, v1}}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V
    new-instance v1, Ljava/io/FileOutputStream;
    invoke-direct {{v1, p0}}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V
    const/16 v2, 0x2000
    new-array v2, v2, [B
    :merge_copy_loop
    invoke-virtual {{v0, v2}}, Ljava/io/FileInputStream;->read([B)I
    move-result v3
    if-lez v3, :merge_copy_done
    const/4 v4, 0x0
    invoke-virtual {{v1, v2, v4, v3}}, Ljava/io/FileOutputStream;->write([BII)V
    goto :merge_copy_loop
    :merge_copy_done
    invoke-virtual {{v0}}, Ljava/io/FileInputStream;->close()V
    invoke-virtual {{v1}}, Ljava/io/FileOutputStream;->close()V
    :merge_ok
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static applyAll(Landroid/app/Activity;Lorg/json/JSONObject;Ljava/util/HashMap;)V
    .locals 12
    const/4 v10, 0x0
    const/4 v11, 0x0
    :merge_try_start
    invoke-static {{p0, p1}}, {LG}MergeBackup;->applyPrefs(Landroid/content/Context;Lorg/json/JSONObject;)V
    invoke-static {{p0}}, {LG}MergeBackup;->fixLayoutWidgets(Landroid/content/Context;)I
    move-result v11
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
    const/4 v10, 0x1
    :merge_ui
    if-nez v10, :merge_fail_ui
    if-eqz v11, :merge_ok_plain
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct {{v0}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v1, {esc("تمت الاستعادة. حُذفت ")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0, v11}}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, {esc(" ويدجت خارجية غير متوفرة على هذا الجهاز — يمكنك إعادة إضافتها.")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    goto :merge_post
    :merge_ok_plain
    const-string v0, {esc("تمت الاستعادة بنجاح")}
    goto :merge_post
    :merge_fail_ui
    const-string v0, {esc("فشلت الاستعادة — لم يتغير شيء غالباً")}
    const/4 v1, 0x0
    goto :merge_spawn
    :merge_post
    const/4 v1, 0x1
    :merge_spawn
    new-instance v2, {LG}MergeUiRun;
    invoke-direct {{v2, p0, v0, v1}}, {LG}MergeUiRun;-><init>(Landroid/app/Activity;Ljava/lang/String;I)V
    invoke-virtual {{p0, v2}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    return-void
.end method

.method private static buildManifest(Landroid/content/Context;IJ)Lorg/json/JSONObject;
    .locals 10
    new-instance v0, Lorg/json/JSONObject;
    invoke-direct {{v0}}, Lorg/json/JSONObject;-><init>()V
    const-string v1, "format"
    const-string v2, "oclock-backup"
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "formatVersion"
    const/4 v2, 0x1
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "createdAt"
    invoke-static {{}}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v2
    invoke-virtual {{v0, v1, v2, v3}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "package"
    invoke-virtual {{p0}}, Landroid/content/Context;->getPackageName()Ljava/lang/String;
    move-result-object v2
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "versionName"
    const-string v2, ""
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "versionCode"
    const/4 v2, 0x0
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v0
    :merge_try_start
    invoke-virtual {{p0}}, Landroid/content/Context;->getPackageManager()Landroid/content/pm/PackageManager;
    move-result-object v1
    invoke-virtual {{p0}}, Landroid/content/Context;->getPackageName()Ljava/lang/String;
    move-result-object v2
    const/4 v3, 0x0
    invoke-virtual {{v1, v2, v3}}, Landroid/content/pm/PackageManager;->getPackageInfo(Ljava/lang/String;I)Landroid/content/pm/PackageInfo;
    move-result-object v1
    iget-object v2, v1, Landroid/content/pm/PackageInfo;->versionName:Ljava/lang/String;
    if-eqz v2, :merge_skip_vn
    const-string v1, "versionName"
    invoke-virtual {{v0, v1, v2}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    :merge_skip_vn
    iget v1, v1, Landroid/content/pm/PackageInfo;->versionCode:I
    const-string v2, "versionCode"
    invoke-virtual {{v0, v2, v1}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v0
    :merge_try_end
    goto :merge_rest
    :merge_catch
    move-exception v1
    :merge_rest
    const-string v1, "fileEntries"
    invoke-virtual {{v0, v1, p1}}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "totalBytes"
    invoke-virtual {{v0, v1, p2, p3}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "prefsFiles"
    invoke-static {{}}, {LG}MergeBackup;->prefsNames()[Ljava/lang/String;
    move-result-object v2
    new-instance v3, Lorg/json/JSONArray;
    invoke-direct {{v3}}, Lorg/json/JSONArray;-><init>()V
    array-length v4, v2
    const/4 v5, 0x0
    :merge_pf_loop
    if-ge v5, v4, :merge_pf_done
    aget-object v6, v2, v5
    invoke-virtual {{v3, v6}}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    move-result-object v3
    const/4 v6, 0x1
    add-int/2addr v5, v6
    goto :merge_pf_loop
    :merge_pf_done
    invoke-virtual {{v0, v1, v3}}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    move-result-object v0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method private static addZipEntry(Ljava/util/zip/ZipOutputStream;Ljava/lang/String;[B)V
    .locals 3
    :merge_try_start
    new-instance v0, Ljava/util/zip/ZipEntry;
    invoke-direct {{v0, p1}}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V
    invoke-virtual {{p0, v0}}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V
    invoke-virtual {{p0, p2}}, Ljava/util/zip/ZipOutputStream;->write([B)V
    invoke-virtual {{p0}}, Ljava/util/zip/ZipOutputStream;->closeEntry()V
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method private static addFileEntry(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;)V
    .locals 10
    :merge_try_start
    sget v0, {LG}MergeBackup;->sFiles:I
    const/16 v1, 0xc8
    if-lt v0, v1, :merge_check_size
    return-void
    :merge_check_size
    invoke-virtual {{p1}}, Ljava/io/File;->length()J
    move-result-wide v0
    const-wide/32 v2, 0x4000000
    cmp-long v4, v0, v2
    if-lez v4, :merge_check_total
    return-void
    :merge_check_total
    sget-wide v2, {LG}MergeBackup;->sBytes:J
    add-long v2, v2, v0
    const-wide/32 v4, 0x9600000
    cmp-long v4, v2, v4
    if-lez v4, :merge_write
    return-void
    :merge_write
    new-instance v2, Ljava/util/zip/ZipEntry;
    invoke-direct {{v2, p2}}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V
    invoke-virtual {{p0, v2}}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V
    new-instance v2, Ljava/io/FileInputStream;
    invoke-direct {{v2, p1}}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V
    const/16 v3, 0x2000
    new-array v3, v3, [B
    :merge_copy_loop
    invoke-virtual {{v2, v3}}, Ljava/io/FileInputStream;->read([B)I
    move-result v4
    if-lez v4, :merge_copy_done
    const/4 v5, 0x0
    invoke-virtual {{p0, v3, v5, v4}}, Ljava/util/zip/ZipOutputStream;->write([BII)V
    goto :merge_copy_loop
    :merge_copy_done
    invoke-virtual {{v2}}, Ljava/io/FileInputStream;->close()V
    invoke-virtual {{p0}}, Ljava/util/zip/ZipOutputStream;->closeEntry()V
    sget v2, {LG}MergeBackup;->sFiles:I
    const/4 v3, 0x1
    add-int/2addr v2, v3
    sput v2, {LG}MergeBackup;->sFiles:I
    sget-wide v2, {LG}MergeBackup;->sBytes:J
    add-long v2, v2, v0
    sput-wide v2, {LG}MergeBackup;->sBytes:J
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method private static walkDir(Ljava/io/File;Ljava/lang/String;Ljava/util/zip/ZipOutputStream;)V
    .locals 6
    invoke-virtual {{p0}}, Ljava/io/File;->listFiles()[Ljava/io/File;
    move-result-object v0
    if-eqz v0, :merge_done
    array-length v1, v0
    const/4 v2, 0x0
    :merge_loop
    if-ge v2, v1, :merge_done
    aget-object v3, v0, v2
    new-instance v4, Ljava/lang/StringBuilder;
    invoke-direct {{v4}}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {{v4, p1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    const-string v5, "/"
    invoke-virtual {{v4, v5}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    invoke-virtual {{v3}}, Ljava/io/File;->getName()Ljava/lang/String;
    move-result-object v5
    invoke-virtual {{v4, v5}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v4
    invoke-virtual {{v4}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v4
    invoke-virtual {{v3}}, Ljava/io/File;->isDirectory()Z
    move-result v5
    if-nez v5, :merge_recurse
    invoke-virtual {{v3}}, Ljava/io/File;->isFile()Z
    move-result v5
    if-eqz v5, :merge_next
    invoke-static {{p2, v3, v4}}, {LG}MergeBackup;->addFileEntry(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;)V
    goto :merge_next
    :merge_recurse
    invoke-static {{v3, v4, p2}}, {LG}MergeBackup;->walkDir(Ljava/io/File;Ljava/lang/String;Ljava/util/zip/ZipOutputStream;)V
    :merge_next
    const/4 v3, 0x1
    add-int/2addr v2, v3
    goto :merge_loop
    :merge_done
    return-void
.end method

.method private static collectFiles(Landroid/content/Context;Ljava/util/zip/ZipOutputStream;)V
    .locals 7
    invoke-virtual {{p0}}, Landroid/content/Context;->getFilesDir()Ljava/io/File;
    move-result-object v0
    const/4 v1, 0x5
    new-array v1, v1, [Ljava/lang/String;
    const-string v2, "custom_home_wall.jpg"
    const/4 v3, 0x0
    aput-object v2, v1, v3
    const-string v2, "custom_wall.jpg"
    const/4 v3, 0x1
    aput-object v2, v1, v3
    const-string v2, "custom_subject.png"
    const/4 v3, 0x2
    aput-object v2, v1, v3
    const-string v2, "wallpaper_video.mp4"
    const/4 v3, 0x3
    aput-object v2, v1, v3
    const-string v2, "wallpaper_video.jpg"
    const/4 v3, 0x4
    aput-object v2, v1, v3
    const/4 v4, 0x0
    :merge_singles_loop
    const/4 v5, 0x5
    if-ge v4, v5, :merge_dirs
    aget-object v5, v1, v4
    new-instance v6, Ljava/io/File;
    invoke-direct {{v6, v0, v5}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {{v6}}, Ljava/io/File;->isFile()Z
    move-result v2
    if-eqz v2, :merge_next_single
    new-instance v2, Ljava/lang/StringBuilder;
    invoke-direct {{v2}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v3, "files/"
    invoke-virtual {{v2, v3}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    invoke-virtual {{v2, v5}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    invoke-virtual {{v2}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v2
    invoke-static {{p1, v6, v2}}, {LG}MergeBackup;->addFileEntry(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;)V
    :merge_next_single
    const/4 v5, 0x1
    add-int/2addr v4, v5
    goto :merge_singles_loop
    :merge_dirs
    new-instance v1, Ljava/io/File;
    const-string v2, "widget_photos"
    invoke-direct {{v1, v0, v2}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {{v1}}, Ljava/io/File;->isDirectory()Z
    move-result v2
    if-eqz v2, :merge_cache_dir
    const-string v2, "files/widget_photos"
    invoke-static {{v1, v2, p1}}, {LG}MergeBackup;->walkDir(Ljava/io/File;Ljava/lang/String;Ljava/util/zip/ZipOutputStream;)V
    :merge_cache_dir
    invoke-virtual {{p0}}, Landroid/content/Context;->getCacheDir()Ljava/io/File;
    move-result-object v0
    new-instance v1, Ljava/io/File;
    const-string v2, "home_glyphs_v7"
    invoke-direct {{v1, v0, v2}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {{v1}}, Ljava/io/File;->isDirectory()Z
    move-result v2
    if-eqz v2, :merge_done
    const-string v2, "cache/home_glyphs_v7"
    invoke-static {{v1, v2, p1}}, {LG}MergeBackup;->walkDir(Ljava/io/File;Ljava/lang/String;Ljava/util/zip/ZipOutputStream;)V
    :merge_done
    return-void
.end method

.method public static startExport(Landroid/app/Activity;)V
    .locals 5
    :merge_try_start
    new-instance v0, Landroid/content/Intent;
    const-string v1, "android.intent.action.CREATE_DOCUMENT"
    invoke-direct {{v0, v1}}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V
    const-string v1, "android.intent.category.OPENABLE"
    invoke-virtual {{v0, v1}}, Landroid/content/Intent;->addCategory(Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    const-string v1, "application/zip"
    invoke-virtual {{v0, v1}}, Landroid/content/Intent;->setType(Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    new-instance v1, Ljava/text/SimpleDateFormat;
    const-string v2, "yyyyMMdd-HHmm"
    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;
    invoke-direct {{v1, v2, v3}}, Ljava/text/SimpleDateFormat;-><init>(Ljava/lang/String;Ljava/util/Locale;)V
    new-instance v2, Ljava/util/Date;
    invoke-direct {{v2}}, Ljava/util/Date;-><init>()V
    invoke-virtual {{v1, v2}}, Ljava/text/SimpleDateFormat;->format(Ljava/util/Date;)Ljava/lang/String;
    move-result-object v1
    new-instance v2, Ljava/lang/StringBuilder;
    invoke-direct {{v2}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v3, "oclock-backup-"
    invoke-virtual {{v2, v3}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    invoke-virtual {{v2, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    const-string v1, ".zip"
    invoke-virtual {{v2, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    invoke-virtual {{v2}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    const-string v2, "android.intent.extra.TITLE"
    invoke-virtual {{v0, v2, v1}}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    const/16 v1, 0x2395
    invoke-virtual {{p0, v0, v1}}, Landroid/app/Activity;->startActivityForResult(Landroid/content/Intent;I)V
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    const-string v0, {esc("لا يوجد منتقي ملفات متاح على هذا الجهاز")}
    invoke-static {{p0, v0}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static startImport(Landroid/app/Activity;)V
    .locals 6
    :merge_try_start
    new-instance v0, Landroid/content/Intent;
    const-string v1, "android.intent.action.OPEN_DOCUMENT"
    invoke-direct {{v0, v1}}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V
    const-string v1, "android.intent.category.OPENABLE"
    invoke-virtual {{v0, v1}}, Landroid/content/Intent;->addCategory(Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    const-string v1, "*/*"
    invoke-virtual {{v0, v1}}, Landroid/content/Intent;->setType(Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    const/4 v1, 0x2
    new-array v1, v1, [Ljava/lang/String;
    const-string v2, "application/zip"
    const/4 v3, 0x0
    aput-object v2, v1, v3
    const-string v2, "application/octet-stream"
    const/4 v3, 0x1
    aput-object v2, v1, v3
    const-string v2, "android.intent.extra.MIME_TYPES"
    invoke-virtual {{v0, v2, v1}}, Landroid/content/Intent;->putExtra(Ljava/lang/String;[Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v0
    const/16 v1, 0x2396
    invoke-virtual {{p0, v0, v1}}, Landroid/app/Activity;->startActivityForResult(Landroid/content/Intent;I)V
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    const-string v0, {esc("لا يوجد منتقي ملفات متاح على هذا الجهاز")}
    invoke-static {{p0, v0}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static handleResult(Landroid/app/Activity;IILandroid/content/Intent;)Z
    .locals 5
    const/16 v0, 0x2395
    if-ne p1, v0, :merge_check_import
    const/4 v0, -0x1
    if-ne p2, v0, :merge_consumed
    if-eqz p3, :merge_consumed
    invoke-virtual {{p3}}, Landroid/content/Intent;->getData()Landroid/net/Uri;
    move-result-object v0
    if-eqz v0, :merge_consumed
    const-string v1, {esc("جارٍ إنشاء النسخة الاحتياطية…")}
    invoke-static {{p0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    new-instance v1, {LG}MergeBackup$ExportRun;
    invoke-direct {{v1, p0, v0}}, {LG}MergeBackup$ExportRun;-><init>(Landroid/app/Activity;Landroid/net/Uri;)V
    new-instance v0, Ljava/lang/Thread;
    invoke-direct {{v0, v1}}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual {{v0}}, Ljava/lang/Thread;->start()V
    goto :merge_consumed
    :merge_check_import
    const/16 v0, 0x2396
    if-ne p1, v0, :merge_not_ours
    const/4 v0, -0x1
    if-ne p2, v0, :merge_consumed
    if-eqz p3, :merge_consumed
    invoke-virtual {{p3}}, Landroid/content/Intent;->getData()Landroid/net/Uri;
    move-result-object v0
    if-eqz v0, :merge_consumed
    const-string v1, {esc("جارٍ قراءة النسخة…")}
    invoke-static {{p0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    new-instance v1, {LG}MergeBackup$ImportRun;
    invoke-direct {{v1, p0, v0}}, {LG}MergeBackup$ImportRun;-><init>(Landroid/app/Activity;Landroid/net/Uri;)V
    new-instance v0, Ljava/lang/Thread;
    invoke-direct {{v0, v1}}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual {{v0}}, Ljava/lang/Thread;->start()V
    :merge_consumed
    const/4 v0, 0x1
    return v0
    :merge_not_ours
    const/4 v0, 0x0
    return v0
.end method

.method public static readCappedAll(Ljava/io/InputStream;I)[B
    .locals 6
    :merge_try_start
    new-instance v0, Ljava/io/ByteArrayOutputStream;
    invoke-direct {{v0}}, Ljava/io/ByteArrayOutputStream;-><init>()V
    const/16 v1, 0x2000
    new-array v1, v1, [B
    const/4 v2, 0x0
    :merge_loop
    invoke-virtual {{p0, v1}}, Ljava/io/InputStream;->read([B)I
    move-result v3
    if-lez v3, :merge_done_read
    add-int/2addr v2, v3
    if-gt v2, p1, :merge_too_big
    const/4 v4, 0x0
    invoke-virtual {{v0, v1, v4, v3}}, Ljava/io/ByteArrayOutputStream;->write([BII)V
    goto :merge_loop
    :merge_done_read
    invoke-virtual {{v0}}, Ljava/io/ByteArrayOutputStream;->toByteArray()[B
    move-result-object v0
    :merge_try_end
    return-object v0
    goto :merge_null
    :merge_too_big
    goto :merge_null
    :merge_catch
    move-exception v0
    :merge_null
    const/4 v0, 0x0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method private static dailyDir(Landroid/content/Context;)Ljava/io/File;
    .locals 3
    new-instance v0, Ljava/io/File;
    invoke-virtual {{p0}}, Landroid/content/Context;->getFilesDir()Ljava/io/File;
    move-result-object v1
    const-string v2, "oclock_daily"
    invoke-direct {{v0, v1, v2}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    return-object v0
.end method

.method public static dailyNames(Landroid/content/Context;)[Ljava/lang/String;
    .locals 8
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeBackup;->dailyDir(Landroid/content/Context;)Ljava/io/File;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/io/File;->listFiles()[Ljava/io/File;
    move-result-object v1
    new-instance v2, Ljava/util/ArrayList;
    invoke-direct {{v2}}, Ljava/util/ArrayList;-><init>()V
    if-eqz v1, :merge_empty_check
    array-length v3, v1
    const/4 v4, 0x0
    :merge_loop
    if-ge v4, v3, :merge_empty_check
    aget-object v5, v1, v4
    invoke-virtual {{v5}}, Ljava/io/File;->getName()Ljava/lang/String;
    move-result-object v5
    const-string v6, "daily-"
    invoke-virtual {{v5, v6}}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z
    move-result v6
    if-eqz v6, :merge_next
    const-string v6, ".json"
    invoke-virtual {{v5, v6}}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v6
    if-eqz v6, :merge_next
    invoke-interface {{v2, v5}}, Ljava/util/List;->add(Ljava/lang/Object;)Z
    move-result v5
    :merge_next
    const/4 v5, 0x1
    add-int/2addr v4, v5
    goto :merge_loop
    :merge_empty_check
    invoke-interface {{v2}}, Ljava/util/List;->size()I
    move-result v1
    new-array v3, v1, [Ljava/lang/String;
    invoke-interface {{v2, v3}}, Ljava/util/List;->toArray([Ljava/lang/Object;)[Ljava/lang/Object;
    move-result-object v2
    check-cast v2, [Ljava/lang/String;
    invoke-static {{v2}}, Ljava/util/Arrays;->sort([Ljava/lang/String;)V
    :merge_try_end
    return-object v2
    goto :merge_null
    :merge_catch
    move-exception v0
    :merge_null
    const/4 v0, 0x0
    new-array v0, v0, [Ljava/lang/String;
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static dailyFile(Landroid/content/Context;)Ljava/io/File;
    .locals 4
    invoke-static {{p0}}, {LG}MergeBackup;->dailyNames(Landroid/content/Context;)[Ljava/lang/String;
    move-result-object v0
    array-length v1, v0
    if-eqz v1, :merge_null
    const/4 v2, 0x1
    sub-int/2addr v1, v2
    aget-object v0, v0, v1
    new-instance v1, Ljava/io/File;
    invoke-static {{p0}}, {LG}MergeBackup;->dailyDir(Landroid/content/Context;)Ljava/io/File;
    move-result-object v2
    invoke-direct {{v1, v2, v0}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    return-object v1
    :merge_null
    const/4 v0, 0x0
    return-object v0
.end method

.method public static dailyInfo(Landroid/content/Context;)Ljava/lang/String;
    .locals 5
    invoke-static {{p0}}, {LG}MergeBackup;->dailyFile(Landroid/content/Context;)Ljava/io/File;
    move-result-object v0
    if-eqz v0, :merge_empty
    invoke-virtual {{v0}}, Ljava/io/File;->getName()Ljava/lang/String;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/String;->length()I
    move-result v1
    const/16 v2, 0xe
    if-lt v1, v2, :merge_empty
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const/4 v2, 0x6
    const/16 v3, 0xa
    invoke-virtual {{v0, v2, v3}}, Ljava/lang/String;->substring(II)Ljava/lang/String;
    move-result-object v2
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    const-string v2, "/"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    const/16 v2, 0xa
    const/16 v3, 0xc
    invoke-virtual {{v0, v2, v3}}, Ljava/lang/String;->substring(II)Ljava/lang/String;
    move-result-object v2
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    const-string v2, "/"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    const/16 v2, 0xc
    const/16 v3, 0xe
    invoke-virtual {{v0, v2, v3}}, Ljava/lang/String;->substring(II)Ljava/lang/String;
    move-result-object v2
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    return-object v0
    :merge_empty
    const-string v0, ""
    return-object v0
.end method

.method public static deleteDailies(Landroid/content/Context;)V
    .locals 6
    invoke-static {{p0}}, {LG}MergeBackup;->dailyNames(Landroid/content/Context;)[Ljava/lang/String;
    move-result-object v0
    array-length v1, v0
    invoke-static {{p0}}, {LG}MergeBackup;->dailyDir(Landroid/content/Context;)Ljava/io/File;
    move-result-object v2
    const/4 v3, 0x0
    :merge_loop
    if-ge v3, v1, :merge_done
    aget-object v4, v0, v3
    new-instance v5, Ljava/io/File;
    invoke-direct {{v5, v2, v4}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {{v5}}, Ljava/io/File;->delete()Z
    move-result v4
    const/4 v4, 0x1
    add-int/2addr v3, v4
    goto :merge_loop
    :merge_done
    return-void
.end method

.method public static writeDaily(Landroid/content/Context;)Z
    .locals 7
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeBackup;->collectPrefs(Landroid/content/Context;)Lorg/json/JSONObject;
    move-result-object v0
    const-string v1, "__daily_ts"
    invoke-static {{}}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v2
    invoke-virtual {{v0, v1, v2, v3}}, Lorg/json/JSONObject;->put(Ljava/lang/String;J)Lorg/json/JSONObject;
    move-result-object v0
    invoke-static {{p0}}, {LG}MergeBackup;->dailyDir(Landroid/content/Context;)Ljava/io/File;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/io/File;->mkdirs()Z
    move-result v2
    new-instance v2, Ljava/text/SimpleDateFormat;
    const-string v3, "yyyyMMdd"
    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;
    invoke-direct {{v2, v3, v4}}, Ljava/text/SimpleDateFormat;-><init>(Ljava/lang/String;Ljava/util/Locale;)V
    new-instance v3, Ljava/util/Date;
    invoke-direct {{v3}}, Ljava/util/Date;-><init>()V
    invoke-virtual {{v2, v3}}, Ljava/text/SimpleDateFormat;->format(Ljava/util/Date;)Ljava/lang/String;
    move-result-object v2
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {{v3}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "daily-"
    invoke-virtual {{v3, v4}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    const-string v2, ".json"
    invoke-virtual {{v3, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {{v3}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v2
    new-instance v3, Ljava/io/File;
    invoke-direct {{v3, v1, v2}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    new-instance v1, Ljava/io/FileOutputStream;
    invoke-direct {{v1, v3}}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V
    invoke-virtual {{v0}}, Lorg/json/JSONObject;->toString()Ljava/lang/String;
    move-result-object v0
    const-string v2, "UTF-8"
    invoke-virtual {{v0, v2}}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B
    move-result-object v0
    invoke-virtual {{v1, v0}}, Ljava/io/FileOutputStream;->write([B)V
    invoke-virtual {{v1}}, Ljava/io/FileOutputStream;->close()V
    invoke-static {{p0}}, {LG}MergeBackup;->dailyNames(Landroid/content/Context;)[Ljava/lang/String;
    move-result-object v0
    array-length v1, v0
    const/16 v2, 0x7
    if-le v1, v2, :merge_pruned
    invoke-static {{p0}}, {LG}MergeBackup;->dailyDir(Landroid/content/Context;)Ljava/io/File;
    move-result-object v2
    const/4 v3, 0x0
    sub-int v4, v1, v3
    const/16 v5, 0x7
    sub-int/2addr v4, v5
    :merge_prune_loop
    if-ge v3, v4, :merge_pruned
    aget-object v5, v0, v3
    new-instance v6, Ljava/io/File;
    invoke-direct {{v6, v2, v5}}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {{v6}}, Ljava/io/File;->delete()Z
    move-result v5
    const/4 v5, 0x1
    add-int/2addr v3, v5
    goto :merge_prune_loop
    :merge_pruned
    :merge_try_end
    const/4 v0, 0x1
    return v0
    goto :merge_fail
    :merge_catch
    move-exception v0
    :merge_fail
    const/4 v0, 0x0
    return v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static readDailyLatest(Landroid/content/Context;)Lorg/json/JSONObject;
    .locals 5
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeBackup;->dailyFile(Landroid/content/Context;)Ljava/io/File;
    move-result-object v0
    if-eqz v0, :merge_null
    new-instance v1, Ljava/io/FileInputStream;
    invoke-direct {{v1, v0}}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V
    const v2, 0x1000000
    invoke-static {{v1, v2}}, {LG}MergeBackup;->readCappedAll(Ljava/io/InputStream;I)[B
    move-result-object v2
    invoke-virtual {{v1}}, Ljava/io/FileInputStream;->close()V
    if-eqz v2, :merge_null
    const-string v1, "UTF-8"
    new-instance v0, Ljava/lang/String;
    invoke-direct {{v0, v2, v1}}, Ljava/lang/String;-><init>([BLjava/lang/String;)V
    new-instance v1, Lorg/json/JSONObject;
    invoke-direct {{v1, v0}}, Lorg/json/JSONObject;-><init>(Ljava/lang/String;)V
    :merge_try_end
    return-object v1
    goto :merge_null
    :merge_catch
    move-exception v0
    :merge_null
    const/4 v0, 0x0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static dailyDialog(Landroid/app/Activity;)V
    .locals 5
    invoke-static {{p0}}, {LG}MergeBackup;->dailyFile(Landroid/content/Context;)Ljava/io/File;
    move-result-object v0
    if-eqz v0, :merge_none
    invoke-static {{p0}}, {LG}MergeBackup;->dailyInfo(Landroid/content/Context;)Ljava/lang/String;
    move-result-object v1
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct {{v0}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, {esc("آخر لقطة: ")}
    invoke-virtual {{v0, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, "\\n\\n"
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, {esc("استعادة اللقطة تستبدل الإعدادات والتخطيط الحاليين.")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    new-instance v0, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v0, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v2, {esc("اللقطة اليومية")}
    invoke-virtual {{v0, v2}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    invoke-virtual {{v0, v1}}, Landroid/app/AlertDialog$Builder;->setMessage(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    new-instance v1, {LG}MergeBackup$DailyClick;
    const/4 v2, 0x0
    invoke-direct {{v1, p0, v2}}, {LG}MergeBackup$DailyClick;-><init>(Landroid/app/Activity;I)V
    const-string v2, {esc("استعادة اللقطة")}
    invoke-virtual {{v0, v2, v1}}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    new-instance v1, {LG}MergeBackup$DailyClick;
    const/4 v2, 0x1
    invoke-direct {{v1, p0, v2}}, {LG}MergeBackup$DailyClick;-><init>(Landroid/app/Activity;I)V
    const-string v2, {esc("حذف كل اللقطات")}
    invoke-virtual {{v0, v2, v1}}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    const-string v1, {esc("إلغاء")}
    const/4 v2, 0x0
    invoke-virtual {{v0, v1, v2}}, Landroid/app/AlertDialog$Builder;->setNeutralButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    invoke-virtual {{v0}}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;
    move-result-object v0
    return-void
    :merge_none
    const-string v0, {esc("لا توجد لقطة يومية بعد — ستُنشأ تلقائياً كل يوم")}
    invoke-static {{p0, v0}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    return-void
.end method

.method public static showConfirm(Landroid/app/Activity;)V
    .locals 8
    sget-object v0, {LG}MergeBackup;->pendingManifest:Lorg/json/JSONObject;
    sget-object v1, {LG}MergeBackup;->pendingPrefs:Lorg/json/JSONObject;
    sget-object v2, {LG}MergeBackup;->pendingFiles:Ljava/util/HashMap;
    const-string v3, {esc("غير معروف")}
    const-wide/16 v4, 0x0
    if-eqz v0, :merge_date_done
    const-string v4, "createdAt"
    const-wide/16 v5, 0x0
    invoke-virtual {{v0, v4, v5, v6}}, Lorg/json/JSONObject;->optLong(Ljava/lang/String;J)J
    move-result-wide v4
    const-wide/16 v6, 0x0
    cmp-long v6, v4, v6
    if-gtz v6, :merge_date_done
    new-instance v3, Ljava/text/SimpleDateFormat;
    const-string v6, "yyyy-MM-dd HH:mm"
    sget-object v7, Ljava/util/Locale;->US:Ljava/util/Locale;
    invoke-direct {{v3, v6, v7}}, Ljava/text/SimpleDateFormat;-><init>(Ljava/lang/String;Ljava/util/Locale;)V
    new-instance v6, Ljava/util/Date;
    invoke-direct {{v6, v4, v5}}, Ljava/util/Date;-><init>(J)V
    invoke-virtual {{v3, v6}}, Ljava/text/SimpleDateFormat;->format(Ljava/util/Date;)Ljava/lang/String;
    move-result-object v3
    :merge_date_done
    const/4 v4, 0x0
    if-eqz v1, :merge_count_prefs
    invoke-virtual {{v1}}, Lorg/json/JSONObject;->length()I
    move-result v4
    :merge_count_prefs
    const/4 v5, 0x0
    if-eqz v2, :merge_count_files
    invoke-interface {{v2}}, Ljava/util/HashMap;->size()I
    move-result v5
    :merge_count_files
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct {{v0}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v1, {esc("تاريخ النسخة: ")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0, v3}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, "\\n"
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, {esc("ملفات إعدادات: ")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0, v4}}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, "\\n"
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, {esc("صور وملفات مرفقة: ")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0, v5}}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, "\\n\\n"
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, {esc("سيتم استبدال الإعدادات والتخطيط الحاليين بالكامل. هذا الإجراء لا يمكن التراجع عنه.")}
    invoke-virtual {{v0, v1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    new-instance v0, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v0, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v2, {esc("استيراد نسخة احتياطية؟")}
    invoke-virtual {{v0, v2}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    invoke-virtual {{v0, v1}}, Landroid/app/AlertDialog$Builder;->setMessage(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    new-instance v1, {LG}MergeBackup$ConfirmClick;
    invoke-direct {{v1, p0}}, {LG}MergeBackup$ConfirmClick;-><init>(Landroid/app/Activity;)V
    const-string v2, {esc("استعادة الآن")}
    invoke-virtual {{v0, v2, v1}}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    new-instance v1, {LG}MergeBackup$CancelClick;
    invoke-direct {{v1, p0}}, {LG}MergeBackup$CancelClick;-><init>(Landroid/app/Activity;)V
    const-string v2, {esc("إلغاء")}
    invoke-virtual {{v0, v2, v1}}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    invoke-virtual {{v0}}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;
    move-result-object v0
    return-void
.end method

.method public static startApply(Landroid/app/Activity;)V
    .locals 3
    new-instance v0, {LG}MergeBackup$ApplyRun;
    invoke-direct {{v0, p0}}, {LG}MergeBackup$ApplyRun;-><init>(Landroid/app/Activity;)V
    new-instance v1, Ljava/lang/Thread;
    invoke-direct {{v1, v0}}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual {{v1}}, Ljava/lang/Thread;->start()V
    return-void
.end method

.method public static clearPending()V
    .locals 1
    const/4 v0, 0x0
    sput-object v0, {LG}MergeBackup;->pendingAct:Landroid/app/Activity;
    sput-object v0, {LG}MergeBackup;->pendingPrefs:Lorg/json/JSONObject;
    sput-object v0, {LG}MergeBackup;->pendingFiles:Ljava/util/HashMap;
    sput-object v0, {LG}MergeBackup;->pendingManifest:Lorg/json/JSONObject;
    return-void
.end method
"""

src = src + rest
open(path, 'w', encoding='utf-8').write(src)
print("MergeBackup completed, chars:", len(src))
