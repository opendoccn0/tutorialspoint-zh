# JDBC - 删除表示例

* * *

本章提供了如何使用 JDBC 应用程序删除表的示例。在执行以下示例之前，请确保您已准备好以下内容 -

*   要执行以下示例，您可以将*用户名*和*密码*替换为您的实际用户名和密码。

*   您的 MySQL 或您正在使用的任何数据库已启动并正在运行。

**注意**重新格式化 JDBC 教程 这是一个严肃的操作，在继续删除表之前您必须做出坚定的决定，因为表中的所有内容都将丢失。

## 所需步骤

使用 JDBC 应用程序创建新数据库需要执行以下步骤 -

*   **导入包**- 要求您包含包含数据库编程所需的 JDBC 类的包。大多数情况下，使用*import java.sql.**就足够了。

*   **打开连接**- 需要使用*DriverManager.getConnection()*方法创建 Connection 对象，该对象表示与数据库服务器的物理连接。

*   **执行查询**重新格式化 JDBC 教程 需要使用 Statement 类型的对象来构建和提交 SQL 语句以删除所选数据库中的表。

*   **清理环境**重新格式化 JDBC 教程尝试使用资源自动关闭资源。

## 示例代码

将以下示例复制并粘贴到 JDBCExample.java 中，编译并运行如下 -

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;

public class JDBCExample {
   static final String DB_URL = "jdbc:mysql://localhost/TUTORIALSPOINT";
   static final String USER = "guest";
   static final String PASS = "guest123";

   public static void main(String[] args) {
      // Open a connection
      try(Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
         Statement stmt = conn.createStatement();
      ) {		      
         String sql = "DROP TABLE REGISTRATION";
         stmt.executeUpdate(sql);
         System.out.println("Table deleted in given database...");   	  
      } catch (SQLException e) {
         e.printStackTrace();
      } 
   }
}

```

现在让我们按如下方式编译上面的示例 -

```
C:\>javac JDBCExample.java
C:\>

```

当您运行**JDBCExample**时，它​​会产生以下结果 -

```
C:\>java JDBCExample
Table deleted in given database...
C:\>

```