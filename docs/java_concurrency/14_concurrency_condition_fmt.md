# Java 并发 - 条件接口

`java.util.concurrent.locks.Condition` 接口提供了线程暂停其执行的能力，直到给定的条件为真。`Condition` 对象必须绑定到 `Lock` 并使用 `newCondition()` 方法获取。

## 条件方法

以下是 `Condition` 类中可用的重要方法的列表。

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | `公共无效等待()` 导致当前线程等待，直到收到信号或中断。 |
| 2 | `公共 boolean wait(long time, TimeUnit 单位)` 使当前线程等待，直到收到信号或中断，或者指定的等待时间过去。 |
| 3 | `公共长等待Nanos(long nanosTimeout)` 使当前线程等待，直到收到信号或中断，或者指定的等待时间过去。 |
| 4 | `公共长等待不间断()` 导致当前线程等待，直到收到信号。 |
| 5 | `公共长等待直到()` 导致当前线程等待，直到收到信号或中断，或者指定的截止时间过去。 |
| 6 | `公共无效信号()` 唤醒一个等待线程。 |
| 7 | `公共无效信号全部()` 唤醒所有等待线程。 |

### 例子

下面的 `TestThread` 程序演示了 `Condition` 接口的这些方法。这里我们使用 `signal()` 来通知并使用 `wait()` 来挂起线程。[现场演示](http://tpcg.io/92DNtn)

```java
import java.util.concurrent.locks.Condition;
import java.util.concurrent.locks.Lock;
import java.util.concurrent.locks.ReentrantLock;

public class TestThread {

    public static void main(String[] args) throws InterruptedException {
        ItemQueue itemQueue = new ItemQueue(10);

        //Create a producer and a consumer.
        Thread producer = new Producer(itemQueue);
        Thread consumer = new Consumer(itemQueue);

        //Start both threads.
        producer.start();
        consumer.start();

        //Wait for both threads to terminate.
        producer.join();
        consumer.join();
    }

    static class ItemQueue {
        private Object[] items = null;
        private int current = 0;
        private int placeIndex = 0;
        private int removeIndex = 0;

        private final Lock lock;
        private final Condition isEmpty;
        private final Condition isFull;

        public ItemQueue(int capacity) {
            this.items = new Object[capacity];
            lock = new ReentrantLock();
            isEmpty = lock.newCondition();
            isFull = lock.newCondition();
        }

        public void add(Object item) throws InterruptedException {
            lock.lock();

            while(current >= items.length)
                isFull.await();

            items[placeIndex] = item;
            placeIndex = (placeIndex + 1) % items.length;
            ++current;

            //Notify the consumer that there is data available.
            isEmpty.signal();
            lock.unlock();
        }

        public Object remove() throws InterruptedException {
            Object item = null;

            lock.lock();

            while(current <= 0) {
                isEmpty.await();
            }
            item = items[removeIndex];
            removeIndex = (removeIndex + 1) % items.length;
            --current;

            //Notify the producer that there is space available.
            isFull.signal();
            lock.unlock();

            return item;
        }

        public boolean isEmpty() {
            return (items.length == 0);
        }
    }

    static class Producer extends Thread {
        private final ItemQueue queue;

        public Producer(ItemQueue queue) {
            this.queue = queue;
        }

        @Override
        public void run() {
            String[] numbers =
                {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"};

            try {

                for(String number: numbers) {
                    System.out.println("[Producer]: " + number);
                }
                queue.add(null);
            } catch (InterruptedException ex) {
                ex.printStackTrace();
            } 
        }
    }

    static class Consumer extends Thread {
        private final ItemQueue queue;

        public Consumer(ItemQueue queue) {
            this.queue = queue;
        }

        @Override
        public void run() {

            try {

                do {
                    Object number = queue.remove();
                    System.out.println("[Consumer]: " + number);

                    if(number == null) {
                        return;
                    }
                } while(!queue.isEmpty());
            } catch (InterruptedException ex) {
                ex.printStackTrace();
            }
        }
    }
}
```

这将产生以下结果。

### 输出

```
[Producer]: 1
[Producer]: 2
[Producer]: 3
[Producer]: 4
[Producer]: 5
[Producer]: 6
[Producer]: 7
[Producer]: 8
[Producer]: 9
[Producer]: 10
[Producer]: 11
[Producer]: 12
[Consumer]: null
```