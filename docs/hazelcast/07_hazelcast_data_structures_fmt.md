# Hazelcast - 数据结构

---

`java.util.concurrent`包提供了`AtomicLong`、`CountDownLatch`、`ConcurrentHashMap`等数据结构，当您有多个线程向数据结构读取/写入数据时，这些数据结构非常有用。但为了提供线程安全性，所有这些线程都应该位于单个`JVM`/机器上。

分布式数据结构有两个主要好处 -

*   **更好的性能** - 如果不止一台机器可以访问数据，所有这些机器都可以并行工作并在更短的时间内完成工作。
*   **数据备份** - 如果`JVM`/机器出现故障，我们还有另一个`JVM`/机器保存数据

Hazelcast 提供了一种跨`JVM`/机器分布数据结构的方法。

*   [`Atomics长`](/hazelcast/hazelcast_iatomiclong.htm)
*   [`智能锁`](/hazelcast/hazelcast_ilock.htm)
*   [`信号量`](/hazelcast/hazelcast_isemaphore.htm)
*   [`I倒计时锁存器`](/hazelcast/hazelcast_icountdownlatch.htm)
*   [`我设置`](/hazelcast/hazelcast_iset.htm)
*   [`列表`](/hazelcast/hazelcast_ilist.htm)
*   [`队列`](/hazelcast/hazelcast_iqueue.htm)
*   [`地图`](/hazelcast/hazelcast_imap.htm)