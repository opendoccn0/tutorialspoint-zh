# Java 和 MySQL - 示例代码

* * *

本章提供了如何创建一个简单的基于 java 的应用程序来访问 MySQL 数据库的示例。这将向您展示如何打开数据库连接、执行 SQL 查询并显示结果。

此模板示例中提到的所有步骤将在本教程的后续章节中进行解释。

## 创建 JDBC 应用程序

构建 JDBC 应用程序涉及以下六个步骤 -

*   **导入包：**要求您包含包含数据库编程所需的 JDBC 类的包。大多数情况下，使用*import java.sql.**就足够了。

*   **打开连接：**需要使用*DriverManager.getConnection()*方法创建一个Connection对象，它代表与数据库的物理连接。

*   **执行查询：**需要使用Statement类型的对象来构建SQL语句并将其提交到数据库。

*   **从结果集中提取数据**- 要求您使用适当的*ResultSet.getXXX()*方法从结果集中检索数据。

*   **清理环境**- 需要显式关闭所有数据库资源，而不是依赖 JVM 的垃圾收集。

## 示例代码

当您将来需要创建自己的 JDBC 应用程序时，此示例示例可以用作模板**。**

该示例代码是根据上一章中完成的环境和数据库设置编写的。

将以下示例复制并粘贴到 TestApplication.java 中，编译并运行如下 -

```
import java.sql.*;

public class TestApplication {
   static final String DB_URL = "jdbc:mysql://localhost/TUTORIALSPOINT";
   static final String USER = "guest";
   static final String PASS = "guest123";
   static final String QUERY = "SELECT id, first, last, age FROM Employees";

   public static void main(String[] args) {
      // Open a connection
      try(Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
         Statement stmt = conn.createStatement();
         ResultSet rs = stmt.executeQuery(QUERY);) {
         // Extract data from result set
         while (rs.next()) {
            // Retrieve by column name
            System.out.print("ID: " + rs.getInt("id"));
            System.out.print(", Age: " + rs.getInt("age"));
            System.out.print(", First: " + rs.getString("first"));
            System.out.println(", Last: " + rs.getString("last"));
         }
      } catch (SQLException e) {
         e.printStackTrace();
      } 
   }
}

```

现在让我们按如下方式编译上面的示例 -

```
C:\>javac TestApplication.java
C:\>

```

当您运行**TestApplication**时，它会产生以下结果 -

```
C:\>java TestApplication
ID: 100, Age: 18, First: Zara, Last: Ali
ID: 101, Age: 25, First: Mahnaz, Last: Fatma
ID: 102, Age: 30, First: Zaid, Last: Khan
ID: 103, Age: 28, First: Sumit, Last: Mittal
C:\>

```