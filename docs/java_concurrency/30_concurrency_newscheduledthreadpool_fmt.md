# newScheduledThreadPool 方法

可以通过调用`Executors`类的静态`newScheduledThreadPool()`方法来获取调度线程池。

## 句法

```java
ExecutorService executor = Executors.newScheduledThreadPool(1);
```

## 例子

以下`TestThread`程序显示了`newScheduledThreadPool`方法在基于线程的环境中的用法。

[现场演示](http://tpcg.io/tVobQg)

```java
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.ScheduledFuture;
import java.util.concurrent.TimeUnit;

public class TestThread {

    public static void main(final String[] arguments) throws InterruptedException {
        final ScheduledExecutorService scheduler = Executors.newScheduledThreadPool(1);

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

## 输出

```
beep
beep
beep
beep
```