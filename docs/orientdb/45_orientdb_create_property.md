# OrientDB - 创建属性

* * *

**OrientDB 中的属性**就像数据库表中的类和列的字段。创建属性是用于为特定类创建属性的命令。您在命令中使用的类名必须存在。

以下语句是创建属性命令的基本语法。

```
CREATE PROPERTY <class-name>.<property-name> <property-type> [<linked-type>][ <linked-class>]

```

以下是有关上述语法中的选项的详细信息。

**<class-name>** - 定义要在其中创建属性的类。

**<property-name>** - 定义属性的逻辑名称。

**<property-type>** - 定义要创建的属性的类型。

**<linked-type>** - 定义容器类型，用于容器属性类型。

**<linked-class>** - 定义容器类，在容器属性类型中使用。

下表提供了属性的数据类型，以便 OrientDB 知道要存储的数据类型。

| 布尔值 | 整数 | 短的 | 长的 |
| 漂浮 | 日期 | 细绳 | 嵌入式 |
| 关联 | 字节 | 二进制 | 双倍的 |

除此之外，还有其他几种属性类型可以用作容器。

| 嵌入列表 | 嵌入式设备 | 嵌入式地图 |
| 链接列表 | 链接集 | 链接地图 |

## 例子

尝试以下示例在 Employee 类上创建 String 类型的属性名称。

```
orientdb> CREATE PROPERTY Employee.name STRING

```

如果上述查询执行成功，您将得到以下输出。

```
Property created successfully with id = 1 

```