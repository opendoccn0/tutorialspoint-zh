# OrientDB - 改变类

OrientDB中的类和属性用于构建具有各自属性的模式，例如类名、超类、簇、簇数、抽象等。如果要修改或更新模式中现有类的任何属性，则你必须使用`改变类`命令。

以下语句是`ALTER CLASS`命令的基本语法。

```
ALTER CLASS <class> <attribute-name> <attribute-value>
```

以下是有关上述语法中的选项的详细信息。

`<class>` - 定义类名称。

`<attribute-name>` - 定义要更改的属性。

`<attribute-value>` - 定义要为属性设置的值。

下表定义了支持`ALTER CLASS`命令的属性列表。

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `NAME` | `STRING` | 更改类名。 |
| `SHORTNAME` | `STRING` | 为类定义一个短名称（即别名）。使用`NULL`删除短名称分配。 |
| `SUPERCLASS` | `STRING` | 为该类定义一个超类。要添加新类，可以使用语法`+<class>`，使用`-<class>`删除它。 |
| `OVERSIZE` | `DECIMAL` | 定义超大因子。 |
| `ADDCLUSTER` | `STRING` | 将集群添加到类中。如果集群不存在，则会创建一个物理集群。将集群添加到类对于在分布式服务器中存储记录也很有用。 |
| `REMOVECLUSTER` | `STRING` | 从类中删除簇。它不会删除集群，只是将其从类中删除。 |
| `STRICTMODE` | - | 启用或禁用严格模式。在严格模式下，您在模式完整模式下工作，并且如果新属性是类模式定义的一部分，则无法将新属性添加到记录中。 |
| `CLUSTERSELECTION` | - | 定义选择用于新记录的集群的选择策略。 |
| `CUSTOM` | - | 定义自定义属性。属性名称和值必须遵循语法`<propertyname>=<value>`，名称和值之间没有空格。 |
| `ABSTRACT` | `BOOLEAN` | 将类转换为抽象类或相反。 |

## 例子

让我们尝试几个示例来更新或修改现有类的属性。

以下查询用于为现有类`Employee`定义超类`Person`。

```
orientdb> ALTER CLASS Employee SUPERCLASS Person
```

如果上述查询执行成功，您将得到以下输出。

```
Class altered successfully
```

以下查询用于为现有类`Employee`添加超类`Person`。

```
orientdb> ALTER CLASS Employee SUPERCLASS +Person
```

如果上述查询执行成功，您将得到以下输出。

```
Class altered successfully
```