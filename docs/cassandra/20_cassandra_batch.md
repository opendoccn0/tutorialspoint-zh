# Cassandra - 批处理语句

* * *

## 使用批处理语句

使用**BATCH，**您可以同时执行多个修改语句（插入、更新、删除）。其语法如下 -

```
BEGIN BATCH
<insert-stmt>/ <update-stmt>/ <delete-stmt>
APPLY BATCH

```

### 例子

假设 Cassandra 中有一个名为 emp 的表，具有以下数据 -

| 员工 ID | 员工姓名 | 雇员城市 | 员工电话 | 雇员萨尔 |
| 1 | 内存 | 海得拉巴 | 9848022338 | 50000 |
| 2 | 知更鸟 | 德里 | 9848022339 | 50000 |
| 3 | 拉赫曼 | 钦奈 | 9848022330 | 45000 |

在此示例中，我们将执行以下操作 -

*   插入包含以下详细信息的新行 (4, rajeev, pune, 9848022331, 30000)。
*   将行 id 为 3 的员工的工资更新为 50000。
*   删除行id为2的员工所在城市。

要一次性执行上述操作，请使用以下 BATCH 命令 -

```
cqlsh:tutorialspoint> BEGIN BATCH
... INSERT INTO emp (emp_id, emp_city, emp_name, emp_phone, emp_sal) values(  4,'Pune','rajeev',9848022331, 30000);
... UPDATE emp SET emp_sal = 50000 WHERE emp_id =3;
... DELETE emp_city FROM emp WHERE emp_id = 2;
... APPLY BATCH;

```

### 确认

进行更改后，使用 SELECT 语句验证表。它应该产生以下输出 -

```
cqlsh:tutorialspoint> select * from emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad | ram      | 9848022338 | 50000
      2 | null      | robin    | 9848022339 | 50000
      3 | Chennai   | rahman   | 9848022330 | 50000
      4 | Pune      | rajeev   | 9848022331 | 30000

(4 rows)

```

在这里您可以观察已修改数据的表。

## 使用 Java API 的批处理语句

可以使用Session 类的execute() 方法以编程方式将批处理语句写入表中。按照下面给出的步骤，在 Java API 的帮助下使用批处理语句执行多个语句。

### Step1：创建集群对象

**创建com.datastax.driver.core包的****Cluster.builder**类的实例，如下所示。

 **```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();

```

**使用Cluster.Builder对象的****addContactPoint()**方法添加联系点（节点的 IP 地址）。此方法返回**Cluster.Builder**。

 ****```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = build.addContactPoint( "127.0.0.1" );

```

使用新的构建器对象创建一个集群对象。为此，**Cluster.Builder**类中有一个名为**build()**的方法。使用以下代码创建集群对象 -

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
Session session = cluster.connect(“ Your keyspace name ”);

```

**这里我们使用名为tp**的 KeySpace 。因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“tp”);

```

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为 Statement 类对象传递给execute() 方法。**无论您以字符串格式传递给此方法，都将在cqlsh**上执行。

在此示例中，我们将执行以下操作 -

*   插入包含以下详细信息的新行 (4, rajeev, pune, 9848022331, 30000)。
*   将行 id 为 3 的员工的工资更新为 50000。
*   删除行id为2的员工所在城市。

您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示。

```
String query1 = ” BEGIN BATCH INSERT INTO emp (emp_id, emp_city, emp_name,   emp_phone, emp_sal) values( 4,'Pune','rajeev',9848022331, 30000);
UPDATE emp SET emp_sal = 50000 WHERE emp_id =3;
DELETE emp_city FROM emp WHERE emp_id = 2;
APPLY BATCH;”;

```

下面给出的是使用 Java API 在 Cassandra 中的表上同时执行多个语句的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Batch {

   public static void main(String args[]){

      //query
      String query =" BEGIN BATCH INSERT INTO emp (emp_id, emp_city,
         emp_name, emp_phone, emp_sal) values( 4,'Pune','rajeev',9848022331, 30000);"

         + "UPDATE emp SET emp_sal = 50000 WHERE emp_id =3;"
         + "DELETE emp_city FROM emp WHERE emp_id = 2;"
         + "APPLY BATCH;";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);

      System.out.println("Changes done");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Batch.java
$java Batch

```

在正常情况下，它应该产生以下输出 -

```
Changes done

```********