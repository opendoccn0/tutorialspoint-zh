# Java 14 - 弃用和删除

* * *

## 弃用

*   **Solaris 和 SPARC 端口 (JEP 362)** - 因为该 Unix 操作系统和 RISC 处理器在过去几年中并未得到积极开发。

*   **ParallelScavenge + SerialOld GC 组合 (JEP 366)** - 因为这是很少使用的 GC 算法组合，并且需要大量维护工作

## 搬迁

*   **并发标记清除 (CMS) 垃圾收集器 (JEP 363)** - 此 GC 在 Java 9 中已弃用，并替换为 G1 作为默认 GC。还有其他高性能替代品，例如 ZDC、Shenandoah。这个GC保留了2年，供感兴趣的用户维护。由于没有主动维护，该 GC 现已从 Java 14 中完全删除。

*   **Pack200 工具和 API (JEP 367)** - 这些压缩库是在 Java 5 中引入的，在 Java 11 中已弃用。现在这些库已从 Java 14 中完全删除。