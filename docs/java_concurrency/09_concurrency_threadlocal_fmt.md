# Java并发-ThreadLocal类

ThreadLocal类用于创建只能由同一线程读写的线程局部变量。例如，如果两个线程正在访问引用相同 `threadLocal` 变量的代码，则每个线程将看不到其他线程对 `threadLocal` 变量所做的任何修改。

## 线程局部方法

以下是 `ThreadLocal` 类中可用的重要方法的列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `public T get()` 返回此线程局部变量的当前线程副本中的值。 |
| 2 | `protected T initialValue()` 返回此线程局部变量的当前线程的“初始值”。 |
| 3 | `public void remove()` 删除此线程局部变量的当前线程值。 |
| 4 | `public void set(T value)` 将此线程局部变量的当前线程副本设置为指定值。 |

## 例子

下面的 `TestThread` 程序演示了 `ThreadLocal` 类的一些方法。这里我们使用了两个计数器变量，一个是普通变量，另一个是`ThreadLocal`。

[现场演示](http://tpcg.io/znYq9Y)

```java
class RunnableDemo implements Runnable {
   int counter;
   ThreadLocal<Integer> threadLocalCounter = new ThreadLocal<Integer>();

   public void run() {
      counter++;

      if(threadLocalCounter.get() != null) {
         threadLocalCounter.set(threadLocalCounter.get().intValue() + 1);
      } else {
         threadLocalCounter.set(0);
      }
      System.out.println("Counter: " + counter);
      System.out.println("threadLocalCounter: " + threadLocalCounter.get());
   }
}

public class TestThread {

   public static void main(String args[]) {
      RunnableDemo commonInstance = new RunnableDemo();

      Thread t1 = new Thread(commonInstance);
      Thread t2 = new Thread(commonInstance);
      Thread t3 = new Thread(commonInstance);
      Thread t4 = new Thread(commonInstance);

      t1.start();
      t2.start();
      t3.start();
      t4.start();

      // wait for threads to end
      try {
         t1.join();
         t2.join();
         t3.join();
         t4.join();
      } catch (Exception e) {
         System.out.println("Interrupted");
      }
   }
}
```

这将产生以下结果。

### 输出

```
Counter: 1
threadLocalCounter: 0
Counter: 2
threadLocalCounter: 0
Counter: 3
threadLocalCounter: 0
Counter: 4
threadLocalCounter: 0
```

您可以看到每个线程的 `counter` 值都会增加，但每个线程的 `threadLocalCounter` 保持为 0。