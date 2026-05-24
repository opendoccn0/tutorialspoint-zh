# Cassandra - 创建数据

* * *

## 在表中创建数据

**您可以使用命令INSERT**将数据插入表中的行的列中。下面给出的是在表中创建数据的语法。

```
INSERT INTO <tablename>
(<column1 name>, <column2 name>....)
VALUES (<value1>, <value2>....)
USING <option>

```

### 例子

假设有一个名为**emp**的表，其中包含列（emp_id、emp_name、emp_city、emp_phone、emp_sal），并且您必须将以下数据插入到**emp**表中。

| 员工 ID | 员工姓名 | 雇员城市 | 员工电话 | 雇员萨尔 |
| 1 | 内存 | 海得拉巴 | 9848022338 | 50000 |
| 2 | 知更鸟 | 海得拉巴 | 9848022339 | 40000 |
| 3 | 拉赫曼 | 钦奈 | 9848022330 | 45000 |

使用下面给出的命令用所需的数据填充表格。

```
cqlsh:tutorialspoint> INSERT INTO emp (emp_id, emp_name, emp_city,
   emp_phone, emp_sal) VALUES(1,'ram', 'Hyderabad', 9848022338, 50000);

cqlsh:tutorialspoint> INSERT INTO emp (emp_id, emp_name, emp_city,
   emp_phone, emp_sal) VALUES(2,'robin', 'Hyderabad', 9848022339, 40000);

cqlsh:tutorialspoint> INSERT INTO emp (emp_id, emp_name, emp_city,
   emp_phone, emp_sal) VALUES(3,'rahman', 'Chennai', 9848022330, 45000);

```

### 确认

插入数据后，使用SELECT语句来验证数据是否已插入。如果您使用 SELECT 语句验证 emp 表，它将给出以下输出。

```
cqlsh:tutorialspoint> SELECT * FROM emp;

 emp_id |  emp_city | emp_name |  emp_phone | emp_sal
--------+-----------+----------+------------+---------
      1 | Hyderabad |      ram | 9848022338 | 50000
      2 | Hyderabad |    robin | 9848022339 | 40000
      3 |   Chennai |   rahman | 9848022330 | 45000

(3 rows)

```

在这里您可以观察到表中已填充了我们插入的数据。

## 使用 Java API 创建数据

您可以使用Session类的execute()方法在表中创建数据。按照下面给出的步骤使用 java API 在表中创建数据。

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

```

**这里我们使用名为tp**的 KeySpace 。因此，创建会话对象，如下所示。

```
Session session = cluster.connect(“ tp” );

```

### 第3步：执行查询

您可以使用Session类的execute()方法执行CQL查询。将查询以字符串格式或作为**Statement**类对象传递给execute() 方法。**无论您以字符串格式传递给此方法，都将在cqlsh**上执行。

**在以下示例中，我们将数据插入名为emp**的表中。您必须将查询存储在字符串变量中并将其传递给execute() 方法，如下所示。

```
String query1 = “INSERT INTO emp (emp_id, emp_name, emp_city, emp_phone, emp_sal)
   VALUES(1,'ram', 'Hyderabad', 9848022338, 50000);” ;

String query2 = “INSERT INTO emp (emp_id, emp_name, emp_city, emp_phone, emp_sal)
   VALUES(2,'robin', 'Hyderabad', 9848022339, 40000);” ;

String query3 = “INSERT INTO emp (emp_id, emp_name, emp_city, emp_phone, emp_sal)
   VALUES(3,'rahman', 'Chennai', 9848022330, 45000);” ;

session.execute(query1);
session.execute(query2);
session.execute(query3); 

```

下面给出了使用 Java API 将数据插入 Cassandra 表的完整程序。

```
import com.datastax.driver.core.Cluster;
import com.datastax.driver.core.Session;

public class Create_Data {

   public static void main(String args[]){

      //queries
      String query1 = "INSERT INTO emp (emp_id, emp_name, emp_city, emp_phone,  emp_sal)"

         + " VALUES(1,'ram', 'Hyderabad', 9848022338, 50000);" ;

      String query2 = "INSERT INTO emp (emp_id, emp_name, emp_city,
         emp_phone, emp_sal)"

         + " VALUES(2,'robin', 'Hyderabad', 9848022339, 40000);" ;

      String query3 = "INSERT INTO emp (emp_id, emp_name, emp_city, emp_phone, emp_sal)"

         + " VALUES(3,'rahman', 'Chennai', 9848022330, 45000);" ;

      //Creating Cluster object
      Cluster cluster = Cluster.builder().addContactPoint("127.0.0.1").build();

      //Creating Session object
      Session session = cluster.connect("tp");

      //Executing the query
      session.execute(query1);

      session.execute(query2);

      session.execute(query3);

      System.out.println("Data created");
   }
}

```

使用类名后跟 .java 保存上述程序，浏览到保存它的位置。编译并执行程序，如下所示。

```
$javac Create_Data.java
$java Create_Data

```

在正常情况下，它应该产生以下输出 -

```
Data created

```********