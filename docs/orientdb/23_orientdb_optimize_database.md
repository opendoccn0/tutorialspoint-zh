# OrientDB - 优化数据库

* * *

根据技术术语，**优化**意味着“在最快的时间内实现更好的性能”。对于数据库，优化涉及最大化数据检索的速度和效率。

OrientDB支持轻量级边缘，这意味着数据实体之间存在直接关系。简单来说，就是场与场的关系。OrientDB提供了不同的方法来优化数据库。它支持将常规边缘转换为轻量边缘。

以下语句是优化数据库命令的基本语法。

```
OPTMIZE DATABASE [-lwedges] [-noverbose] 

```

其中**lwedges**将常规边转换为轻量级边，**noverbose**禁用输出。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。您可以使用以下优化数据库命令。

```
OPTIMIZE DATABASE -lwedges

```

如果成功执行，您将收到一些成功通知以及完成消息。

```
Database Optimization completed in 35ms

```