# Java 并发 - ReadWriteLock 接口

`java.util.concurrent.locks.ReadWriteLock` 接口允许多个线程同时读取，但一次只有一个线程可以写入。

*   **读锁** - 如果没有线程锁定 `ReadWriteLock` 进行写入，则多个线程可以访问读锁。
*   **写锁** - 如果没有线程正在读取或写入，则一个线程可以访问写锁。

## 锁定方法

以下是 `Lock` 类中可用的重要方法的列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `public Lock readLock()` 返回用于读取的锁。 |
| 2 | `public Lock writeLock()` 返回用于写入的锁。 |

### 例子

以下 `TestThread` 程序演示了 `ReadWriteLock` 接口的这些方法。这里我们使用 `readLock()` 来获取读锁，使用 `writeLock()` 来获取写锁。[现场演示](http://tpcg.io/TlvvSz)

```java
import java.util.concurrent.locks.ReentrantReadWriteLock;

public class TestThread {
   private static final ReentrantReadWriteLock lock = new ReentrantReadWriteLock(true);
   private static String message = "a";

   public static void main(String[] args) throws InterruptedException {
      Thread t1 = new Thread(new WriterA());
      t1.setName("Writer A");

      Thread t2 = new Thread(new WriterB());
      t2.setName("Writer B");

      Thread t3 = new Thread(new Reader());
      t3.setName("Reader");
      t1.start();
      t2.start();
      t3.start();
      t1.join();
      t2.join();
      t3.join();
   }

   static class Reader implements Runnable {
      public void run() {
         if(lock.isWriteLocked()) {
            System.out.println("Write Lock Present.");
         }
         lock.readLock().lock();

         try {
            Long duration = (long) (Math.random() * 10000);
            System.out.println(Thread.currentThread().getName()
               + "  Time Taken " + (duration / 1000) + " seconds.");
            Thread.sleep(duration);
         } catch (InterruptedException e) {
            e.printStackTrace();
         } finally {
            System.out.println(Thread.currentThread().getName() +": "+ message );
            lock.readLock().unlock();
         }
      }
   }

   static class WriterA implements Runnable {
      public void run() {
         lock.writeLock().lock();

         try {
            Long duration = (long) (Math.random() * 10000);
            System.out.println(Thread.currentThread().getName()
               + "  Time Taken " + (duration / 1000) + " seconds.");
            Thread.sleep(duration);
         } catch (InterruptedException e) {
            e.printStackTrace();
         } finally {
            message = message.concat("a");
            lock.writeLock().unlock();
         }
      }
   }

   static class WriterB implements Runnable {
      public void run() {
         lock.writeLock().lock();

         try {
            Long duration = (long) (Math.random() * 10000);
            System.out.println(Thread.currentThread().getName()
               + "  Time Taken " + (duration / 1000) + " seconds.");
            Thread.sleep(duration);
         } catch (InterruptedException e) {
            e.printStackTrace();
         } finally {
            message = message.concat("b");
            lock.writeLock().unlock();
         }
      }
   }
}
```

这将产生以下结果。

### 输出

```
Writer A  Time Taken 6 seconds.
Write Lock Present.
Writer B  Time Taken 2 seconds.
Reader  Time Taken 0 seconds.
Reader: aab
```