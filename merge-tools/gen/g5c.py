import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class

LG = "Lcom/oclock/liquidglass/"

export_run = f"""
.class public final {LG}MergeBackup$ExportRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;
.field private final uri:Landroid/net/Uri;

.method public constructor <init>(Landroid/app/Activity;Landroid/net/Uri;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    iput-object p2, p0, {LG}MergeBackup$ExportRun;->uri:Landroid/net/Uri;
    return-void
.end method

.method public run()V
    .locals 12
    const/4 v0, 0x0
    const/4 v1, 0x0
    :merge_try_start
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    iget-object v3, p0, {LG}MergeBackup$ExportRun;->uri:Landroid/net/Uri;
    invoke-virtual {{v2}}, Landroid/app/Activity;->getContentResolver()Landroid/content/ContentResolver;
    move-result-object v4
    const-string v5, "wt"
    invoke-virtual {{v4, v3, v5}}, Landroid/content/ContentResolver;->openOutputStream(Landroid/net/Uri;Ljava/lang/String;)Ljava/io/OutputStream;
    move-result-object v0
    if-eqz v0, :merge_fail_cleanup
    new-instance v1, Ljava/util/zip/ZipOutputStream;
    invoke-direct {{v1, v0}}, Ljava/util/zip/ZipOutputStream;-><init>(Ljava/io/OutputStream;)V
    const/4 v3, 0x0
    sput v3, {LG}MergeBackup;->sFiles:I
    const-wide/16 v3, 0x0
    sput-wide v3, {LG}MergeBackup;->sBytes:J
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    invoke-static {{v2}}, {LG}MergeBackup;->collectPrefs(Landroid/content/Context;)Lorg/json/JSONObject;
    move-result-object v3
    invoke-virtual {{v3}}, Lorg/json/JSONObject;->toString()Ljava/lang/String;
    move-result-object v3
    const-string v4, "UTF-8"
    invoke-virtual {{v3, v4}}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B
    move-result-object v3
    const-string v4, "prefs.json"
    invoke-static {{v1, v4, v3}}, {LG}MergeBackup;->addZipEntry(Ljava/util/zip/ZipOutputStream;Ljava/lang/String;[B)V
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    invoke-static {{v2, v1}}, {LG}MergeBackup;->collectFiles(Landroid/content/Context;Ljava/util/zip/ZipOutputStream;)V
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    sget v3, {LG}MergeBackup;->sFiles:I
    sget-wide v4, {LG}MergeBackup;->sBytes:J
    invoke-static {{v2, v3, v4, v5}}, {LG}MergeBackup;->buildManifest(Landroid/content/Context;IJ)Lorg/json/JSONObject;
    move-result-object v2
    invoke-virtual {{v2}}, Lorg/json/JSONObject;->toString()Ljava/lang/String;
    move-result-object v2
    const-string v3, "UTF-8"
    invoke-virtual {{v2, v3}}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B
    move-result-object v2
    const-string v3, "manifest.json"
    invoke-static {{v1, v3, v2}}, {LG}MergeBackup;->addZipEntry(Ljava/util/zip/ZipOutputStream;Ljava/lang/String;[B)V
    invoke-static {{v1}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    invoke-static {{v0}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    :merge_try_end
    goto :merge_ok
    :merge_catch
    move-exception v2
    :merge_fail_cleanup
    invoke-static {{v1}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    invoke-static {{v0}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    const-string v3, {esc("فشل إنشاء النسخة الاحتياطية")}
    const/4 v4, 0x0
    new-instance v5, {LG}MergeUiRun;
    invoke-direct {{v5, v2, v3, v4}}, {LG}MergeUiRun;-><init>(Landroid/app/Activity;Ljava/lang/String;I)V
    invoke-virtual {{v2, v5}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    return-void
    :merge_ok
    iget-object v2, p0, {LG}MergeBackup$ExportRun;->act:Landroid/app/Activity;
    const-string v3, {esc("تم إنشاء النسخة الاحتياطية بنجاح")}
    const/4 v4, 0x0
    new-instance v5, {LG}MergeUiRun;
    invoke-direct {{v5, v2, v3, v4}}, {LG}MergeUiRun;-><init>(Landroid/app/Activity;Ljava/lang/String;I)V
    invoke-virtual {{v2, v5}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method
"""
write_class("MergeBackup$ExportRun", export_run)

import_run = f"""
.class public final {LG}MergeBackup$ImportRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;
.field private final uri:Landroid/net/Uri;

.method public constructor <init>(Landroid/app/Activity;Landroid/net/Uri;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ImportRun;->act:Landroid/app/Activity;
    iput-object p2, p0, {LG}MergeBackup$ImportRun;->uri:Landroid/net/Uri;
    return-void
.end method

.method public run()V
    .locals 15
    iget-object v0, p0, {LG}MergeBackup$ImportRun;->act:Landroid/app/Activity;
    iget-object v1, p0, {LG}MergeBackup$ImportRun;->uri:Landroid/net/Uri;
    const/4 v2, 0x0
    const/4 v3, 0x0
    const/4 v4, 0x0
    const/4 v5, 0x0
    new-instance v6, Ljava/util/HashMap;
    invoke-direct {{v6}}, Ljava/util/HashMap;-><init>()V
    const/4 v7, 0x0
    const/4 v8, 0x0
    const-string v12, {esc("فشلت قراءة النسخة — ملف تالف؟")}
    :merge_try_start
    invoke-virtual {{v0}}, Landroid/app/Activity;->getContentResolver()Landroid/content/ContentResolver;
    move-result-object v13
    invoke-virtual {{v13, v1}}, Landroid/content/ContentResolver;->openInputStream(Landroid/net/Uri;)Ljava/io/InputStream;
    move-result-object v2
    if-eqz v2, :merge_fail_cleanup
    new-instance v3, Ljava/util/zip/ZipInputStream;
    invoke-direct {{v3, v2}}, Ljava/util/zip/ZipInputStream;-><init>(Ljava/io/InputStream;)V
    :merge_loop
    invoke-virtual {{v3}}, Ljava/util/zip/ZipInputStream;->getNextEntry()Ljava/util/zip/ZipEntry;
    move-result-object v10
    if-eqz v10, :merge_after_loop
    const/4 v13, 0x1
    add-int/2addr v7, v13
    const/16 v13, 0x258
    if-le v7, v13, :merge_entry_ok
    const-string v12, {esc("النسخة تحتوي ملفات كثيرة جداً")}
    goto :merge_fail_cleanup
    :merge_entry_ok
    invoke-virtual {{v10}}, Ljava/util/zip/ZipEntry;->getName()Ljava/lang/String;
    move-result-object v9
    const-string v13, ".."
    invoke-virtual {{v9, v13}}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I
    move-result v13
    if-ltz v13, :merge_next_entry
    const-string v13, "manifest.json"
    invoke-virtual {{v13, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v13
    if-nez v13, :merge_read_manifest
    const-string v13, "prefs.json"
    invoke-virtual {{v13, v9}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v13
    if-nez v13, :merge_read_prefs
    const-string v13, "files/"
    invoke-virtual {{v9, v13}}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z
    move-result v13
    if-nez v13, :merge_read_file
    const-string v13, "cache/"
    invoke-virtual {{v9, v13}}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z
    move-result v13
    if-eqz v13, :merge_next_entry
    :merge_read_file
    const v13, 0x4000000
    invoke-static {{v3, v13}}, {LG}MergeBackup;->readCappedAll(Ljava/io/InputStream;I)[B
    move-result-object v11
    if-eqz v11, :merge_next_entry
    array-length v13, v11
    add-int/2addr v8, v13
    const v13, 0x9600000
    if-le v8, v13, :merge_store_file
    const-string v12, {esc("النسخة كبيرة جداً")}
    goto :merge_fail_cleanup
    :merge_store_file
    invoke-interface {{v6, v9, v11}}, Ljava/util/HashMap;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    move-result-object v11
    goto :merge_next_entry
    :merge_read_manifest
    const v13, 0x100000
    invoke-static {{v3, v13}}, {LG}MergeBackup;->readCappedAll(Ljava/io/InputStream;I)[B
    move-result-object v11
    if-eqz v11, :merge_next_entry
    const-string v13, "UTF-8"
    new-instance v5, Ljava/lang/String;
    invoke-direct {{v5, v11, v13}}, Ljava/lang/String;-><init>([BLjava/lang/String;)V
    new-instance v5, Lorg/json/JSONObject;
    invoke-direct {{v5, v5}}, Lorg/json/JSONObject;-><init>(Ljava/lang/String;)V
    goto :merge_next_entry
    :merge_read_prefs
    const v13, 0x1000000
    invoke-static {{v3, v13}}, {LG}MergeBackup;->readCappedAll(Ljava/io/InputStream;I)[B
    move-result-object v11
    if-eqz v11, :merge_next_entry
    const-string v13, "UTF-8"
    new-instance v4, Ljava/lang/String;
    invoke-direct {{v4, v11, v13}}, Ljava/lang/String;-><init>([BLjava/lang/String;)V
    new-instance v4, Lorg/json/JSONObject;
    invoke-direct {{v4, v4}}, Lorg/json/JSONObject;-><init>(Ljava/lang/String;)V
    :merge_next_entry
    invoke-virtual {{v3}}, Ljava/util/zip/ZipInputStream;->closeEntry()V
    goto :merge_loop
    :merge_after_loop
    invoke-static {{v3}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    invoke-static {{v2}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    if-eqz v4, :merge_missing_prefs
    if-eqz v5, :merge_missing_manifest
    const-string v13, "format"
    invoke-virtual {{v5, v13}}, Lorg/json/JSONObject;->optString(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v13
    const-string v14, "oclock-backup"
    invoke-virtual {{v14, v13}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v13
    if-eqz v13, :merge_bad_format
    sput-object v0, {LG}MergeBackup;->pendingAct:Landroid/app/Activity;
    sput-object v4, {LG}MergeBackup;->pendingPrefs:Lorg/json/JSONObject;
    sput-object v6, {LG}MergeBackup;->pendingFiles:Ljava/util/HashMap;
    sput-object v5, {LG}MergeBackup;->pendingManifest:Lorg/json/JSONObject;
    new-instance v4, {LG}MergeBackup$ShowConfirm;
    invoke-direct {{v4, v0}}, {LG}MergeBackup$ShowConfirm;-><init>(Landroid/app/Activity;)V
    invoke-virtual {{v0, v4}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    :merge_try_end
    goto :merge_done_ok
    goto :merge_missing_prefs
    :merge_missing_prefs
    const-string v12, {esc("النسخة ناقصة: ملف الإعدادات مفقود")}
    goto :merge_fail_toast
    :merge_missing_manifest
    const-string v12, {esc("النسخة ناقصة: البيان مفقود")}
    goto :merge_fail_toast
    :merge_bad_format
    const-string v12, {esc("صيغة نسخة غير معروفة")}
    :merge_fail_toast
    const/4 v13, 0x0
    new-instance v14, {LG}MergeUiRun;
    invoke-direct {{v14, v0, v12, v13}}, {LG}MergeUiRun;-><init>(Landroid/app/Activity;Ljava/lang/String;I)V
    invoke-virtual {{v0, v14}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    return-void
    :merge_catch
    move-exception v13
    :merge_fail_cleanup
    invoke-static {{v3}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    invoke-static {{v2}}, {LG}MergeBackup;->closeQuietly(Ljava/io/Closeable;)V
    goto :merge_fail_toast
    :merge_done_ok
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method
"""
write_class("MergeBackup$ImportRun", import_run)

show_confirm = f"""
.class public final {LG}MergeBackup$ShowConfirm;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ShowConfirm;->act:Landroid/app/Activity;
    return-void
.end method

.method public run()V
    .locals 2
    iget-object v0, p0, {LG}MergeBackup$ShowConfirm;->act:Landroid/app/Activity;
    invoke-static {{v0}}, {LG}MergeBackup;->showConfirm(Landroid/app/Activity;)V
    return-void
.end method
"""
write_class("MergeBackup$ShowConfirm", show_confirm)

confirm_click = f"""
.class public final {LG}MergeBackup$ConfirmClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ConfirmClick;->act:Landroid/app/Activity;
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 3
    iget-object v0, p0, {LG}MergeBackup$ConfirmClick;->act:Landroid/app/Activity;
    const-string v1, {esc("جارٍ تطبيق الاستعادة…")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    invoke-static {{v0}}, {LG}MergeBackup;->startApply(Landroid/app/Activity;)V
    return-void
.end method
"""
write_class("MergeBackup$ConfirmClick", confirm_click)

cancel_click = f"""
.class public final {LG}MergeBackup$CancelClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$CancelClick;->act:Landroid/app/Activity;
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 3
    invoke-static {{}}, {LG}MergeBackup;->clearPending()V
    iget-object v0, p0, {LG}MergeBackup$CancelClick;->act:Landroid/app/Activity;
    const-string v1, {esc("أُلغيت الاستعادة")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    return-void
.end method
"""
write_class("MergeBackup$CancelClick", cancel_click)

apply_run = f"""
.class public final {LG}MergeBackup$ApplyRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ApplyRun;->act:Landroid/app/Activity;
    return-void
.end method

.method public run()V
    .locals 4
    iget-object v0, p0, {LG}MergeBackup$ApplyRun;->act:Landroid/app/Activity;
    sget-object v1, {LG}MergeBackup;->pendingPrefs:Lorg/json/JSONObject;
    sget-object v2, {LG}MergeBackup;->pendingFiles:Ljava/util/HashMap;
    invoke-static {{v0, v1, v2}}, {LG}MergeBackup;->applyAll(Landroid/app/Activity;Lorg/json/JSONObject;Ljava/util/HashMap;)V
    invoke-static {{}}, {LG}MergeBackup;->clearPending()V
    return-void
.end method
"""
write_class("MergeBackup$ApplyRun", apply_run)

daily_click = f"""
.class public final {LG}MergeBackup$DailyClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final act:Landroid/app/Activity;
.field private final mode:I

.method public constructor <init>(Landroid/app/Activity;I)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$DailyClick;->act:Landroid/app/Activity;
    iput p2, p0, {LG}MergeBackup$DailyClick;->mode:I
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 5
    iget-object v0, p0, {LG}MergeBackup$DailyClick;->act:Landroid/app/Activity;
    iget v1, p0, {LG}MergeBackup$DailyClick;->mode:I
    if-nez v1, :merge_delete
    const-string v1, {esc("جارٍ تطبيق اللقطة اليومية…")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    new-instance v1, {LG}MergeBackup$ApplyDailyRun;
    invoke-direct {{v1, v0}}, {LG}MergeBackup$ApplyDailyRun;-><init>(Landroid/app/Activity;)V
    new-instance v2, Ljava/lang/Thread;
    invoke-direct {{v2, v1}}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual {{v2}}, Ljava/lang/Thread;->start()V
    return-void
    :merge_delete
    invoke-static {{v0}}, {LG}MergeBackup;->deleteDailies(Landroid/content/Context;)V
    const-string v1, {esc("تم حذف اللقطات اليومية")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    return-void
.end method
"""
write_class("MergeBackup$DailyClick", daily_click)

apply_daily = f"""
.class public final {LG}MergeBackup$ApplyDailyRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeBackup$ApplyDailyRun;->act:Landroid/app/Activity;
    return-void
.end method

.method public run()V
    .locals 5
    iget-object v0, p0, {LG}MergeBackup$ApplyDailyRun;->act:Landroid/app/Activity;
    invoke-static {{v0}}, {LG}MergeBackup;->readDailyLatest(Landroid/content/Context;)Lorg/json/JSONObject;
    move-result-object v1
    if-eqz v1, :merge_fail_ui
    const/4 v2, 0x0
    invoke-static {{v0, v1, v2}}, {LG}MergeBackup;->applyAll(Landroid/app/Activity;Lorg/json/JSONObject;Ljava/util/HashMap;)V
    return-void
    :merge_fail_ui
    const-string v1, {esc("لا توجد لقطة يومية صالحة للاستعادة")}
    const/4 v2, 0x0
    new-instance v3, {LG}MergeUiRun;
    invoke-direct {{v3, v0, v1, v2}}, {LG}MergeUiRun;-><init>(Landroid/app/Activity;Ljava/lang/String;I)V
    invoke-virtual {{v0, v3}}, Landroid/app/Activity;->runOnUiThread(Ljava/lang/Runnable;)V
    return-void
.end method
"""
write_class("MergeBackup$ApplyDailyRun", apply_daily)
print("g5c done")
