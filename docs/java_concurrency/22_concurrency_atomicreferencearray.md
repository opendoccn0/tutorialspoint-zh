# AtomicReferenceArray 类

* * *

java.util.concurrent.atomic.AtomicReferenceArray 类提供对底层引用数组的操作，这些操作可以Atomics方式读写，并且还包含高级Atomics操作。AtomicReferenceArray 支持对底层引用数组变量进行Atomics操作。它具有 get 和 set 方法，其工作方式类似于对易失性变量进行读取和写入。也就是说，集合与同一变量上的任何后续获取具有先发生关系。AtomicscompareAndSet方法也具有这些内存一致性特征。

## AtomicReferenceArray 方法

以下是 AtomicReferenceArray 类中可用的重要方法的列表。

| 先生。 | 方法及说明 |
| 1 | **公共布尔比较AndSet（int i，E期望，E更新）**如果当前值 == 预期值，则自动将位置 i 处的元素设置为给定的更新值。 |
| 2 | **公共 E get(int i)**获取位置 i 处的当前值。 |
| 3 | **公共 E getAndSet(int i, E newValue)**以Atomics方式将位置 i 处的元素设置为给定值并返回旧值。 |
| 4 | **公共无效lazySet（int i，E newValue）**最终将位置 i 处的元素设置为给定值。 |
| 5 | **公共 int 长度()**返回数组的长度。 |
| 6 | **公共无效集（int i，E newValue）**将位置 i 处的元素设置为给定值。 |
| 7 | **公共字符串 toString()**返回数组当前值的字符串表示形式。 |
| 8 | **公共布尔weakCompareAndSet（int i，E期望，E更新）**如果当前值 == 预期值，则自动将位置 i 处的元素设置为给定的更新值。 |

### 例子

以下 TestThread 程序显示了 AtomicReferenceArray 变量在基于线程的环境中的用法。

[*现场演示*](http://tpcg.io/EItPWF) *```
import java.util.concurrent.atomic.AtomicReferenceArray;

public class TestThread {
   private static String[] source = new String[10];
   private static AtomicReferenceArray<String> atomicReferenceArray 
      = new AtomicReferenceArray<String>(source);

   public static void main(final String[] arguments) throws InterruptedException {

      for (int i = 0; i<atomicReferenceArray.length(); i++) {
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

         for(int i = 0; i<atomicReferenceArray.length(); i++) {
            String add = atomicReferenceArray.getAndSet(i,"item-"+ (i+1));
            System.out.println("Thread " + Thread.currentThread().getId() 
               + ", index " +i + ", value: "+ add);
         }
      }
   }

   static class Compare implements Runnable {

      public void run() {

         for(int i = 0; i<atomicReferenceArray.length(); i++) {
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

```*