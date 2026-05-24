# Cassandra - 删除数据

* * *

## 从表中删除数据

您可以使用命令**DELETE**从表中删除数据。其语法如下 -

```
DELETE FROM <identifier> WHERE <condition>;

```

### 例子

让我们假设 Cassandra 中有一个名为**emp**的表，具有以下数据 -

| 员工 ID | 员工姓名 | 雇员城市 | 员工电话 | 雇员萨尔 |
| 1 | 内存 | 海得拉巴 | 9848022338 | 50000 |
| 2 | 知更鸟 | 海得拉巴 | 9848022339 | 40000 |
| 3 | 拉赫曼 | 钦奈 | 9848022330 | 45000 |

以下语句删除最后一行的 emp_sal 列 -

```
cqlsh:tutorialspoint> DELETE emp_sal FROM emp WHERE emp_id=3;

```

### 确认

使用SELECT语句来验证数据是否已被删除。如果您使用 SELECT 验证 emp 表，它将产生以下输出 -

```
cqlsh:tutorialspoint> select * from emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |      ram | 9848022338 | 50000
      2 |     Delhi |    robin | 9848022339 | 50000
      3 |   Chennai |   rahman | 9848022330 | null
(3 rows)

```

由于我们删除了 Rahman 的薪水，因此您将观察到薪水的位置为空值。

## 删除整行

以下命令从表中删除整行。

```
cqlsh:tutorialspoint> DELETE FROM emp WHERE emp_id=3;

```

### 确认

使用SELECT语句来验证数据是否已被删除。如果您使用 SELECT 验证 emp 表，它将产生以下输出 -

```
cqlsh:tutorialspoint> select * from emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |      ram | 9848022338 | 50000
      2 |     Delhi |    robin | 9848022339 | 50000

(2 rows)

```

由于我们删除了最后一行，因此表中只剩下两行。

## 使用Java API删除数据

您可以使用Session类的execute()方法删除表中的数据。按照下面给出的步骤使用 java API 从表中删除数据。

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

使用新的构建器对象创建一个集群对象。为此，**Cluster.Builder**类中有一个名为**build()**的方法。使用以下代码创建集群对象。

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
Session session = cluster.connect();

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

在以下示例中，我们将从名为 emp 的表中删除数据**。**您必须将查询存储在字符串变量中并将其传递给**execute()**方法，如下所示。

```
String query1 = ”DELETE FROM emp WHERE emp_id=3; ”;
session.execute(query);

```

下面给出了使用 Java API 从 Cassandra 中的表中删除数据的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Delete_Data {

   public static void main(String args[]){

      //query
      String query = "DELETE FROM emp WHERE emp_id=3;";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);

      System.out.println("Data deleted");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Delete_Data.java
$java Delete_Data

```

在正常情况下，它应该产生以下输出 -

```
Data deleted

```********