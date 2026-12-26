import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class

LG = "Lcom/oclock/liquidglass/"

note = f"""
.class public final {LG}MergeNote;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static text(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    .locals 4
    :merge_try_start
    const-string v0, "glass_home_widgets_v1"
    const/4 v1, 0x0
    invoke-virtual {{p0, v0, v1}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "note_"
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

.method public static save(Landroid/content/Context;Ljava/lang/String;Ljava/lang/String;)V
    .locals 4
    :merge_try_start
    const-string v0, "glass_home_widgets_v1"
    const/4 v1, 0x0
    invoke-virtual {{p0, v0, v1}}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    invoke-interface {{v0}}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct {{v1}}, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "note_"
    invoke-virtual {{v1, v2}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1, p1}}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual {{v1}}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    invoke-interface {{v0, v1, p2}}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    invoke-interface {{v0}}, Landroid/content/SharedPreferences$Editor;->apply()V
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static openEditor(Landroid/app/Activity;Ljava/lang/String;Landroid/view/View;)V
    .locals 7
    new-instance v0, Landroid/widget/EditText;
    invoke-direct {{v0, p0}}, Landroid/widget/EditText;-><init>(Landroid/content/Context;)V
    const/4 v1, 0x3
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setMinLines(I)V
    const v1, 0x20001
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setInputType(I)V
    invoke-static {{p0, p1}}, {LG}MergeNote;->text(Landroid/content/Context;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setText(Ljava/lang/CharSequence;)V
    invoke-virtual {{v0}}, Landroid/widget/EditText;->length()I
    move-result v1
    invoke-virtual {{v0, v1}}, Landroid/widget/EditText;->setSelection(I)V
    new-instance v1, Landroid/app/AlertDialog$Builder;
    invoke-direct {{v1, p0}}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V
    const-string v2, {esc("ملاحظة سريعة")}
    invoke-virtual {{v1, v2}}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    invoke-virtual {{v1, v0}}, Landroid/app/AlertDialog$Builder;->setView(Landroid/view/View;)Landroid/app/AlertDialog$Builder;
    move-result-object v1
    new-instance v2, {LG}MergeNote$SaveClick;
    invoke-direct {{v2, p0, p1, v0, p2}}, {LG}MergeNote$SaveClick;-><init>(Landroid/content/Context;Ljava/lang/String;Landroid/widget/EditText;Landroid/view/View;)V
    const-string v3, {esc("حفظ")}
    invoke-virtual {{v1, v3, v2}}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;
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
write_class("MergeNote", note)

save_click = f"""
.class public final {LG}MergeNote$SaveClick;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

.field private final ctx:Landroid/content/Context;
.field private final edit:Landroid/widget/EditText;
.field private final itemId:Ljava/lang/String;
.field private final view:Landroid/view/View;

.method public constructor <init>(Landroid/content/Context;Ljava/lang/String;Landroid/widget/EditText;Landroid/view/View;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeNote$SaveClick;->ctx:Landroid/content/Context;
    iput-object p2, p0, {LG}MergeNote$SaveClick;->itemId:Ljava/lang/String;
    iput-object p3, p0, {LG}MergeNote$SaveClick;->edit:Landroid/widget/EditText;
    iput-object p4, p0, {LG}MergeNote$SaveClick;->view:Landroid/view/View;
    return-void
.end method

.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 4
    iget-object v0, p0, {LG}MergeNote$SaveClick;->edit:Landroid/widget/EditText;
    invoke-virtual {{v0}}, Landroid/widget/EditText;->getText()Landroid/text/Editable;
    move-result-object v0
    invoke-interface {{v0}}, Ljava/lang/CharSequence;->toString()Ljava/lang/String;
    move-result-object v0
    iget-object v1, p0, {LG}MergeNote$SaveClick;->ctx:Landroid/content/Context;
    iget-object v2, p0, {LG}MergeNote$SaveClick;->itemId:Ljava/lang/String;
    invoke-static {{v1, v2, v0}}, {LG}MergeNote;->save(Landroid/content/Context;Ljava/lang/String;Ljava/lang/String;)V
    iget-object v0, p0, {LG}MergeNote$SaveClick;->view:Landroid/view/View;
    if-eqz v0, :merge_done
    invoke-virtual {{v0}}, Landroid/view/View;->invalidate()V
    :merge_done
    return-void
.end method
"""
write_class("MergeNote$SaveClick", save_click)
print("g3 done")
