# OrientDB - 创建类

* * *

OrientDB 支持多模型功能，并提供不同的方式来接近和理解数据库的基本概念。然而，我们可以从文档数据库API的角度轻松访问这些模型。与 RDBMS 一样，OrientDB 也使用 Record 作为存储元素，但它使用 Document 类型。文档以键/值对的形式存储。我们将字段和属性存储为属于概念类的键/值对。

**类**是一种数据模型，该概念源自面向对象的编程范例。基于传统的文档数据库模型，数据以集合的形式存储，而在关系数据库模型中数据以表的形式存储。OrientDB 遵循文档 API 和 OPPS 范例。作为一个概念，OrientDB 中的类与关系数据库中的表具有最密切的关系，但（与表不同）类可以是无模式、全模式或混合模式。类可以从其他类继承，创建类树。每个类都有自己的一个或多个簇（如果未定义，则默认创建）。

以下语句是创建类命令的基本语法。

```
CREATE CLASS <class> 
[EXTENDS <super-class>] 
[CLUSTER <cluster-id>*] 
[CLUSTERS <total-cluster-number>] 
[ABSTRACT]

```

以下是有关上述语法中的选项的详细信息。

**<class>** - 定义要创建的类的名称。

**<super-class>** - 定义要使用此类扩展的超类。

**<total-cluster-number>** - 定义此类中使用的簇总数。默认值为 1。

**ABSTARCT** - 定义类是抽象的。这是可选的。

## 例子

正如所讨论的，类是与表相关的概念。因此这里我们将创建一个表Account。然而，在创建类时，我们无法定义字段，即基于 OOPS 范例的属性。

以下命令是创建一个名为 Account 的类。

```
orientdb> CREATE CLASS Account

```

如果上述命令执行成功，您将得到以下输出。

```
Class created successfully 

```

您可以使用以下命令创建一个扩展为**Vehicle类的****Car**类。

 **```
orientdb> CREATE CLASS Car EXTENDS Vehicle 

```

如果上述命令执行成功，您将得到以下输出。

```
Class created successfully

```

您可以使用以下命令创建一个 Person 类作为抽象类。

```
orientdb> CREATE CLASS Person ABSTRACT 

```

如果上述命令执行成功，您将得到以下输出。

```
Class created successfully 

```

**注意**- 如果没有属性，类是无用的并且无法构建真实的对象。在后面的章节中，您可以学习如何为特定类创建属性。**