# Cassandra - 读取数据

## 使用 Select 子句读取数据

`SELECT` 子句用于从 Cassandra 中的表中读取数据。使用此子句，您可以读取整个表、单个列或特定单元格。下面给出了 `SELECT` 子句的语法。

```
SELECT FROM <tablename>
```

### 例子

假设键空间中有一个名为 `emp` 的表，其中包含以下详细信息：

| 员工 ID | 员工姓名 | 雇员城市 | 员工电话 | 雇员萨尔 |
|---------|----------|----------|----------|----------|
| 1       | 内存     | 海得拉巴 | 9848022338 | 50000    |
| 2       | 知更鸟   | 无效的   | 9848022339 | 50000    |
| 3       | 拉赫曼   | 钦奈     | 9848022330 | 50000    |
| 4       | 拉吉耶夫 | 浦那     | 9848022331 | 30000    |

以下示例显示如何使用 `SELECT` 子句读取整个表。这里我们正在读取一个名为 `emp` 的表。

```
cqlsh:tutorialspoint> select * from emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |   ram    | 9848022338 | 50000
      2 | null      |   robin  | 9848022339 | 50000
      3 | Chennai   |   rahman | 9848022330 | 50000
      4 | Pune      |   rajeev | 9848022331 | 30000

(4 rows)
```

## 阅读必填栏目

以下示例显示如何读取表中的特定列。

```
cqlsh:tutorialspoint> SELECT emp_name, emp_sal from emp;

 emp_name | emp_sal
----------+---------
      ram | 50000
    robin | 50000
   rajeev | 30000
   rahman | 50000 

(4 rows)
```

## 哪里子句

使用 `WHERE` 子句，您可以对所需的列施加约束。其语法如下：

```
SELECT FROM <table name> WHERE <condition>;
```

**注意**：`WHERE` 子句只能用于作为主键一部分或具有辅助索引的列。

在下面的例子中，我们正在读取一个工资为 50000 的员工的详细信息。首先，为 `emp_sal` 列设置二级索引。

```
cqlsh:tutorialspoint> CREATE INDEX ON emp(emp_sal);
cqlsh:tutorialspoint> SELECT * FROM emp WHERE emp_sal=50000;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |      ram | 9848022338 | 50000
      2 |      null |    robin | 9848022339 | 50000
      3 |   Chennai |   rahman | 9848022330 | 50000
```

## 使用 Java API 读取数据

您可以使用 `Session` 类的 `execute()` 方法从表中读取数据。按照下面给出的步骤，在 Java API 的帮助下使用批处理语句执行多个语句。

### Step1：创建集群对象

创建 `com.datastax.driver.core` 包的 `Cluster.Builder` 类的实例，如下所示。

```
//Creating Cluster.Builder object
Cluster.Builder builder1 = Cluster.builder();
```

使用 `Cluster.Builder` 对象的 `addContactPoint()` 方法添加联系点（节点的 IP 地址）。此方法返回 `Cluster.Builder`。

```
//Adding contact point to the Cluster.Builder object
Cluster.Builder builder2 = build.addContactPoint( "127.0.0.1" );
```

使用新的构建器对象创建一个集群对象。为此，`Cluster.Builder` 类中有一个名为 `build()` 的方法。使用以下代码创建集群对象。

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
Session session = cluster.connect(“Your keyspace name”);
```

这里我们使用名为 `tp` 的 KeySpace。因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“tp”);
```

### 第3步：执行查询

您可以使用 `Session` 类的 `execute()` 方法执行 CQL 查询。将查询以字符串格式或作为 `Statement` 类对象传递给 `execute()` 方法。无论您以字符串格式传递给此方法，都将在 `cqlsh` 上执行。

在此示例中，我们从 `emp` 表中检索数据。将查询存储在字符串中并将其传递给会话类的 `execute()` 方法，如下所示。

```
String query = ”SELECT 8 FROM emp”;
session.execute(query);
```

使用 `Session` 类的 `execute()` 方法执行查询。

### 第四步：获取 ResultSet 对象

选择查询将以 `ResultSet` 对象的形式返回结果，因此将结果存储在 `RESULTSET` 类的对象中，如下所示。

```
ResultSet result = session.execute( );
```

下面给出的是从表中读取数据的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.ResultSet;
import com.datastax.driver.core.Session;

public class Read_Data {

   public static void main(String args[])throws Exception{

      //queries
      String query = "SELECT * FROM emp";

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tutorialspoint");

      //Getting the ResultSet
      ResultSet result = session.execute(query);

      System.out.println(result.all());
   }
}
```

使用类名后跟 `.java` 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Read_Data.java
$java Read_Data
```

在正常情况下，它应该产生以下输出：

```
[Row[1, Hyderabad, ram, 9848022338, 50000], Row[2, Delhi, robin,
9848022339, 50000], Row[4, Pune, rajeev, 9848022331, 30000], Row[3,
Chennai, rahman, 9848022330, 50000]]
```