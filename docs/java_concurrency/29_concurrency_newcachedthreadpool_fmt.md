# newCachedThreadPool方法

可以通过调用`Executors`类的静态`newCachedThreadPool()`方法来获取缓存的线程池。

## 句法

```java
ExecutorService executor = Executors.newCachedThreadPool();
```

其中：

*   `newCachedThreadPool`方法创建一个具有可扩展线程池的执行器。
*   这样的执行器适合启动许多短期任务的应用程序。

## 例子

以下`TestThread`程序显示了`newCachedThreadPool`方法在基于线程的环境中的用法。

[现场演示](http://tpcg.io/dlXD0S)

```java
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;

public class TestThread {

    public static void main(final String[] arguments) throws InterruptedException {
        ExecutorService executor = Executors.newCachedThreadPool();

        // Cast the object to its class type
        ThreadPoolExecutor pool = (ThreadPoolExecutor) executor;

        //Stats before tasks execution
        System.out.println("Largest executions: "
            + pool.getLargestPoolSize());
        System.out.println("Maximum allowed threads: "
            + pool.getMaximumPoolSize());
        System.out.println("Current threads in pool: "
            + pool.getPoolSize());
        System.out.println("Currently executing threads: "
            + pool.getActiveCount());
        System.out.println("Total number of threads(ever scheduled): "
            + pool.getTaskCount());

        executor.submit(new Task());
        executor.submit(new Task());

        //Stats after tasks execution
        System.out.println("Core threads: " + pool.getCorePoolSize());
        System.out.println("Largest executions: "
            + pool.getLargestPoolSize());
        System.out.println("Maximum allowed threads: "
            + pool.getMaximumPoolSize());
        System.out.println("Current threads in pool: "
            + pool.getPoolSize());
        System.out.println("Currently executing threads: "
            + pool.getActiveCount());
        System.out.println("Total number of threads(ever scheduled): "
            + pool.getTaskCount());

        executor.shutdown();
    }

    static class Task implements Runnable {
        public void run() {
            try {
                Long duration = (long) (Math.random() * 5);
                System.out.println("Running Task! Thread Name: " +
                    Thread.currentThread().getName());
                TimeUnit.SECONDS.sleep(duration);
                System.out.println("Task Completed! Thread Name: " +
                    Thread.currentThread().getName());
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
    }
}
```

这将产生以下结果。

## 输出

```
Largest executions: 0
Maximum allowed threads: 2147483647
Current threads in pool: 0
Currently executing threads: 0
Total number of threads(ever scheduled): 0
Core threads: 0
Largest executions: 2
Maximum allowed threads: 2147483647
Current threads in pool: 2
Currently executing threads: 2
Total number of threads(ever scheduled): 2
Running Task! Thread Name: pool-1-thread-1
Running Task! Thread Name: pool-1-thread-2
Task Completed! Thread Name: pool-1-thread-2
Task Completed! Thread Name: pool-1-thread-1
```