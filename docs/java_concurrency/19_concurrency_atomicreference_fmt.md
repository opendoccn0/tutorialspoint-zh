# Java 并发 - AtomicReference 类

`java.util.concurrent.atomic.AtomicReference` 类提供对可Atomics读写的底层对​​象引用的操作，并且还包含高级Atomics操作。`AtomicReference` 支持对底层对象引用变量进行Atomics操作。它具有 `get` 和 `set` 方法，其工作方式类似于对易失性变量进行读取和写入。也就是说，集合与同一变量上的任何后续获取具有先发生关系。Atomics `compareAndSet` 方法也具有这些内存一致性特征。

## Atomics引用方法

以下是 `AtomicReference` 类中可用的重要方法的列表。

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | `public boolean compareAndSet(V expect, V update)` 如果当前值 == 预期值，则自动将该值设置为给定的更新值。 |
| 2 | `public V get()` 返回当前值。 |
| 3 | `public V getAndSet(V newValue)` Atomics地设置为给定值并返回先前的值。 |
| 4 | `public void lazySet(V newValue)` 最终设置为给定值。 |
| 5 | `public void set(V newValue)` 无条件设置为给定值。 |
| 6 | `public String toString()` 返回当前值的字符串表示形式。 |
| 7 | `public boolean weakCompareAndSet(V expect, V update)` 如果当前值 == 预期值，则自动将该值设置为给定的更新值。 |

### 例子

以下 `TestThread` 程序显示了 `AtomicReference` 变量在基于线程的环境中的用法。

[现场演示](http://tpcg.io/mE3jSY)

```
import java.util.concurrent.atomic.AtomicReference;

public class TestThread {
   private static String message = "hello";
   private static AtomicReference<String> atomicReference;

   public static void main(final String[] arguments) throws InterruptedException {
      atomicReference = new AtomicReference<String>(message);

      new Thread("Thread 1") {
         public void run() {
            atomicReference.compareAndSet(message, "Thread 1");
            message = message.concat("-Thread 1!");
         };
      }.start();

      System.out.println("Message is: " + message);
      System.out.println("Atomic Reference of Message is: " + atomicReference.get());
   }
}
```

这将产生以下结果。

### 输出

```
Message is: hello
Atomic Reference of Message is: Thread 1
```