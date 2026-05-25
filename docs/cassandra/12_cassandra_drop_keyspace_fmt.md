# Cassandra - 删除 Keyspace

## 删除键空间

您可以使用命令`DROP KEYSPACE`删除`KeySpace`。下面给出的是删除`KeySpace`的语法。

### 句法

```
DROP KEYSPACE <identifier>
```

即

```
DROP KEYSPACE "KeySpace name"
```

### 例子

以下代码删除键空间`tutorialspoint`。

```
cqlsh> DROP KEYSPACE tutorialspoint;
```

### 确认

使用命令`DESCRIBE`验证键空间并检查表是否已删除，如下所示。

```
cqlsh> DESCRIBE keyspaces;

system system_traces
```

由于我们已经删除了密钥空间`tutorialspoint`，因此您将在密钥空间列表中找不到它。

## 使用 Java API 删除键空间

您可以使用`Session`类的`execute()`方法创建一个键空间。按照下面给出的步骤使用 Java API 删除键空间。

### Step1：创建集群对象

首先，创建`com.datastax.driver.core`包的`Cluster.Builder`类的实例，如下所示。

```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();
```

使用`Cluster.Builder`对象的`addContactPoint()`方法添加联系点（节点的 IP 地址）。此方法返回`Cluster.Builder`。

```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = builder1.addContactPoint( "127.0.0.1" );
```

使用新的构建器对象创建一个集群对象。为此，`Cluster.Builder`类中有一个名为`build()`的方法。以下代码展示了如何创建集群对象。

```
//Building a cluster
Cluster cluster = builder2.build();
```

您可以使用一行代码构建集群对象，如下所示。

```
Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();
```

### 第 2 步：创建会话对象

使用`Cluster`类的`connect()`方法创建`Session`对象的实例，如下所示。

```
Session session = cluster.connect( );
```

此方法创建一个新会话并对其进行初始化。如果您已经有一个键空间，则可以通过将字符串格式的键空间名称传递给此方法来将其设置为现有的键空间，如下所示。

```
Session session = cluster.connect("Your keyspace name");
```

### 第3步：执行查询

您可以使用`Session`类的`execute()`方法执行`CQL`查询。将查询以字符串格式或作为`Statement`类对象传递给`execute()`方法。无论您以字符串格式传递给此方法，都将在`cqlsh`上执行。

在以下示例中，我们将删除名为`tp`的键空间。您必须将查询存储在字符串变量中并将其传递给`execute()`方法，如下所示。

```
String query = "DROP KEYSPACE tp; ";
session.execute(query);
```

下面给出了使用 Java API 在 Cassandra 中创建和使用键空间的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Drop_KeySpace {
   public static void main(String args[]){
      //Query
      String query = "Drop KEYSPACE tp";
      //creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();
      //Creating Session object
      Session session = cluster.connect();
      //Executing the query
      session.execute(query);
      System.out.println("Keyspace deleted");
   }
}
```

使用类名后跟`.java`保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Drop_KeySpace.java
$java Drop_KeySpace
```

在正常情况下，它应该产生以下输出 -

```
Keyspace deleted
```