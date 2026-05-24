# Cassandra - 创建表

* * *

## 创建表

**您可以使用命令CREATE TABLE**创建表。下面给出的是创建表的语法。

### 句法

```
CREATE (TABLE | COLUMNFAMILY) <tablename>
('<column-definition>' , '<column-definition>')
(WITH <option> AND <option>)

```

## 定义列

您可以定义一个列，如下所示。

```
column name1 data type,
column name2 data type,

example:

age int,
name text

```

## 首要的关键

主键是用于唯一标识行的列。因此，创建表时必须定义主键。主键由表的一列或多列组成。您可以定义表的主键，如下所示。

```
CREATE TABLE tablename(
   column1 name datatype PRIMARYKEY,
   column2 name data type,
   column3 name data type.
   )

```

**或者**

```
CREATE TABLE tablename(
   column1 name datatype PRIMARYKEY,
   column2 name data type,
   column3 name data type,
   PRIMARY KEY (column1)
   )

```

### 例子

下面给出了使用 cqlsh 在 Cassandra 中创建表的示例。我们在这里 -

*   使用键空间教程点

*   **创建名为emp**的表

 **它将包含员工姓名、身份证、城市、工资和电话号码等详细信息。员工 ID 是主键。

```
cqlsh> USE tutorialspoint;
cqlsh:tutorialspoint>; CREATE TABLE emp(
   emp_id int PRIMARY KEY,
   emp_name text,
   emp_city text,
   emp_sal varint,
   emp_phone varint
   );

```

### 确认

select 语句将为您提供架构。使用 select 语句验证表，如下所示。

```
cqlsh:tutorialspoint> select * from emp;

 emp_id | emp_city | emp_name | emp_phone | emp_sal
--------+----------+----------+-----------+---------

(0 rows)

```

在这里您可以观察使用给定列创建的表。由于我们已经删除了密钥空间教程点，因此您将在密钥空间列表中找不到它。

## 使用 Java API 创建表

您可以使用Session类的execute()方法创建一个表。按照下面给出的步骤使用 Java API 创建表。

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

**使用Cluster类的****connect()**方法创建 Session 对象的实例，如下所示。

 **```
Session session = cluster.connect( );

```

此方法创建一个新会话并对其进行初始化。如果您已经有一个键空间，则可以通过将字符串格式的键空间名称传递给此方法来将其设置为现有的键空间，如下所示。

```
Session session = cluster.connect(“ Your keyspace name ” );

```

这里我们使用名为**tp**的键空间。因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“ tp” );

```

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为 Statement 类对象传递给execute() 方法。无论您以字符串格式传递给此方法，都将在 cqlsh 上执行。

在以下示例中，我们将创建一个名为**emp 的表。**您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示。

```
//Query
String query = "CREATE TABLE emp(emp_id int PRIMARY KEY, "
   + "emp_name text, "
   + "emp_city text, "
   + "emp_sal varint, "
   + "emp_phone varint );";
session.execute(query);

```

下面给出了使用 Java API 在 Cassandra 中创建和使用键空间的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Create_Table {

   public static void main(String args[]){

      //Query
      String query = "CREATE TABLE emp(emp_id int PRIMARY KEY, "
         + "emp_name text, "
         + "emp_city text, "
         + "emp_sal varint, "
         + "emp_phone varint );";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);

      System.out.println("Table created");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Create_Table.java
$java Create_Table

```

在正常情况下，它应该产生以下输出 -

```
Table created

```************