# ThreadLocalRandom 类

`java.util.concurrent.ThreadLocalRandom` 是从 jdk 1.7 开始引入的实用程序类，当需要多个线程或 `ForkJoinTasks` 来生成随机数时非常有用。与 `Math.random()` 方法相比，它提高了性能并减少了争用。

## ThreadLocalRandom 方法

以下是 `ThreadLocalRandom` 类中可用的重要方法的列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | 公共静态 `ThreadLocalRandom current()` 返回当前线程的 `ThreadLocalRandom`。 |
| 2 | 受保护的 `int next(int bits)` 生成下一个伪随机数。 |
| 3 | 公共 `double nextDouble(double n)` 返回 0（含）和指定值（不含）之间的伪随机、均匀分布的双精度值。 |
| 4 | 公共 `double nextDouble(double minimum, double bound)` 返回给定最小值（包含）和界限（不包含）之间均匀分布的伪随机值。 |
| 5 | 公共 `int nextInt(int minimum, int bound)` 返回给定最小值（包含）和界限（不包含）之间均匀分布的伪随机值。 |
| 6 | 公共 `long nextLong(long n)` 返回 0（含）和指定值（不含）之间均匀分布的伪随机值。 |
| 7 | 公共 `long nextLong(long minimum, long bound)` 返回给定最小值（包含）和界限（不包含）之间均匀分布的伪随机值。 |
| 8 | 公共 `void setSeed(long seed)` 抛出 `UnsupportedOperationException`。 |

### 例子

下面的 `TestThread` 程序演示了 `Lock` 接口的一些方法。这里我们使用 `lock()` 来获取锁，使用 `unlock()` 来释放锁。

[现场演示](http://tpcg.io/1nW4Eu)

```
import java.util.Random;
import java.util.concurrent.locks.Condition;
import java.util.concurrent.locks.Lock;
import java.util.concurrent.locks.ReentrantLock;
import java.util.concurrent.ThreadLocalRandom;

public class TestThread {

    public static void main(final String[] arguments) {
        System.out.println("Random Integer: " + new Random().nextInt());
        System.out.println("Seeded Random Integer: " + new Random(15).nextInt());
        System.out.println(
            "Thread Local Random Integer: " + ThreadLocalRandom.current().nextInt());

        final ThreadLocalRandom random = ThreadLocalRandom.current();
        random.setSeed(15); //exception will come as seeding is not allowed in ThreadLocalRandom.
        System.out.println("Seeded Thread Local Random Integer: " + random.nextInt());
    }
}
```

这将产生以下结果。

### 输出

```
Random Integer: 1566889198
Seeded Random Integer: -1159716814
Thread Local Random Integer: 358693993
Exception in thread "main" java.lang.UnsupportedOperationException
        at java.util.concurrent.ThreadLocalRandom.setSeed(Unknown Source)
        at TestThread.main(TestThread.java:21)
```

这里我们使用 `ThreadLocalRandom` 和 `Random` 类来获取随机数。