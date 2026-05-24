# Cassandra - 更新数据

* * *

## 更新表中的数据

**UPDATE**是用于更新表中数据的命令。更新表中的数据时使用以下关键字 -

*   **其中**- 此子句用于选择要更新的行。

*   **Set** - 使用此关键字设置值。

*   **必须**- 包括构成主键的所有列。

更新行时，如果给定行不可用，则 UPDATE 会创建一个新行。下面给出的是 UPDATE 命令的语法 -

```
UPDATE <tablename>
SET <column name> = <new value>
<column name> = <value>....
WHERE <condition>

```

### 例子

假设有一个名为**emp**的表。该表存储了某公司员工的详细信息，它有以下详细信息 -

| 员工 ID | 员工姓名 | 雇员城市 | 员工电话 | 雇员萨尔 |
| 1 | 内存 | 海得拉巴 | 9848022338 | 50000 |
| 2 | 知更鸟 | 海得拉巴 | 9848022339 | 40000 |
| 3 | 拉赫曼 | 钦奈 | 9848022330 | 45000 |

现在让我们将 robin 的 emp_city 更新为德里，并将他的工资更新为 50000。下面给出的是执行所需更新的查询。

```
cqlsh:tutorialspoint> UPDATE emp SET emp_city='Delhi',emp_sal=50000
   WHERE emp_id=2;

```

### 确认

使用SELECT语句来验证数据是否已更新。如果使用 SELECT 语句验证 emp 表，它将产生以下输出。

```
cqlsh:tutorialspoint> select * from emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |      ram | 9848022338 | 50000
      2 |     Delhi |    robin | 9848022339 | 50000
      3 |   Chennai |   rahman | 9848022330 | 45000

(3 rows)

```

在这里您可以观察到表数据已更新。

## 使用 Java API 更新数据

您可以使用Session类的execute()方法更新表中的数据。按照下面给出的步骤使用 Java API 更新表中的数据。

### Step1：创建集群对象

**创建com.datastax.driver.core包的****Cluster.builder**类的实例，如下所示。

 **```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();

```

**使用Cluster.Builder对象的****addContactPoint()**方法添加联系点（节点的 IP 地址）。此方法返回**Cluster.Builder**。

 ****```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = build.addContactPoint("127.0.0.1");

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
Session session = cluster.connect( );

```

此方法创建一个新会话并对其进行初始化。如果您已有密钥空间，则可以通过将字符串格式的 KeySpace 名称传递给此方法来将其设置为现有密钥空间，如下所示。

```
Session session = cluster.connect(“ Your keyspace name”);

```

**这里我们使用名为tp**的 KeySpace 。因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“tp”);

```

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为 Statement 类对象传递给execute() 方法。**无论您以字符串格式传递给此方法，都将在cqlsh**上执行。

在以下示例中，我们将更新 emp 表。您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示：

```
String query = “ UPDATE emp SET emp_city='Delhi',emp_sal=50000
WHERE emp_id = 2;” ;

```

下面给出了使用 Java API 更新表中数据的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Update_Data {

   public static void main(String args[]){

      //query
      String query = " UPDATE emp SET emp_city='Delhi',emp_sal=50000"

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query);

      System.out.println("Data updated");
   }
 }

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Update_Data.java
$java Update_Data

```

在正常情况下，它应该产生以下输出 -

```
Data updated

```********