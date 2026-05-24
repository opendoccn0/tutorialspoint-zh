# Java 并发 - AtomicIntegerArray 类

* * *

java.util.concurrent.atomic.AtomicIntegerArray 类提供对底层 int 数组的操作，这些操作可以Atomics方式读写，并且还包含高级Atomics操作。AtomicIntegerArray 支持对底层 int 数组变量进行Atomics操作。它具有 get 和 set 方法，其工作方式类似于对易失性变量进行读取和写入。也就是说，集合与同一变量上的任何后续获取具有先发生关系。AtomicscompareAndSet方法也具有这些内存一致性特征。

## Atomics整数数组方法

以下是 AtomicIntegerArray 类中可用的重要方法的列表。

| 先生。 | 方法及说明 |
| 1 | **公共 int addAndGet(int i, int delta)**以Atomics方式将给定值添加到索引 i 处的元素。 |
| 2 | **公共布尔比较AndSet（int i，int Expect，int update）**如果当前值 == 预期值，则自动将位置 i 处的元素设置为给定的更新值。 |
| 3 | **公共 int decrementAndGet(int i)**以Atomics方式将索引 i 处的元素减一。 |
| 4 | **公共 int 获取（int i）**获取位置 i 处的当前值。 |
| 5 | **公共 int getAndAdd(int i, int delta)**以Atomics方式将给定值添加到索引 i 处的元素。 |
| 6 | **公共 int getAndDecrement(int i)**以Atomics方式将索引 i 处的元素减一。 |
| 7 | **公共 int getAndIncrement(int i)**以Atomics方式将索引 i 处的元素加一。 |
| 8 | **公共 int getAndSet(int i, int newValue)**以Atomics方式将位置 i 处的元素设置为给定值并返回旧值。 |
| 9 | **公共 int 增量AndGet(int i)**以Atomics方式将索引 i 处的元素加一。 |
| 10 | **公共无效lazySet（int i，int newValue）**最终将位置 i 处的元素设置为给定值。 |
| 11 | **公共 int 长度()**返回数组的长度。 |
| 12 | **公共无效集（int i，int newValue）**将位置 i 处的元素设置为给定值。 |
| 13 | **公共字符串 toString()**返回数组当前值的字符串表示形式。 |
| 14 | **公共布尔weakCompareAndSet（int i，int Expect，int update）**如果当前值 == 预期值，则自动将位置 i 处的元素设置为给定的更新值。 |

### 例子

以下 TestThread 程序显示了 AtomicIntegerArray 变量在基于线程的环境中的用法。

[*现场演示*](http://tpcg.io/f8tjDy) *```
import java.util.concurrent.atomic.AtomicIntegerArray;

public class TestThread {
   private static AtomicIntegerArray atomicIntegerArray = new AtomicIntegerArray(10);

   public static void main(final String[] arguments) throws InterruptedException {

      for (int i = 0; i<atomicIntegerArray.length(); i++) {
         atomicIntegerArray.set(i, 1);
      }

      Thread t1 = new Thread(new Increment());
      Thread t2 = new Thread(new Compare());
      t1.start();
      t2.start();

      t1.join();
      t2.join();

      System.out.println("Values: ");

      for (int i = 0; i<atomicIntegerArray.length(); i++) {
         System.out.print(atomicIntegerArray.get(i) + " ");
      }
   }

   static class Increment implements Runnable {

      public void run() {

         for(int i = 0; i<atomicIntegerArray.length(); i++) {
            int add = atomicIntegerArray.incrementAndGet(i);
            System.out.println("Thread " + Thread.currentThread().getId() 
               + ", index " +i + ", value: "+ add);
         }
      }
   }

   static class Compare implements Runnable {

      public void run() {

         for(int i = 0; i<atomicIntegerArray.length(); i++) {
            boolean swapped = atomicIntegerArray.compareAndSet(i, 2, 3);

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
Thread 10, index 0, value: 2
Thread 10, index 1, value: 2
Thread 10, index 2, value: 2
Thread 11, index 0, value: 3
Thread 10, index 3, value: 2
Thread 11, index 1, value: 3
Thread 11, index 2, value: 3
Thread 10, index 4, value: 2
Thread 11, index 3, value: 3
Thread 10, index 5, value: 2
Thread 10, index 6, value: 2
Thread 11, index 4, value: 3
Thread 10, index 7, value: 2
Thread 11, index 5, value: 3
Thread 10, index 8, value: 2
Thread 11, index 6, value: 3
Thread 10, index 9, value: 2
Thread 11, index 7, value: 3
Thread 11, index 8, value: 3
Thread 11, index 9, value: 3
Values:
3 3 3 3 3 3 3 3 3 3

```*