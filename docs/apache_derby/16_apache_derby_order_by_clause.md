# Apache Derby - 按条款排序

* * *

ORDER BY 子句用于按照使用关键字的顺序排列结果集的内容，ASC 表示升序，DESC 表示降序。如果您不提及其中任何一个，则内容将默认按升序排列。

### 句法

以下是 ORDER BY 子句的语法 -

```
SELECT * FROM table_name ORDER BY column_name ASC|DESC.

```

### 例子

假设我们在数据库中有一个名为Employees的表，其中包含以下记录 -

```
ID |NAME    |SALARY |LOCATION
------------------------------------------------------------------------------
1  |Amit    |30000  |Vijayawada
2  |Kalyan  |40000  |Vishakhapatnam
3  |Renuka  |50000  |Delhi
4  |Archana |15000  |Vijayawada
5  |Trupthi |45000  |Kochin
6  |Suchatra|33000  |Vijayawada
7  |Rahul   |39000  |Lucknow 

```

以下查询根据 Employee 的姓名按升序排列表的内容。

```
ij> SELECT * FROM Employees ORDER BY Name;

```

这将生成以下输出 -

```
ID |NAME    |SALARY |LOCATION
---------------------------------------------------------------
1  |Amit    |30000  |Hyderabad
4  |Archana |15000  |Mumbai
2  |Kalyan  |40000  |Vishakhapatnam 
7  |Rahul   |39000  |Lucknow
3  |Renuka  |50000  |Delhi
6  |Suchatra|33000  |Pune
5  |Trupthi |45000  |Kochin
7 rows selected

```

同样，以下查询根据员工的工资按降序排列表的内容 -

```
ij> SELECT * FROM Employees ORDER BY Salary DESC;

```

这将生成以下输出 -

```
ID |NAME     |SALARY |LOCATION
---------------------------------------------------------------
3  |Renuka   |50000  |Delhi
5  |Trupthi  |45000  |Kochin
2  |Kalyan   |40000  |Vishakhapatnam
7  |Rahul    |39000  |Lucknow
6  |Suchatra |33000  |Pune
1  |Amit     |30000  |Hyderabad
4  |Archana  |15000  |Mumbai
7 rows selected

```

## 使用 JDBC 程序对数据进行排序

本节介绍如何使用 JDBC 对 Derby 中表的内容进行排序。您可以使用 ORDER BY 子句和关键字 ASC（表示升序）和 DSC（表示降序）按顺序排列记录。

如果您想使用网络客户端请求 Derby 网络服务器，请确保服务器已启动并正在运行。网络客户端驱动程序的类名称为 org.apache.derby.jdbc.ClientDriver，URL 为 jdbc:derby://localhost:1527/ **DATABASE_NAME；**创建=真；用户= **USER_NAME；**密码=**密码**“。

按照下面给出的步骤对 Apache Derby 中的表记录进行排序 -

### 第1步：注册驱动程序

要与数据库通信，首先需要注册驱动程序。**Class**类的forName **()**方法接受表示类名的 String 值，将其加载到内存中，内存会自动注册它。使用此方法注册驱动程序。

 **### 第 2 步：获取连接

一般来说，我们与数据库通信的第一步是连接它。Connection类表示与数据库服务器**的**物理连接。**您可以通过调用DriverManager类的****getConnection()**方法来创建连接对象。使用此方法创建连接。

 **### 第三步：创建语句对象

您需要创建一个**Statement**或**PreparedStatement**或**CallableStatement**对象来将SQL语句发送到数据库。您可以分别使用方法**createStatement()、prepareStatement() 和prepareCall()创建它们。**使用适当的方法创建这些对象中的任何一个。

### 步骤 4：执行查询

创建语句后，您需要执行它。Statement类提供了各种方法来执行查询，例如**execute()****方法**来执行返回多个结果集的语句。executeUpdate **()**方法执行 INSERT、UPDATE、DELETE 等查询。executeQuery **()**方法返回数据。使用这两种方法之一并执行之前创建的语句。

 ******### 例子

以下 JDBC 示例演示了如何使用 JDBC 程序对 Apache Derby 中的表的记录进行排序。在这里，我们使用嵌入式驱动程序连接到名为 exampleDB 的数据库（如果不存在则创建）。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
public class SortData {
   public static void main(String args[]) throws SQLException, ClassNotFoundException {
      //Registering the driver
      Class.forName("org.apache.derby.jdbc.EmbeddedDriver");

      //Getting the Connection object
      String URL = "jdbc:derby:SampleDB;create=true";
      Connection conn = DriverManager.getConnection(URL);

      //Creating the Statement object
      Statement stmt = conn.createStatement();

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
      String query = "SELECT Location, SUM(Salary) " + "from Employees GROUP BY Location";
      ResultSet rs = stmt.executeQuery(query);
      while(rs.next()) {
         System.out.println("Salary: "+rs.getString(1));
         System.out.println("Location: "+rs.getString(2));
         System.out.println(" ");
      }
   }
}

```

### 输出

执行上述程序时，您将得到以下输出 -

```
Salary: Chennai
Location: 43000

Salary: Delhi
Location: 50000

Salary: Hyderabad
Location: 30000

Salary: Kochin
Location: 45000

Salary: Lucknow
Location: 39000

Salary: Mumbai
Location: 15000

Salary: Pune
Location: 33000 

```**********