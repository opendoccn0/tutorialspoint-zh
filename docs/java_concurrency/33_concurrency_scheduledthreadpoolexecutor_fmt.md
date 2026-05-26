# ScheduledThreadPoolExecutor 类

`java.util.concurrent.ScheduledThreadPoolExecutor` 是 `ThreadPoolExecutor` 的子类，还可以安排命令在给定的延迟后运行，或定期执行。

## ScheduledThreadPoolExecutor 方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `protected <V> RunnableScheduledFuture<V> decorateTask(Callable<V> callable, RunnableScheduledFuture<V> task)` 修改或替换用于执行可调用的任务。 |
| 2 | `protected <V> RunnableScheduledFuture<V> decorateTask(Runnable runnable, RunnableScheduledFuture<V> task)` 修改或替换用于执行可运行的任务。 |
| 3 | `void execute(Runnable command)` 以零所需延迟执行命令。 |
| 4 | `boolean getContinueExistingPeriodicTasksAfterShutdownPolicy()` 获取即使该执行器已关闭是否继续执行现有定期任务的策略。 |
| 5 | `boolean getExecuteExistingDelayedTasksAfterShutdownPolicy()` 获取即使该执行器已关闭也是否执行现有延迟任务的策略。 |
| 6 | `BlockingQueue<Runnable> getQueue()` 返回此执行器使用的任务队列。 |
| 7 | `boolean getRemoveOnCancelPolicy()` 获取有关取消的任务是否应在取消时立即从工作队列中删除的策略。 |
| 8 | `<V> ScheduledFuture<V> schedule(Callable<V> callable, long delay, TimeUnit unit)` 创建并执行在给定延迟后启用的 `ScheduledFuture`。 |
| 9 | `ScheduledFuture<?> schedule(Runnable command, long delay, TimeUnit unit)` 创建并执行在给定延迟后启用的一次性操作。 |
| 10 | `ScheduledFuture<?> scheduleAtFixedRate(Runnable command, long initialDelay, long period, TimeUnit unit)` 创建并执行一个周期性操作，该操作首先在给定的初始延迟后启用，然后在给定的时间段内启用；也就是说，执行将在 `initialDelay` 之后开始，然后是 `initialDelay+period`，然后是 `initialDelay + 2 * period`，依此类推。 |
| 11 | `ScheduledFuture<?> scheduleWithFixedDelay(Runnable command, long initialDelay, long delay, TimeUnit unit)` 创建并执行一个周期性操作，该操作在给定的初始延迟后首先启用，然后在一次执行终止和下一次执行开始之间具有给定的延迟。 |
| 12 | `void setContinueExistingPeriodicTasksAfterShutdownPolicy(boolean value)` 设置即使该执行器已关闭也是否继续执行现有定期任务的策略。 |
| 13 | `void setExecuteExistingDelayedTasksAfterShutdownPolicy(boolean value)` 设置即使该执行器已关闭也是否执行现有延迟任务的策略。 |
| 14 | `void setRemoveOnCancelPolicy(boolean value)` 设置取消任务时是否应立即从工作队列中删除的策略。 |
| 15 | `void shutdown()` 启动有序关闭，其中执行先前提交的任务，但不会接受新任务。 |
| 16 | `List<Runnable> shutdownNow()` 尝试停止所有正在执行的任务，停止正在等待的任务的处理，并返回正在等待执行的任务的列表。 |
| 17 | `<T> Future<T> submit(Callable<T> task)` 提交一个返回值的任务来执行，并返回一个表示任务待处理结果的 `Future`。 |
| 18 | `Future<?> submit(Runnable task)` 提交一个 `Runnable` 任务来执行并返回一个表示该任务的 `Future`。 |
| 19 | `<T> Future<T> submit(Runnable task, T result)` 提交一个 `Runnable` 任务来执行并返回一个表示该任务的 `Future`。 |

### 例子

以下 `TestThread` 程序显示了 `ScheduledThreadPoolExecutor` 接口在基于线程的环境中的用法。

[现场演示](http://tpcg.io/ZaZQSe)

```java
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledThreadPoolExecutor;
import java.util.concurrent.ScheduledFuture;
import java.util.concurrent.TimeUnit;

public class TestThread {

    public static void main(final String[] arguments) throws InterruptedException {
        final ScheduledThreadPoolExecutor scheduler =
            (ScheduledThreadPoolExecutor) Executors.newScheduledThreadPool(1);

        final ScheduledFuture<?> beepHandler =
            scheduler.scheduleAtFixedRate(new BeepTask(), 2, 2, TimeUnit.SECONDS);

        scheduler.schedule(new Runnable() {
            @Override
            public void run() {
                beepHandler.cancel(true);
                scheduler.shutdown();
            }
        }, 10, TimeUnit.SECONDS);
    }

    static class BeepTask implements Runnable {
        public void run() {
            System.out.println("beep");
        }
    }
}
```

这将产生以下结果。

### 输出

```
beep
beep
beep
beep
```