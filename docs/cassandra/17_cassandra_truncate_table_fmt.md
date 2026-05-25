# Cassandra - 截断表

## 截断表

您可以使用 `TRUNCATE` 命令截断表。截断表时，表中的所有行都将被永久删除。下面给出了该命令的语法。

### 句法

```
TRUNCATE <tablename>
```

### 例子

让我们假设有一个名为 `Student` 的表，其中包含以下数据。

| s_id | 名字 | s_分支 | s_聚合 |
| --- | --- | --- | --- |
| 1 | 内存 | 它 | 70 |
| 2 | 拉赫曼 | 电子电气工程 | 75 |
| 3 | 罗宾 | 机甲 | 72 |

当您执行 `select` 语句来获取表 `Student` 时，它将给出以下输出。

```
cqlsh:tp> select * from student;

 s_id | s_aggregate | s_branch | s_name
------+-------------+----------+--------
    1 |          70 |       IT | ram
    2 |          75 |      EEE | rahman
    3 |          72 |     MECH | robbin

(3 rows)
```

现在使用 `TRUNCATE` 命令截断表。

```
cqlsh:tp> TRUNCATE student;
```

### 确认

通过执行 `select` 语句来验证表是否被截断。下面给出的是截断后学生表上的 `select` 语句的输出。

```
cqlsh:tp> select * from student;

 s_id | s_aggregate | s_branch | s_name
------+-------------+----------+--------

(0 rows)
```

## 使用 Java API 截断表

您可以使用 `Session` 类的 `execute()` 方法截断表。请按照下面给出的步骤截断表。

### Step1：创建集群对象

首先，创建 `com.datastax.driver.core` 包的 `Cluster.builder` 类的实例，如下所示。

```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();
```

使用 `Cluster.Builder` 对象的 `addContactPoint()` 方法添加联系点（节点的 IP 地址）。此方法返回 `Cluster.Builder`。

```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = build.addContactPoint( "127.0.0.1" );
```

使用新的构建器对象创建一个集群对象。为此，`Cluster.Builder` 类中有一个名为 `build()` 的方法。以下代码展示了如何创建集群对象。

```
//Building a cluster
Cluster cluster = builder.build();
```

您可以使用一行代码构建集群对象，如下所示。

```
Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();
```

### 第 2 步：创建会话对象

使用 `Cluster` 类的 `connect()` 方法创建 `Session` 对象的实例，如下所示。

```
Session session = cluster.connect( );
```

此方法创建一个新会话并对其进行初始化。如果您已有密钥空间，则可以通过将字符串格式的 KeySpace 名称传递给此方法来将其设置为现有密钥空间，如下所示。

```
Session session = cluster.connect(“ Your keyspace name ” );
Session session = cluster.connect(“ tp” );
```

这里我们使用名为 `tp` 的键空间。因此，创建会话对象，如下所示。

### 第3步：执行查询

您可以使用 `Session` 类的 `execute()` 方法执行 CQL 查询。将查询以字符串格式或作为 `Statement` 类对象传递给 `execute()` 方法。无论您以字符串格式传递给此方法，都将在 `cqlsh` 上执行。

在以下示例中，我们将截断名为 `emp` 的表。您必须将查询存储在字符串变量中并将其传递给 `execute()` 方法，如下所示。

```
//Query
String query = "TRUNCATE emp;;”;
session.execute(query);
```

下面给出了使用 Java API 在 Cassandra 中截断表的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Truncate_Table {

   public static void main(String args[]){

      //Query
      String query = "Truncate student;";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);
      System.out.println("Table truncated");
   }
}
```

使用类名后跟 `.java` 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Truncate_Table.java
$java Truncate_Table
```

在正常情况下，它应该产生以下输出 -

```
Table truncated
```