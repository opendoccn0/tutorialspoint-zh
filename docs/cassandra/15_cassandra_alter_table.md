# Cassandra - 更改表

* * *

## 修改表格

**您可以使用命令ALTER TABLE**更改表。下面给出的是创建表的语法。

### 句法

```
ALTER (TABLE | COLUMNFAMILY) <tablename> <instruction>

```

使用 ALTER 命令，您可以执行以下操作 -

*   添加一列

*   删除一列

## 添加列

使用 ALTER 命令，您可以向表中添加列。添加列时，必须注意列名不要与现有列名冲突，并且表没有使用紧凑存储选项定义。下面给出的是向表添加列的语法。

```
ALTER TABLE table name
ADD  new column datatype;

```

**例子**

下面给出了向现有表添加列的示例。在这里，我们将一个名为**emp_email的文本数据类型列添加到名为****emp 的**表中。

```
cqlsh:tutorialspoint> ALTER TABLE emp
   ... ADD emp_email text;

```

**确认**

使用 SELECT 语句来验证该列是否已添加。在这里您可以观察新添加的列 emp_email。

```
cqlsh:tutorialspoint> select * from emp;

 emp_id | emp_city | emp_email | emp_name | emp_phone | emp_sal
--------+----------+-----------+----------+-----------+---------

```

## 删除一列

使用 ALTER 命令，您可以从表中删除列。从表中删除列之前，请检查该表是否未使用紧凑存储选项进行定义。下面给出了使用 ALTER 命令从表中删除列的语法。

```
ALTER table name
DROP column name;

```

**例子**

下面给出了从表中删除列的示例。**这里我们删除名为emp_email**的列。

```
cqlsh:tutorialspoint> ALTER TABLE emp DROP emp_email;

```

**确认**

**使用select**语句验证该列是否被删除，如下所示。

```
cqlsh:tutorialspoint> select * from emp;

 emp_id | emp_city | emp_name | emp_phone | emp_sal
--------+----------+----------+-----------+---------
(0 rows)

```

由于**emp_email**列已被删除，因此您无法再找到它。

## 使用 Java API 更改表

您可以使用Session类的execute()方法创建一个表。按照下面给出的步骤使用 Java API 更改表。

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

使用 Cluster 类的 connect() 方法创建 Session 对象的实例，如下所示。

```
Session session = cluster.connect( );

```

此方法创建一个新会话并对其进行初始化。如果您已有密钥空间，则可以通过将字符串格式的 KeySpace 名称传递给此方法来将其设置为现有密钥空间，如下所示。

```
Session session = cluster.connect(“ Your keyspace name ” );
Session session = cluster.connect(“ tp” );

```

这里我们使用名为 tp 的 KeySpace。因此，创建会话对象，如下所示。

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为 Statement 类对象传递给execute() 方法。**无论您以字符串格式传递给此方法，都将在cqlsh**上执行。

在以下示例中，我们将向名为 emp 的表添加一列**。**为此，您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示。

```
//Query
String query1 = "ALTER TABLE emp ADD emp_email text";
session.execute(query);

```

下面给出的是向现有表添加列的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Add_column {

   public static void main(String args[]){

      //Query
      String query = "ALTER TABLE emp ADD emp_email text";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);

      System.out.println("Column added");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Add_Column.java
$java Add_Column

```

在正常情况下，它应该产生以下输出 -

```
Column added

```

## 删除列

下面给出的是从现有表中删除列的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Delete_Column {

   public static void main(String args[]){

      //Query
      String query = "ALTER TABLE emp DROP emp_email;";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //executing the query
      session.execute(query);

      System.out.println("Column deleted");
   }
 }

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Delete_Column.java
$java Delete_Column

```

在正常情况下，它应该产生以下输出 -

```
Column deleted

```********