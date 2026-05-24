# Java 10 - 统一的 JDK 森林

## JEP 296 - 将 JDK 森林合并为单一存储库

在 JDK 9 中，有八个基于模块的目录，称为 repos。

*   根

*   科尔巴

*   热点

*   贾克斯普

*   贾克斯

*   jdk

*   语言工具

*   纳肖恩

代码的组织方式如下：

```
$ROOT/jdk/src/java.base
...
$ROOT/langtools/src/java.compiler
...

```

从 Java 10 开始，JDK 森林被组织到单个存储库中以简化开发。现在代码组织为 -

```
$ROOT/src/java.base
$ROOT/src/java.compiler
...

```