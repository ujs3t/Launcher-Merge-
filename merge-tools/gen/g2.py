import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class

LG = "Lcom/oclock/liquidglass/"

hidden = f"""
.class public final {LG}MergeHidden;
.super Ljava/lang/Object;

.field private static cachedFor:Ljava/lang/Object;
.field private static cachedResult:Ljava/util/List;
.field private static cachedVersion:I
.field private static version:I

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method private static prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    .locals 2
    const-string v0, "glass_home_v1"
    const/4 v1, 0x0
    invoke-virtual {{p0, v0, v1}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    return-object v0
.end method

.method public static hiddenSet(Landroid/content/Context;)Ljava/util/Set;
    .locals 5
    :merge_try_start
    invoke-static {{p0}}, {LG}MergeHidden;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v0
    const-string v1, "hidden_apps"
    invoke-static {{}}, Ljava/util/Collections;->emptySet()Ljava/util/Set;
    move-result-object v2
    invoke-interface {{v0, v1, v2}}, Landroid/content/SharedPreferences;->getStringSet(Ljava/lang/String;Ljava/util/Set;)Ljava/util/Set;
    move-result-object v0
    new-instance v1, Ljava/util/HashSet;
    invoke-direct {{v1, v0}}, Ljava/util/HashSet;-><init>(Ljava/util/Collection;)V
    :merge_try_end
    return-object v1
    :merge_catch
    move-exception v0
    new-instance v1, Ljava/util/HashSet;
    invoke-direct {{v1}}, Ljava/util/HashSet;-><init>()V
    return-object v1
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static isHidden(Landroid/content/Context;Ljava/lang/String;)Z
    .locals 2
    if-eqz p1, :merge_false
    invoke-static {{p0}}, {LG}MergeHidden;->hiddenSet(Landroid/content/Context;)Ljava/util/Set;
    move-result-object v0
    invoke-interface {{v0, p1}}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v0
    return v0
    :merge_false
    const/4 v0, 0x0
    return v0
.end method

.method public static setHidden(Landroid/content/Context;Ljava/lang/String;Z)V
    .locals 4
    if-eqz p1, :merge_done
    invoke-static {{p0}}, {LG}MergeHidden;->hiddenSet(Landroid/content/Context;)Ljava/util/Set;
    move-result-object v0
    if-nez p2, :merge_add
    invoke-interface {{v0, p1}}, Ljava/util/Set;->remove(Ljava/lang/Object;)Z
    move-result v1
    goto :merge_save
    :merge_add
    invoke-interface {{v0, p1}}, Ljava/util/Set;->add(Ljava/lang/Object;)Z
    move-result v1
    :merge_save
    invoke-static {{p0}}, {LG}MergeHidden;->prefs(Landroid/content/Context;)Landroid/content/SharedPreferences;
    move-result-object v1
    invoke-interface {{v1}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v1
    const-string v2, "hidden_apps"
    invoke-interface {{v1, v2, v0}}, Landroid/content/SharedPreferences$Editor;->putStringSet(Ljava/lang/String;Ljava/util/Set;)Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    invoke-interface {{v0}}, Landroid/content/SharedPreferences$Editor;->apply()V
    sget v0, {LG}MergeHidden;->version:I
    const/4 v1, 0x1
    add-int/2addr v0, v1
    sput v0, {LG}MergeHidden;->version:I
    const/4 v0, 0x0
    sput-object v0, {LG}MergeHidden;->cachedFor:Ljava/lang/Object;
    :merge_done
    return-void
.end method

.method public static filterApps(Landroid/content/Context;Ljava/util/List;)Ljava/util/List;
    .locals 8
    invoke-static {{p0}}, {LG}MergeHidden;->hiddenSet(Landroid/content/Context;)Ljava/util/Set;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/util/Set;->isEmpty()Z
    move-result v1
    if-nez v1, :merge_all
    sget-object v1, {LG}MergeHidden;->cachedFor:Ljava/lang/Object;
    if-ne p1, v1, :merge_build
    sget v1, {LG}MergeHidden;->cachedVersion:I
    sget v2, {LG}MergeHidden;->version:I
    if-ne v1, v2, :merge_build
    sget-object v0, {LG}MergeHidden;->cachedResult:Ljava/util/List;
    return-object v0
    :merge_build
    new-instance v1, Ljava/util/ArrayList;
    invoke-interface {{p1}}, Ljava/util/List;->size()I
    move-result v2
    invoke-direct {{v1, v2}}, Ljava/util/ArrayList;-><init>(I)V
    invoke-interface {{p1}}, Ljava/util/List;->iterator()Ljava/util/Iterator;
    move-result-object v2
    :merge_loop
    invoke-interface {{v2}}, Ljava/util/Iterator;->hasNext()Z
    move-result v3
    if-eqz v3, :merge_store
    invoke-interface {{v2}}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v3
    check-cast v3, {LG}LaunchableApp;
    invoke-virtual {{v3}}, {LG}LaunchableApp;->getComponent()Landroid/content/ComponentName;
    move-result-object v4
    if-eqz v4, :merge_keep
    invoke-virtual {{v4}}, Landroid/content/ComponentName;->getPackageName()Ljava/lang/String;
    move-result-object v4
    if-eqz v4, :merge_keep
    invoke-interface {{v0, v4}}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v4
    if-nez v4, :merge_loop
    :merge_keep
    invoke-interface {{v1, v3}}, Ljava/util/List;->add(Ljava/lang/Object;)Z
    move-result v3
    goto :merge_loop
    :merge_store
    sput-object p1, {LG}MergeHidden;->cachedFor:Ljava/lang/Object;
    sget v0, {LG}MergeHidden;->version:I
    sput v0, {LG}MergeHidden;->cachedVersion:I
    sput-object v1, {LG}MergeHidden;->cachedResult:Ljava/util/List;
    return-object v1
    :merge_all
    return-object p1
.end method

.method private static loadPin(Landroid/content/Context;)Ljava/lang/String;
    .locals 3
    :merge_try_start
    new-instance v0, {LG}StateStore;
    invoke-direct {{v0, p0}}, {LG}StateStore;-><init>(Landroid/content/Context;)V
    invoke-virtual {{v0}}, {LG}StateStore;->load(){LG}LockConfig;
    move-result-object v0
    if-eqz v0, :merge_null
    invoke-virtual {{v0}}, {LG}LockConfig;->getPasscodeEnabled()Z
    move-result v1
    if-eqz v1, :merge_null
    invoke-virtual {{v0}}, {LG}LockConfig;->getPasscodePin()Ljava/lang/String;
    move-result-object v0
    :merge_try_end
    return-object v0
    :merge_catch
    move-exception v0
    :merge_null
    const/4 v0, 0x0
    return-object v0
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static openAdmin(Landroid/app/Activity;)V
    .locals 5
    invoke-static {{p0}}, {LG}MergeHidden;->loadPin(Landroid/content/Context;)Ljava/lang/String;
    move-result-object v0
    if-nez v0, :merge_gate
    invoke-static {{p0}}, {LG}MergeHidden;->showAdmin(Landroid/app/Activity;)V
    return-void
    :merge_gate
    invoke-virtual {{v0}}, Ljava/lang/String;->length()I
    move-result v1
    if-eqz v1, :merge_direct
    new-instance v1, Landroid/widget/EditText;
    invoke-direct {{v1, p0}}, Landroid/widget/EditText;-><init>(Landroid/content/Context;)V
    const/4 v2, 0x2
    invoke-virtual {{v1, v2}}, Landroid/widget/EditText;->setInputType(I)V
    const-string v2, {esc("رمز قفل التطبيق")}
    invoke-virtual {{v1, v2}}, Landroid/widget/EditText;->setHint(Ljava/lang/CharSequence;)V
    new-instance v2, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v2, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v3, {esc("التطبيقات المخفية")}
    invoke-virtual {{v2, v3}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v2
    const-string v3, {esc("أدخل رمز القفل لمتابعة")}
    invoke-virtual {{v2, v3}}, Landroid/app/AlertDialog$Builder;->setMessage(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v2
    invoke-virtual {{v2, v1}}, Landroid/app/AlertDialog$Builder;->setView(Landroid/view/View;)Landroid/app/AlertDialog$Builder;
    move-result-object v2
    new-instance v3, {LG}MergeHidden$PinClick;
    invoke-direct {{v3, p0, v1, v0}}, {LG}MergeHidden$PinClick;-><init>(Landroid/app/Activity;Landroid/widget/EditText;Ljava/lang/String;)V
    const-string v4, {esc("فتح")}
    invoke-virtual {{v2, v4, v3}}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v2
    const-string v3, {esc("إلغاء")}
    const/4 v4, 0x0
    invoke-virtual {{v2, v3, v4}}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v2
    invoke-virtual {{v2}}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;
    move-result-object v2
    return-void
    :merge_direct
    invoke-static {{p0}}, {LG}MergeHidden;->showAdmin(Landroid/app/Activity;)V
    return-void
.end method

.method private static showAdmin(Landroid/app/Activity;)V
    .locals 12
    invoke-virtual {{p0}}, Landroid/content/Context;->getPackageManager()Landroid/content/pm/PackageManager;
    move-result-object v0
    new-instance v1, Landroid/content/Intent;
    const-string v2, "android.intent.action.MAIN"
    invoke-direct {{v1, v2}}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V
    const-string v2, "android.intent.category.LAUNCHER"
    invoke-virtual {{v1, v2}}, Landroid/content/Intent;->addCategory(Ljava/lang/String;)Landroid/content/Intent;
    move-result-object v1
    const/4 v2, 0x0
    invoke-virtual {{v0, v1, v2}}, Landroid/content/pm/PackageManager;->queryIntentActivities(Landroid/content/Intent;I)Ljava/util/List;
    move-result-object v1
    new-instance v2, {LG}MergeHidden$LabelCmp;
    invoke-direct {{v2, v0}}, {LG}MergeHidden$LabelCmp;-><init>(Landroid/content/pm/PackageManager;)V
    invoke-static {{v1, v2}}, Ljava/util/Collections;->sort(Ljava/util/List;Ljava/util/Comparator;)V
    invoke-interface {{v1}}, Ljava/util/List;->size()I
    move-result v2
    new-array v3, v2, [Ljava/lang/String;
    new-array v4, v2, [Ljava/lang/String;
    new-array v5, v2, [Z
    invoke-static {{p0}}, {LG}MergeHidden;->hiddenSet(Landroid/content/Context;)Ljava/util/Set;
    move-result-object v6
    const/4 v7, 0x0
    :merge_loop
    if-ge v7, v2, :merge_done_loop
    invoke-interface {{v1, v7}}, Ljava/util/List;->get(I)Ljava/lang/Object;
    move-result-object v8
    check-cast v8, Landroid/content/pm/ResolveInfo;
    invoke-virtual {{v8, v0}}, Landroid/content/pm/ResolveInfo;->loadLabel(Landroid/content/pm/PackageManager;)Ljava/lang/CharSequence;
    move-result-object v9
    invoke-interface {{v9}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v9
    aput-object v9, v3, v7
    iget-object v8, v8, Landroid/content/pm/ResolveInfo;->activityInfo:Landroid/content/pm/ActivityInfo;
    iget-object v9, v8, Landroid/content/pm/ActivityInfo;->packageName:Ljava/lang/String;
    aput-object v9, v4, v7
    invoke-interface {{v6, v9}}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v9
    aput-boolean v9, v5, v7
    const/4 v9, 0x1
    add-int/2addr v7, v9
    goto :merge_loop
    :merge_done_loop
    new-instance v0, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v0, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v1, {esc("التطبيقات المخفية")}
    invoke-virtual {{v0, v1}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    const-string v1, {esc("المخفي يختفي من درج التطبيقات وبحث Spotlight فقط. التطبيقات المثبتة على الشاشة الرئيسية تبقى في مكانها.")}
    invoke-virtual {{v0, v1}}, Landroid/app/AlertDialog$Builder;->setMessage(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    new-instance v1, {LG}MergeHidden$Toggle;
    invoke-direct {{v1, p0, v4}}, {LG}MergeHidden$Toggle;-><init>(Landroid/content/Context;[Ljava/lang/String;)V
    invoke-virtual {{v0, v3, v5, v1}}, Landroid/app/AlertDialog$Builder;->setMultiChoiceItems([Ljava/lang/CharSequence;[ZLandroid/content/DialogInterface$OnMultiChoiceClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    const-string v1, {esc("إغلاق")}
    const/4 v2, 0x0
    invoke-virtual {{v0, v1, v2}}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
    move-result-object v0
    invoke-virtual {{v0}}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;
    move-result-object v0
    return-void
.end method
"""
write_class("MergeHidden", hidden)

toggle = f"""
.class public final {LG}MergeHidden$Toggle;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnMultiChoiceClickListener;

.field private final ctx:Landroid/content/Context;
.field private final pkgs:[Ljava/lang/String;

.method public constructor <init>(Landroid/content/Context;[Ljava/lang/String;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeHidden$Toggle;->ctx:Landroid/content/Context;
    iput-object p2, p0, {LG}MergeHidden$Toggle;->pkgs:[Ljava/lang/String;
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;IZ)V
    .locals 3
    iget-object v0, p0, {LG}MergeHidden$Toggle;->pkgs:[Ljava/lang/String;
    aget-object v0, v0, p2
    iget-object v1, p0, {LG}MergeHidden$Toggle;->ctx:Landroid/content/Context;
    invoke-static {{v1, v0, p3}}, {LG}MergeHidden;->setHidden(Landroid/content/Context;Ljava/lang/String;Z)V
    return-void
.end method
"""
write_class("MergeHidden$Toggle", toggle)

pin_click = f"""
.class public final {LG}MergeHidden$PinClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final act:Landroid/app/Activity;
.field private final edit:Landroid/widget/EditText;
.field private final pin:Ljava/lang/String;

.method public constructor <init>(Landroid/app/Activity;Landroid/widget/EditText;Ljava/lang/String;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeHidden$PinClick;->act:Landroid/app/Activity;
    iput-object p2, p0, {LG}MergeHidden$PinClick;->edit:Landroid/widget/EditText;
    iput-object p3, p0, {LG}MergeHidden$PinClick;->pin:Ljava/lang/String;
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 4
    iget-object v0, p0, {LG}MergeHidden$PinClick;->edit:Landroid/widget/EditText;
    invoke-virtual {{v0}}, Landroid/widget/EditText;->getText()Landroid/text/Editable;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v0
    invoke-virtual {{v0}}, Ljava/lang/String;->trim()Ljava/lang/String;
    move-result-object v0
    iget-object v1, p0, {LG}MergeHidden$PinClick;->pin:Ljava/lang/String;
    invoke-virtual {{v0, v1}}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :merge_ok
    iget-object v0, p0, {LG}MergeHidden$PinClick;->act:Landroid/app/Activity;
    const-string v1, {esc("رمز غير صحيح")}
    invoke-static {{v0, v1}}, {LG}MergeApp;->toast(Landroid/content/Context;Ljava/lang/String;)V
    invoke-interface {{p1}}, Landroid/content/DialogInterface;->dismiss()V
    return-void
    :merge_ok
    invoke-interface {{p1}}, Landroid/content/DialogInterface;->dismiss()V
    iget-object v0, p0, {LG}MergeHidden$PinClick;->act:Landroid/app/Activity;
    invoke-static {{v0}}, {LG}MergeHidden;->showAdmin(Landroid/app/Activity;)V
    return-void
.end method
"""
write_class("MergeHidden$PinClick", pin_click)

label_cmp = f"""
.class public final {LG}MergeHidden$LabelCmp;
.super Ljava/lang/Object;
.implements Ljava/util/Comparator;

.field private final pm:Landroid/content/pm/PackageManager;

.method public constructor <init>(Landroid/content/pm/PackageManager;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeHidden$LabelCmp;->pm:Landroid/content/pm/PackageManager;
    return-void
.end method

.method public compare(Landroid/content/pm/ResolveInfo;Landroid/content/pm/ResolveInfo;)I
    .locals 4
    iget-object v0, p0, {LG}MergeHidden$LabelCmp;->pm:Landroid/content/pm/PackageManager;
    invoke-virtual {{p1, v0}}, Landroid/content/pm/ResolveInfo;->loadLabel(Landroid/content/pm/PackageManager;)Ljava/lang/CharSequence;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v1
    iget-object v0, p0, {LG}MergeHidden$LabelCmp;->pm:Landroid/content/pm/PackageManager;
    invoke-virtual {{p2, v0}}, Landroid/content/pm/ResolveInfo;->loadLabel(Landroid/content/pm/PackageManager;)Ljava/lang/CharSequence;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v2
    invoke-virtual {{v1, v2}}, Ljava/lang/String;->compareTo(Ljava/lang/String;)I
    move-result v0
    return v0
.end method

.method public bridge synthetic compare(Ljava/lang/Object;Ljava/lang/Object;)I
    .locals 1
    check-cast p1, Landroid/content/pm/ResolveInfo;
    check-cast p2, Landroid/content/pm/ResolveInfo;
    invoke-virtual {{p0, p1, p2}}, {LG}MergeHidden$LabelCmp;->compare(Landroid/content/pm/ResolveInfo;Landroid/content/pm/ResolveInfo;)I
    move-result v0
    return v0
.end method
"""
write_class("MergeHidden$LabelCmp", label_cmp)
print("g2 done")
