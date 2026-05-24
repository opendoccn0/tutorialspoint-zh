# Cassandra - 创建索引

* * *

## 使用 Cqlsh 创建索引

您可以使用命令 CREATE INDEX 在 Cassandra 中创建索引**。**其语法如下 -

```
CREATE INDEX <identifier> ON <tablename>

```

下面给出了一个为列创建索引的示例。在这里，我们为名为 emp 的表中的列“emp_name”创建索引。

```
cqlsh:tutorialspoint> CREATE INDEX name ON emp1 (emp_name);

```

## 使用 Java API 创建索引

您可以使用Session 类的execute() 方法为表的列创建索引。按照下面给出的步骤为表中的列创建索引。

### Step1：创建集群对象

首先，创建**com.datastax.driver.core包的****Cluster.builder**类的实例，如下所示。

 **```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();

```

**使用Cluster.Builder对象的****addContactPoint()**方法添加联系点（节点的 IP 地址）。此方法返回**Cluster.Builder**。

 ****```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = build.addContactPoint( "127.0.0.1" );

```

使用新的构建器对象创建一个集群对象。为此，**Cluster.Builder**类中有一个名为**build()**的方法。以下代码展示了如何创建集群对象。

 **```
//Building a cluster
Cluster cluster = builder.build();

```

您可以使用一行代码构建集群对象，如下所示。

```
Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

```

### 第 2 步：创建会话对象

**使用Cluster**类的 connect() 方法创建 Session 对象的实例，如下所示。

```
Session session = cluster.connect( );

```

此方法创建一个新会话并对其进行初始化。如果您已有密钥空间，则可以通过将字符串格式的 KeySpace 名称传递给此方法来将其设置为现有密钥空间，如下所示。

```
Session session = cluster.connect(“ Your keyspace name ” );

```

这里我们使用名为 tp 的 KeySpace **。**因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“ tp” );

```

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为 Statement 类对象传递给execute() 方法。**无论您以字符串格式传递给此方法，都将在cqlsh**上执行。

在以下示例中，我们将为名为 emp 的表中名为 emp_name 的列创建索引**。**您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示。

```
//Query
String query = "CREATE INDEX name ON emp1 (emp_name);";
session.execute(query);

```

下面给出了使用 Java API 在 Cassandra 中的表中创建列索引的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Create_Index {

   public static void main(String args[]){

      //Query
      String query = "CREATE INDEX name ON emp1 (emp_name);";
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);
      System.out.println("Index created");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Create_Index.java
$java Create_Index

```

在正常情况下，它应该产生以下输出 -

```
Index created

```********