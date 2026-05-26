# OrientDB - 删除类

* * *

`Drop Class`命令从架构中删除一个类。注意并保持一致的模式很重要。例如，避免删除其他类的超类。关联的集群不会被删除。

以下语句是 `Drop Class` 命令的基本语法。

```
DROP CLASS <class>

```

删除带有类名的类。

## 例子

尝试以下查询来删除 `Employee` 类。

```
Orientdb> DROP CLASS Employee

```

如果上述查询执行成功，您将得到以下输出。

```
Class dropped successfully

```