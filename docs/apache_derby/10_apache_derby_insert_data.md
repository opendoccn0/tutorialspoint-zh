# Apache Derby - 插入数据

* * *

插入查询将数据：**新记录**插入表中。

### 句法

以下是 INSERT 语句的基本语法 -

```
ij>INSERT INTO table_name VALUES (column_name1, column_name2, ...);

```

其中，column1、column2 是要插入的行中的列值。

### 例子

**以下 SQL INSERT 语句在 Student 表中插入一个新行，并在id、age、first name**和**Last name**列中插入值。

```
SQL> INSERT INTO Student VALUES (101, 20, 'Zara', 'Ali');

```

### 语法2

或者，您可以通过提及列名称来插入两个特定列，如下所示 -

```
ij>INSERT INTO table_name VALUES (column_name1, column_name2, ...) VALUES
   (value1, value2, ...);

```

**注意**- Apache Derby 自动计算生成的列的值。例如，无需传递本教程前面创建的学生表中 id 列的值。如果您的表已生成列，请使用**语法2**。

### 例子

```
ij> INSERT INTO Student(Age, First_Name, Last_Name) VALUES (21, 'Sucharitha' , 'Tyagi');
1 row inserted/updated/deleted

```

而且，您还可以使用一条语句插入两行，如下所示 -

```
ij>INSERT INTO Student(Age, First_Name, Last_Name) VALUES 
   (20, 'Amit', 'Bhattacharya'), (22, 'Rahul', 'Desai');
2 rows inserted/updated/deleted

```

您可以使用 SELECT 命令验证表的内容（我们将在本教程后面讨论此命令）。

### 语法3

您可以在插入语句中使用另一个查询：

```
INSERT INTO table_Name Query 

```

### 例子

假设，我们在数据库中有一个名为**First_Year的表，如下所示，其列与 Student 表中类似 -**

```
ID |AGE |FIRST_NAME |LAST_NAME
-----------------------------------------------------------------
1  |20  |Raju       |Pendyala
2  |21  |Bhargav    |Prayaga
3  |22  |Deepthi    |Yerramilli 

```

您可以使用上述语法将此表中的值插入到学生表中：

```
ij> INSERT INTO Student (Age, First_Name, Last_Name)
   SELECT Age, First_Name, Last_Name FROM First_Year;
> 3 rows inserted/updated/deleted

```

执行完上述所有插入语句后，Student 表将如下所示 -

```
ID |AGE |FIRST_NAME |LAST_NAME
-------------------------------------------------------------
1  |21  |Sucharitha |Tyagi
2  |20  |Amit       |Bhattacharya
3  |22  |Rahul      |Desai
4  |20  |Raju       |Pendyala
5  |21  |Bhargav    |Prayaga
6  |22  |Deepthi    |Yerramilli 

```

## 使用 JDBC 程序插入数据

本节介绍如何使用 JDBC 应用程序将数据插入 Apache Derby 数据库的表中。

如果您想使用网络客户端请求 Derby 网络服务器，请确保服务器已启动并正在运行。网络客户端驱动程序的类名称为 org.apache.derby.jdbc.ClientDriver，URL 为 jdbc:derby://localhost:1527/ **DATABASE_NAME；**创建=真；用户= **USER_NAME；**密码=**密码**“

按照下面给出的步骤将数据插入 Apache Derby 中的表中 -

### 第1步：注册驱动程序

要与数据库通信，首先需要注册驱动程序。**Class**类的 forName() 方法接受**表示**类名的 String 值，将其加载到内存中，内存会自动注册它。使用此方法注册驱动程序。

 **### 第 2 步：获取连接

一般来说，我们与数据库通信的第一步是连接它。Connection类表示与数据库服务器**的**物理连接。**您可以通过调用DriverManager类的****getConnection()**方法来创建连接对象。使用此方法创建连接。

 **### 第三步：创建语句对象

您需要创建一个**Statement**或**PreparedStatement或CallableStatement**对象来将SQL语句发送到数据库。您可以分别使用方法**createStatement()、prepareStatement()**和**prepareCall()创建它们。**使用适当的方法创建任何这些对象。

### 步骤 4：执行查询

创建语句后，您需要执行它。Statement类提供了各种方法来执行查询，例如**execute()****方法**来执行返回多个结果集的语句。

 **executeUpdate **()**方法执行 INSERT、UPDATE、DELETE 等查询。返回数据等结果的executeQuery **()**方法。使用这些方法之一并执行之前创建的语句。

### 例子

以下 JDBC 示例演示了如何使用 JDBC 程序将数据插入 Apache Derby 中的表中。在这里，我们使用嵌入式驱动程序连接到名为 exampleDB 的数据库（如果不存在则创建）。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;
public class InsertData {
   public static void main(String args[]) throws Exception {
      //Registering the driver
      Class.forName("org.apache.derby.jdbc.EmbeddedDriver");
      //Getting the Connection object
      String URL = "jdbc:derby:SampleDB;create=true";
      Connection conn = DriverManager.getConnection(URL);

      //Creating the Statement object
      Statement stmt = conn.createStatement();

      //Creating a table and populating
      String query = "CREATE TABLE Employees("
         + "Id INT NOT NULL GENERATED ALWAYS AS IDENTITY, "
         + "Name VARCHAR(255), Salary INT NOT NULL, "
         + "Location VARCHAR(255), "
         + "PRIMARY KEY (Id))";
      //Executing the query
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
      stmt.execute(query);
      System.out.println("Values inserted");
   }
}

```

### 输出

执行上述程序时，您将得到以下输出 -

```
Values inserted

```******