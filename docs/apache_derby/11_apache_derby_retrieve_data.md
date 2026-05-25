# Apache Derby - 检索数据

* * *

SELECT 语句用于从表中检索数据。这会以称为结果集的表格形式返回数据。

### 句法

以下是 SELECT 语句的语法 -

```
ij> SELECT column_name, column_name, ... FROM table_name;
Or,
Ij>SELECT * from table_name

```

### 例子

假设数据库中有一个名为“Employees”的表，如下所示 -

```
ij> CREATE TABLE Employees (
   Id INT NOT NULL GENERATED ALWAYS AS IDENTITY,
   Name VARCHAR(255),
   Salary INT NOT NULL,
   Location VARCHAR(255),
   PRIMARY KEY (Id)
);
> > > > > > > 0 rows inserted/updated/deleted

```

并且，在其中插入了四条记录，如下所示 -

```
ij> INSERT INTO Employees (Name, Salary, Location) VALUES
   ('Amit', 30000, 'Hyderabad'),
   ('Kalyan', 40000, 'Vishakhapatnam'),
   ('Renuka', 50000, 'Delhi'),
   ('Archana', 15000, 'Mumbai');
> > > > 4 rows inserted/updated/deleted

```

以下 SQL 语句检索表中所有员工的姓名、年龄和工资详细信息：

```
ij> SELECT Id, Name, Salary FROM Employees;

```

该查询的输出是 -

```
ID|NAME   |SALARY
------------------------------------------------------------------------
1 |Amit   |30000
2 |Kalyan |40000
3 |Renuka |50000
4 |Archana|15000
4 rows selected

```

如果要一次获取该表的所有记录，请使用 * 代替列名。

```
ij> select * from Employees;

```

这将产生以下结果 -

```
ID |NAME    |SALARY |LOCATION
------------------------------------------------------------------
1  |Amit    |30000  |Hyderabad
2  |Kalyan  |40000  |Vishakhapatnam
3  |Renuka  |50000  |Delhi
4  |Archana |15000  |Mumbai
4 rows selected

```

## 使用 JDBC 程序检索数据

本节介绍如何使用 JDBC 应用程序从 Apache Derby 数据库中的表中检索数据。

如果您想使用网络客户端请求 Derby 网络服务器，请确保服务器已启动并正在运行。网络客户端驱动程序的类名称为 org.apache.derby.jdbc.ClientDriver，URL 为 jdbc:derby://localhost:1527 **DATABASE_NAME** ;create=true;user= **USER_NAME** ;password= **PASSWORD** "

按照下面给出的步骤从 Apache Derby 中的表中检索数据 -

### 第1步：注册驱动程序

要与数据库通信，首先需要注册驱动程序。**Class**类的forName **()**方法接受表示类名的 String 值，将其加载到内存中，内存会自动注册它。使用此方法注册驱动程序。

 **### 第 2 步：获取连接

一般来说，我们与数据库通信的第一步是连接它。Connection类表示与数据库服务器**的**物理连接。**您可以通过调用DriverManager类的****getConnection()**方法来创建连接对象。使用此方法创建连接。

 **### 第三步：创建语句对象

您需要创建一个**Statement**或**PreparedStatement**或**CallableStatement**对象来将SQL语句发送到数据库。您可以分别使用方法**createStatement()**、**prepareStatement()**和**prepareCall()创建它们。**使用适当的方法创建这些对象中的任何一个。

### 步骤 4：执行查询

创建语句后，您需要执行它。Statement类提供了各种方法来执行查询，例如**execute()****方法**来执行返回多个结果集的语句。executeUpdate **()**方法执行 INSERT、UPDATE、DELETE 等查询。返回数据等结果的executeQuery **()**方法。使用这些方法之一并执行之前创建的语句。

 ******### 例子

以下 JDBC 示例演示了如何使用 JDBC 程序从 Apache Derby 中的表中检索数据。在这里，我们使用嵌入式驱动程序连接到名为 exampleDB 的数据库（如果不存在则创建）。

executeQuery **()**方法返回一个**ResultSet**对象，该对象保存语句的结果。**最初结果集指针将位于第一条记录，您可以使用其next()**和**getXXX()**方法打印 ResultSet 对象的内容。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
public class RetrieveData {
   public static void main(String args[]) throws SQLException,
      ClassNotFoundException {
      //Registering the driver
      Class.forName("org.apache.derby.jdbc.EmbeddedDriver");
      //Getting the Connection object
      String URL = "jdbc:derby:sampleDB;create=true";
      Connection conn = DriverManager.getConnection(URL);

      //Creating the Statement object
      4Statement stmt = conn.createStatement();

      //Creating a table and populating it
      String query = "CREATE TABLE Employees("
         + "Id INT NOT NULL GENERATED ALWAYS AS IDENTITY, "
         + "Name VARCHAR(255), Salary INT NOT NULL, "
         + "Location VARCHAR(255), "
         + "PRIMARY KEY (Id))";
      String query = "INSERT INTO Employees("
         + "Name, Salary, Location) VALUES "
         + "('Amit', 30000, 'Hyderabad'), "
         + "('Kalyan', 40000, 'Vishakhapatnam'), "
         + "('Renuka', 50000, 'Delhi'), "
         + "('Archana', 15000, 'Mumbai'), "
         + "('Trupthi', 45000, 'Kochin'), "
         + "('Suchatra', 33000, 'Pune'), "
         + "('Rahul', 39000, 'Lucknow'), "
         + "('Trupti', 45000, 'Kochin')";
      //Executing the query
      String query = "SELECT Id, Name, Salary FROM Employees";
      ResultSet rs = stmt.executeQuery(query);
      while(rs.next()) {
         System.out.println("Id: "+rs.getString("Id"));
         System.out.println("Name: "+rs.getString("Name"));
         System.out.println("Salary: "+rs.getString("Salary"));
         System.out.println(" ");
      }
   }
}

```

### 输出

执行上述程序时，您将得到以下输出。

```
Id: 1
Name: Amit
Salary: 30000

Id: 2
Name: Kalyan
Salary: 43000

Id: 3
Name: Renuka
Salary: 50000

Id: 4
Name: Archana
Salary: 15000

Id: 5
Name: Trupthi
Salary: 45000

Id: 6
Name: Suchatra
Salary: 33000

Id: 7
Name: Rahul
Salary: 39000 

```**********