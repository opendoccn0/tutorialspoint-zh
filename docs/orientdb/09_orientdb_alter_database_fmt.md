# OrientDB - 更改数据库

数据库是重要的数据模型之一，具有不同的属性，您可以根据需要进行修改。

以下语句是 `ALTER DATABASE` 命令的基本语法。

```
ALTER DATABASE <attribute-name> <attribute-value>
```

其中`<attribute-name>`定义要修改的属性，`<attribute-value>`定义要为该属性设置的值。

下表定义了用于更改数据库的受支持属性的列表。

| 序号 | 属性名称 | 描述 |
| :--- | :--- | :--- |
| 1 | `status` | 定义数据库在不同属性之间的状态。 |
| 2 | `import` | 设置导入状态。 |
| 3 | `defaultClusterId` | 使用 ID 设置默认集群。默认为 2。 |
| 4 | `dateFormat` | 将特定日期格式设置为默认值。默认情况下为“yyyy-MM-dd”。 |
| 5 | `dateTimeFormat` | 将特定日期时间格式设置为默认值。默认情况下为“yyyy-MM-dd HH:mm:ss”。 |
| 6 | `timezone` | 设置特定时区。默认情况下，它是 Java 虚拟机 (JVM) 的默认时区。 |
| 7 | `localeCountry` | 设置默认区域设置国家/地区。默认情况下，它是 JVM 的默认语言环境国家/地区。例如：“GB”。 |
| 8 | `localeLanguage` | 设置默认区域设置语言。默认情况下，它是 JVM 的默认区域设置语言。例如：“en”。 |
| 9 | `charset` | 设置字符集的类型。默认情况下，它是 JVM 的默认字符集。例如：“utf8”。 |
| 10 | `clusterSelection` | 设置用于选择集群的默认策略。这些策略是随着类的创建而创建的。支持的策略有默认、循环和平衡。 |
| 11 | `minimumClusters` | 设置创建新类时自动创建的最小簇数。默认情况下为 1。 |
| 12 | `custom` | 设置自定义属性。 |
| 13 | `validation` | 禁用或启用整个数据库的验证。 |

## 例子

从OrientDB-2.2版本开始，添加了新的SQL解析器，在某些情况下不允许使用常规语法。因此，在某些情况下我们必须禁用新的 SQL 解析器（`StrictSQL`）。您可以使用以下 `ALTER DATABASE` 命令禁用 `StrictSQL` 解析器。

```
orientdb> ALTER DATABASE custom strictSQL = false
```

如果命令执行成功，您将得到以下输出。

```
Database updated successfully
```