# AtomicReferenceArray 类

`java.util.concurrent.atomic.AtomicReferenceArray` 类提供对底层引用数组的操作，这些操作可以以原子方式读写，并且还包含高级原子操作。`AtomicReferenceArray` 支持对底层引用数组变量进行原子操作。它具有 `get` 和 `set` 方法，其工作方式类似于对易失性变量进行读取和写入。也就是说，集合与同一变量上的任何后续获取具有先发生关系。原子 `compareAndSet` 方法也具有这些内存一致性特征。

## AtomicReferenceArray 方法

以下是 `AtomicReferenceArray` 类中可用的重要方法的列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | **`public boolean compareAndSet(int i, E expect, E update)`** 如果当前值 == 预期值，则自动将位置 `i` 处的元素设置为给定的更新值。 |
| 2 | **`public E get(int i)`** 获取位置 `i` 处的当前值。 |
| 3 | **`public E getAndSet(int i, E newValue)`** 以原子方式将位置 `i` 处的元素设置为给定值并返回旧值。 |
| 4 | **`public void lazySet(int i, E newValue)`** 最终将位置 `i` 处的元素设置为给定值。 |
| 5 | **`public int length()`** 返回数组的长度。 |
| 6 | **`public void set(int i, E newValue)`** 将位置 `i` 处的元素设置为给定值。 |
| 7 | **`public String toString()`** 返回数组当前值的字符串表示形式。 |
| 8 | **`public boolean weakCompareAndSet(int i, E expect, E update)`** 如果当前值 == 预期值，则自动将位置 `i` 处的元素设置为给定的更新值。 |

### 例子

以下 `TestThread` 程序显示了 `AtomicReferenceArray` 变量在基于线程的环境中的用法。

[*现场演示*](http://tpcg.io/EItPWF)

```java
import java.util.concurrent.atomic.AtomicReferenceArray;

public class TestThread {
   private static String[] source = new String[10];
   private static AtomicReferenceArray<String> atomicReferenceArray 
      = new AtomicReferenceArray<String>(source);

   public static void main(final String[] arguments) throws InterruptedException {

      for (int i = 0; i < atomicReferenceArray.length(); i++) {
         atomicReferenceArray.set(i, "item-2");
      }

      Thread t1 = new Thread(new Increment());
      Thread t2 = new Thread(new Compare());
      t1.start();
      t2.start();

      t1.join();
      t2.join();		
   }

   static class Increment implements Runnable {
      public void run() {
         for(int i = 0; i < atomicReferenceArray.length(); i++) {
            String add = atomicReferenceArray.getAndSet(i,"item-"+ (i+1));
            System.out.println("Thread " + Thread.currentThread().getId() 
               + ", index " +i + ", value: "+ add);
         }
      }
   }

   static class Compare implements Runnable {
      public void run() {
         for(int i = 0; i < atomicReferenceArray.length(); i++) {
            System.out.println("Thread " + Thread.currentThread().getId() 
               + ", index " +i + ", value: "+ atomicReferenceArray.get(i));
            boolean swapped = atomicReferenceArray.compareAndSet(i, "item-2", "updated-item-2");
            System.out.println("Item swapped: " + swapped);

            if(swapped) {
               System.out.println("Thread " + Thread.currentThread().getId() 
                  + ", index " +i + ", updated-item-2");
            }
         }
      }
   }
}
```

这将产生以下结果。

### 输出

```
Thread 9, index 0, value: item-2
Thread 10, index 0, value: item-1
Item swapped: false
Thread 10, index 1, value: item-2
Item swapped: true
Thread 9, index 1, value: updated-item-2
Thread 10, index 1, updated-item-2
Thread 10, index 2, value: item-3
Item swapped: false
Thread 10, index 3, value: item-2
Item swapped: true
Thread 10, index 3, updated-item-2
Thread 10, index 4, value: item-2
Item swapped: true
Thread 10, index 4, updated-item-2
Thread 10, index 5, value: item-2
Item swapped: true
Thread 10, index 5, updated-item-2
Thread 10, index 6, value: item-2
Thread 9, index 2, value: item-2
Item swapped: true
Thread 9, index 3, value: updated-item-2
Thread 10, index 6, updated-item-2
Thread 10, index 7, value: item-2
Thread 9, index 4, value: updated-item-2
Item swapped: true
Thread 9, index 5, value: updated-item-2
Thread 10, index 7, updated-item-2
Thread 9, index 6, value: updated-item-2
Thread 10, index 8, value: item-2
Thread 9, index 7, value: updated-item-2
Item swapped: true
Thread 9, index 8, value: updated-item-2
Thread 10, index 8, updated-item-2
Thread 9, index 9, value: item-2
Thread 10, index 9, value: item-10
Item swapped: false
```