import sys
sys.path.insert(0, '/tmp/work/gen')
from common import esc, write_class, cls

LG = "Lcom/oclock/liquidglass/"

# ---------------------------------------------------------------- MergeApp
merge_app = f"""
.class public final {LG}MergeApp;
.super Ljava/lang/Object;

.field public static activity:Landroid/app/Activity;
.field public static inited:Z

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static init(Landroid/app/Activity;)V
    .locals 2
    sput-object p0, {LG}MergeApp;->activity:Landroid/app/Activity;
    sget-boolean v0, {LG}MergeApp;->inited:Z
    if-nez v0, :merge_done
    const/4 v0, 0x1
    sput-boolean v0, {LG}MergeApp;->inited:Z
    invoke-static {{p0}}, {LG}MergeApp;->scheduleDaily(Landroid/content/Context;)V
    :merge_done
    return-void
.end method

.method private static scheduleDaily(Landroid/content/Context;)V
    .locals 4
    :merge_try_start
    invoke-static {{p0}}, Landroidx/work/WorkManager;->getInstance(Landroid/content/Context;)Landroidx/work/WorkManager;
    move-result-object v0
    new-instance v1, Landroidx/work/PeriodicWorkRequest$Builder;
    sget-object v2, {LG}MergeDailyWorker;->class:Ljava/lang/Class;
    const-wide/16 v3, 0x1
    # placeholder replaced below (wide regs need pair)
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method
"""
# The method above is intentionally replaced by a correct version below (wide register pair handling).
merge_app = f"""
.class public final {LG}MergeApp;
.super Ljava/lang/Object;

.field public static activity:Landroid/app/Activity;
.field public static inited:Z

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static init(Landroid/app/Activity;)V
    .locals 2
    sput-object p0, {LG}MergeApp;->activity:Landroid/app/Activity;
    sget-boolean v0, {LG}MergeApp;->inited:Z
    if-nez v0, :merge_done
    const/4 v0, 0x1
    sput-boolean v0, {LG}MergeApp;->inited:Z
    invoke-static {{p0}}, {LG}MergeApp;->scheduleDaily(Landroid/content/Context;)V
    :merge_done
    return-void
.end method

.method private static scheduleDaily(Landroid/content/Context;)V
    .locals 7
    :merge_try_start
    invoke-static/range {{p0 .. p0}}, Landroidx/work/WorkManager;->getInstance(Landroid/content/Context;)Landroidx/work/WorkManager;
    move-result-object v0
    new-instance v1, Landroidx/work/PeriodicWorkRequest$Builder;
    sget-object v2, {LG}MergeDailyWorker;->class:Ljava/lang/Class;
    const-wide/16 v3, 0x1
    sget-object v5, Ljava/util/concurrent/TimeUnit;->DAYS:Ljava/util/concurrent/TimeUnit;
    invoke-direct/range {{v1 .. v5}}, Landroidx/work/PeriodicWorkRequest$Builder;-><init>(Ljava/lang/Class;JLjava/util/concurrent/TimeUnit;)V
    invoke-virtual {{v1}}, Landroidx/work/PeriodicWorkRequest$Builder;->build()Landroidx/work/PeriodicWorkRequest;
    move-result-object v1
    const-string v2, "oclock_merge_daily"
    sget-object v3, Landroidx/work/ExistingPeriodicWorkPolicy;->KEEP:Landroidx/work/ExistingPeriodicWorkPolicy;
    invoke-virtual {{v0, v2, v3, v1}}, Landroidx/work/WorkManager;->enqueueUniquePeriodicWork(Ljava/lang/String;Landroidx/work/ExistingPeriodicWorkPolicy;Landroidx/work/PeriodicWorkRequest;)Landroidx/work/Operation;
    move-result-object v0
    :merge_try_end
    goto :merge_done
    :merge_catch
    move-exception v0
    :merge_done
    return-void
    .catch Ljava/lang/Throwable; {{:merge_try_start .. :merge_try_end}} :merge_catch
.end method

.method public static activityOf(Landroid/content/Context;)Landroid/app/Activity;
    .locals 3
    if-eqz p0, :merge_fb
    move-object v0, p0
    :merge_loop
    instance-of v1, v0, Landroid/app/Activity;
    if-nez v1, :merge_found
    instance-of v1, v0, Landroid/content/ContextWrapper;
    if-nez v1, :merge_wrap
    goto :merge_fb
    :merge_wrap
    check-cast v0, Landroid/content/ContextWrapper;
    invoke-virtual {{v0}}, Landroid/content/ContextWrapper;->getBaseContext()Landroid/content/Context;
    move-result-object v0
    if-eqz v0, :merge_fb
    goto :merge_loop
    :merge_found
    check-cast v0, Landroid/app/Activity;
    return-object v0
    :merge_fb
    sget-object v0, {LG}MergeApp;->activity:Landroid/app/Activity;
    return-object v0
.end method

.method public static toast(Landroid/content/Context;Ljava/lang/String;)V
    .locals 3
    if-eqz p0, :merge_done
    if-eqz p1, :merge_done
    invoke-virtual {{p0}}, Landroid/content/Context;->getApplicationContext()Landroid/content/Context;
    move-result-object v0
    if-eqz v0, :merge_ctx
    move-object p0, v0
    :merge_ctx
    const/4 v0, 0x0
    invoke-static {{p0, p1, v0}}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;
    move-result-object v0
    invoke-virtual {{v0}}, Landroid/widget/Toast;->show()V
    :merge_done
    return-void
.end method
"""
write_class("MergeApp", merge_app)

# ---------------------------------------------------------------- MergeUiRun
merge_ui_run = f"""
.class public final {LG}MergeUiRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;
.field private final mode:I
.field private final msg:Ljava/lang/String;

.method public constructor <init>(Landroid/app/Activity;Ljava/lang/String;I)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeUiRun;->act:Landroid/app/Activity;
    iput-object p2, p0, {LG}MergeUiRun;->msg:Ljava/lang/String;
    iput p3, p0, {LG}MergeUiRun;->mode:I
    return-void
.end method

.method public run()V
    .locals 3
    iget-object v0, p0, {LG}MergeUiRun;->act:Landroid/app/Activity;
    if-nez v0, :merge_done
    iget v1, p0, {LG}MergeUiRun;->mode:I
    if-eqz v1, :merge_toast
    invoke-virtual {{v0}}, Landroid/app/Activity;->recreate()V
    :merge_toast
    iget-object v1, p0, {LG}MergeUiRun;->msg:Ljava/lang/String;
    if-eqz v1, :merge_done
    invoke-virtual {{v0}}, Landroid/content/ContextWrapper;->getApplicationContext()Landroid/content/Context;
    move-result-object v2
    if-eqz v2, :merge_done
    const/4 v1, 0x0
    iget-object v2, p0, {LG}MergeUiRun;->msg:Ljava/lang/String;
    invoke-static {{v2, v1}}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;
    move-result-object v1
    invoke-virtual {{v1}}, Landroid/widget/Toast;->show()V
    :merge_done
    return-void
.end method
"""
# fix makeText arg order bug: (context, text, duration) -> v0=ctx needed; rewrite run() cleanly:
merge_ui_run = f"""
.class public final {LG}MergeUiRun;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;

.field private final act:Landroid/app/Activity;
.field private final mode:I
.field private final msg:Ljava/lang/String;

.method public constructor <init>(Landroid/app/Activity;Ljava/lang/String;I)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}MergeUiRun;->act:Landroid/app/Activity;
    iput-object p2, p0, {LG}MergeUiRun;->msg:Ljava/lang/String;
    iput p3, p0, {LG}MergeUiRun;->mode:I
    return-void
.end method

.method public run()V
    .locals 4
    iget-object v0, p0, {LG}MergeUiRun;->act:Landroid/app/Activity;
    if-nez v0, :merge_done
    iget v1, p0, {LG}MergeUiRun;->mode:I
    if-eqz v1, :merge_toast
    invoke-virtual {{v0}}, Landroid/app/Activity;->recreate()V
    :merge_toast
    iget-object v1, p0, {LG}MergeUiRun;->msg:Ljava/lang/String;
    if-eqz v1, :merge_done
    invoke-virtual {{v0}}, Landroid/content/ContextWrapper;->getApplicationContext()Landroid/content/Context;
    move-result-object v2
    if-eqz v2, :merge_done
    const/4 v3, 0x0
    invoke-static {{v2, v1, v3}}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;
    move-result-object v1
    invoke-virtual {{v1}}, Landroid/widget/Toast;->show()V
    :merge_done
    return-void
.end method
"""
write_class("MergeUiRun", merge_ui_run)

# ---------------------------------------------------------------- MergeDailyWorker
daily_worker = f"""
.class public {LG}MergeDailyWorker;
.super Landroidx/work/Worker;

.method public constructor <init>(Landroid/content/Context;Landroidx/work/WorkerParameters;)V
    .locals 1
    invoke-direct {{p1, p2}}, Landroidx/work/Worker;-><init>(Landroid/content/Context;Landroidx/work/WorkerParameters;)V
    return-void
.end method

.method public doWork()Landroidx/work/ListenableWorker$Result;
    .locals 2
    invoke-virtual {{p0}}, Landroidx/work/Worker;->getApplicationContext()Landroid/content/Context;
    move-result-object v0
    invoke-static {{v0}}, {LG}MergeBackup;->writeDaily(Landroid/content/Context;)Z
    move-result v0
    invoke-static {{}}, Landroidx/work/ListenableWorker$Result;->success()Landroidx/work/ListenableWorker$Result;
    move-result-object v0
    return-object v0
.end method
"""
write_class("MergeDailyWorker", daily_worker)

# ---------------------------------------------------------------- MergeCompass + Listener
compass = f"""
.class public final {LG}MergeCompass;
.super Ljava/lang/Object;

.field public static volatile azimuthDeg:F
.field private static listener:{LG}MergeCompass$Listener;
.field private static mgr:Landroid/hardware/SensorManager;
.field private static registered:Z

.method public constructor <init>()V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static declared-synchronized register(Landroid/content/Context;)V
    .locals 4
    sget-boolean v0, {LG}MergeCompass;->registered:Z
    if-nez v0, :merge_done
    const-string v0, "sensor"
    invoke-virtual {{p0, v0}}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object v0
    check-cast v0, Landroid/hardware/SensorManager;
    sput-object v0, {LG}MergeCompass;->mgr:Landroid/hardware/SensorManager;
    if-eqz v0, :merge_done
    new-instance v0, {LG}MergeCompass$Listener;
    invoke-direct {{v0}}, {LG}MergeCompass$Listener;-><init>()V
    sput-object v0, {LG}MergeCompass;->listener:{LG}MergeCompass$Listener;
    sget-object v0, {LG}MergeCompass;->mgr:Landroid/hardware/SensorManager;
    const/4 v1, 0x1
    invoke-virtual {{v0, v1}}, Landroid/hardware/SensorManager;->getDefaultSensor(I)Landroid/hardware/Sensor;
    move-result-object v1
    if-eqz v1, :merge_mag
    sget-object v2, {LG}MergeCompass;->listener:{LG}MergeCompass$Listener;
    const/4 v3, 0x3
    invoke-virtual {{v0, v2, v1, v3}}, Landroid/hardware/SensorManager;->registerListener(Landroid/hardware/SensorEventListener;Landroid/hardware/Sensor;I)Z
    move-result v2
    :merge_mag
    sget-object v0, {LG}MergeCompass;->mgr:Landroid/hardware/SensorManager;
    const/4 v1, 0x2
    invoke-virtual {{v0, v1}}, Landroid/hardware/SensorManager;->getDefaultSensor(I)Landroid/hardware/Sensor;
    move-result-object v1
    if-eqz v1, :merge_fin
    sget-object v2, {LG}MergeCompass;->listener:{LG}MergeCompass$Listener;
    const/4 v3, 0x3
    invoke-virtual {{v0, v2, v1, v3}}, Landroid/hardware/SensorManager;->registerListener(Landroid/hardware/SensorEventListener;Landroid/hardware/Sensor;I)Z
    move-result v2
    :merge_fin
    const/4 v0, 0x1
    sput-boolean v0, {LG}MergeCompass;->registered:Z
    :merge_done
    return-void
.end method

.method public static declared-synchronized unregister(Landroid/content/Context;)V
    .locals 3
    sget-boolean v0, {LG}MergeCompass;->registered:Z
    if-nez v0, :merge_done
    sget-object v0, {LG}MergeCompass;->mgr:Landroid/hardware/SensorManager;
    if-eqz v0, :merge_done
    sget-object v1, {LG}MergeCompass;->listener:{LG}MergeCompass$Listener;
    if-eqz v1, :merge_done
    invoke-virtual {{v0, v1}}, Landroid/hardware/SensorManager;->unregisterListener(Landroid/hardware/SensorEventListener;)V
    const/4 v0, 0x0
    sput-boolean v0, {LG}MergeCompass;->registered:Z
    const/4 v0, 0x0
    sput-object v0, {LG}MergeCompass;->listener:{LG}MergeCompass$Listener;
    :merge_done
    return-void
.end method
"""
write_class("MergeCompass", compass)

listener = f"""
.class public final {LG}MergeCompass$Listener;
.super Ljava/lang/Object;
.implements Landroid/hardware/SensorEventListener;

.field private accel:[F
.field private haveA:Z
.field private haveM:Z
.field private mag:[F
.field private orient:[F
.field private rot:[F

.method public constructor <init>()V
    .locals 2
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    const/4 v0, 0x3
    new-array v0, v0, [F
    iput-object v0, p0, {LG}MergeCompass$Listener;->accel:[F
    const/4 v0, 0x3
    new-array v0, v0, [F
    iput-object v0, p0, {LG}MergeCompass$Listener;->mag:[F
    const/16 v0, 0x9
    new-array v0, v0, [F
    iput-object v0, p0, {LG}MergeCompass$Listener;->rot:[F
    const/4 v0, 0x3
    new-array v0, v0, [F
    iput-object v0, p0, {LG}MergeCompass$Listener;->orient:[F
    return-void
.end method

.method public onAccuracyChanged(Landroid/hardware/Sensor;I)V
    .locals 1
    return-void
.end method

.method public onSensorChanged(Landroid/hardware/SensorEvent;)V
    .locals 7
    iget v0, p1, Landroid/hardware/SensorEvent;->type:I
    const/4 v1, 0x1
    if-ne v0, v1, :merge_check_mag
    iget-object v0, p1, Landroid/hardware/SensorEvent;->values:[F
    iget-object v1, p0, {LG}MergeCompass$Listener;->accel:[F
    const/4 v2, 0x0
    const/4 v3, 0x0
    const/4 v4, 0x3
    invoke-static {{v0, v2, v1, v3, v4}}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V
    const/4 v0, 0x1
    iput-boolean v0, p0, {LG}MergeCompass$Listener;->haveA:Z
    goto :merge_compute
    :merge_check_mag
    const/4 v1, 0x2
    if-ne v0, v1, :merge_done
    iget-object v0, p1, Landroid/hardware/SensorEvent;->values:[F
    iget-object v1, p0, {LG}MergeCompass$Listener;->mag:[F
    const/4 v2, 0x0
    const/4 v3, 0x0
    const/4 v4, 0x3
    invoke-static {{v0, v2, v1, v3, v4}}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V
    const/4 v0, 0x1
    iput-boolean v0, p0, {LG}MergeCompass$Listener;->haveM:Z
    :merge_compute
    iget-boolean v0, p0, {LG}MergeCompass$Listener;->haveA:Z
    if-eqz v0, :merge_done
    iget-boolean v0, p0, {LG}MergeCompass$Listener;->haveM:Z
    if-eqz v0, :merge_done
    iget-object v0, p0, {LG}MergeCompass$Listener;->rot:[F
    const/4 v1, 0x0
    iget-object v2, p0, {LG}MergeCompass$Listener;->accel:[F
    iget-object v3, p0, {LG}MergeCompass$Listener;->mag:[F
    invoke-static {{v0, v1, v2, v3}}, Landroid/hardware/SensorManager;->getRotationMatrix([F[F[F[F)Z
    move-result v0
    if-nez v0, :merge_done
    iget-object v0, p0, {LG}MergeCompass$Listener;->rot:[F
    iget-object v1, p0, {LG}MergeCompass$Listener;->orient:[F
    invoke-static {{v0, v1}}, Landroid/hardware/SensorManager;->getOrientation([F[F)F
    move-result v0
    const/high16 v1, 0x42b40000    # 57.29578f
    mul-float v0, v0, v1
    const/4 v1, 0x0
    cmpg-float v1, v0, v1
    if-gez v1, :merge_store
    const/high16 v1, 0x43b40000    # 360.0f
    add-float v0, v0, v1
    :merge_store
    sput v0, {LG}MergeCompass;->azimuthDeg:F
    :merge_done
    return-void
.end method
"""
write_class("MergeCompass$Listener", listener)

# ---------------------------------------------------------------- Lambdas
def lambda_class(name, call_desc):
    return f"""
.class public final {LG}{name};
.super Ljava/lang/Object;
.implements Lkotlin/jvm/functions/Function0;

.field private final host:Lcom/oclock/liquidglass/LauncherHomeView;

.method public constructor <init>(Lcom/oclock/liquidglass/LauncherHomeView;)V
    .locals 1
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, {LG}{name};->host:Lcom/oclock/liquidglass/LauncherHomeView;
    return-void
.end method

.method public invoke()Ljava/lang/Object;
    .locals 3
    iget-object v0, p0, {LG}{name};->host:Lcom/oclock/liquidglass/LauncherHomeView;
    invoke-virtual {{v0}}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v0
    invoke-static {{v0}}, {LG}MergeApp;->activityOf(Landroid/content/Context;)Landroid/app/Activity;
    move-result-object v0
    if-eqz v0, :merge_skip
    {call_desc}
    :merge_skip
    sget-object v0, Lkotlin/Unit;->INSTANCE:Lkotlin/Unit;
    return-object v0
.end method
"""

write_class("MergeLambdaBackup", lambda_class("MergeLambdaBackup",
    f"invoke-static {{v0}}, {LG}MergeBackup;->startExport(Landroid/app/Activity;)V"))
write_class("MergeLambdaRestore", lambda_class("MergeLambdaRestore",
    f"invoke-static {{v0}}, {LG}MergeBackup;->startImport(Landroid/app/Activity;)V"))
write_class("MergeLambdaDaily", lambda_class("MergeLambdaDaily",
    f"invoke-static {{v0}}, {LG}MergeBackup;->dailyDialog(Landroid/app/Activity;)V"))
write_class("MergeLambdaHidden", lambda_class("MergeLambdaHidden",
    f"invoke-static {{v0}}, {LG}MergeHidden;->openAdmin(Landroid/app/Activity;)V"))

print("g1 done")
