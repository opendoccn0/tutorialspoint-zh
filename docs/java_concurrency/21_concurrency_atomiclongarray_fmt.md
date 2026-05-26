# Java 并发 - AtomicLongArray 类

`java.util.concurrent.atomic.AtomicLongArray` 类提供对底层长数组的操作，这些操作可以以原子方式读写，并且还包含高级原子操作。`AtomicLongArray` 支持对底层长数组变量进行原子操作。它具有 `get` 和 `set` 方法，其工作方式类似于对易失性变量进行读取和写入。也就是说，集合与同一变量上的任何后续获取具有先发生关系。原子 `compareAndSet` 方法也具有这些内存一致性特征。

## 原子长数组方法

以下是 `AtomicLongArray` 类中可用的重要方法的列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `public long addAndGet(int i, long delta)` 以原子方式将给定值添加到索引 `i` 处的元素。 |
| 2 | `public boolean compareAndSet(int i, long expect, long update)` 如果当前值 == 预期值，则自动将位置 `i` 处的元素设置为给定的更新值。 |
| 3 | `public long decrementAndGet(int i)` 以原子方式将索引 `i` 处的元素减一。 |
| 4 | `public long get(int i)` 获取位置 `i` 处的当前值。 |
| 5 | `public long getAndAdd(int i, long delta)` 以原子方式将给定值添加到索引 `i` 处的元素。 |
| 6 | `public long getAndDecrement(int i)` 以原子方式将索引 `i` 处的元素减一。 |
| 7 | `public long getAndIncrement(int i)` 以原子方式将索引 `i` 处的元素加一。 |
| 8 | `public long getAndSet(int i, long newValue)` 以原子方式将位置 `i` 处的元素设置为给定值并返回旧值。 |
| 9 | `public long incrementAndGet(int i)` 以原子方式将索引 `i` 处的元素加一。 |
| 10 | `public void lazySet(int i, long newValue)` 最终将位置 `i` 处的元素设置为给定值。 |
| 11 | `public int length()` 返回数组的长度。 |
| 12 | `public void set(int i, long newValue)` 将位置 `i` 处的元素设置为给定值。 |
| 13 | `public String toString()` 返回数组当前值的字符串表示形式。 |
| 14 | `public boolean weakCompareAndSet(int i, long expect, long update)` 如果当前值 == 预期值，则自动将位置 `i` 处的元素设置为给定的更新值。 |

### 例子

以下 `TestThread` 程序显示了 `AtomicIntegerArray` 变量在基于线程的环境中的用法。

[现场演示](http://tpcg.io/AWmp7c)

```java
import java.util.concurrent.atomic.AtomicLongArray;

public class TestThread {
   private static AtomicLongArray atomicLongArray = new AtomicLongArray(10);

   public static void main(final String[] arguments) throws InterruptedException {

      for (int i = 0; i<atomicLongArray.length(); i++) {
         atomicLongArray.set(i, 1);
      }

      Thread t1 = new Thread(new Increment());
      Thread t2 = new Thread(new Compare());
      t1.start();
      t2.start();

      t1.join();
      t2.join();

      System.out.println("Values: ");

      for (int i = 0; i<atomicLongArray.length(); i++) {
         System.out.print(atomicLongArray.get(i) + " ");
      }
   }

   static class Increment implements Runnable {

      public void run() {

         for(int i = 0; i<atomicLongArray.length(); i++) {
            long add = atomicLongArray.incrementAndGet(i);
            System.out.println("Thread " + Thread.currentThread().getId() 
               + ", index " +i + ", value: "+ add);
         }
      }
   }

   static class Compare implements Runnable {

      public void run() {

         for(int i = 0; i<atomicLongArray.length(); i++) {
            boolean swapped = atomicLongArray.compareAndSet(i, 2, 3);

            if(swapped) {
               System.out.println("Thread " + Thread.currentThread().getId()
                  + ", index " +i + ", value: 3");
            }
         }
      }
   }
}
```

这将产生以下结果。

### 输出

```
Thread 9, index 0, value: 2
Thread 10, index 0, value: 3
Thread 9, index 1, value: 2
Thread 9, index 2, value: 2
Thread 9, index 3, value: 2
Thread 9, index 4, value: 2
Thread 10, index 1, value: 3
Thread 9, index 5, value: 2
Thread 10, index 2, value: 3
Thread 9, index 6, value: 2
Thread 10, index 3, value: 3
Thread 9, index 7, value: 2
Thread 10, index 4, value: 3
Thread 9, index 8, value: 2
Thread 9, index 9, value: 2
Thread 10, index 5, value: 3
Thread 10, index 6, value: 3
Thread 10, index 7, value: 3
Thread 10, index 8, value: 3
Thread 10, index 9, value: 3
Values: 
3 3 3 3 3 3 3 3 3 3
```