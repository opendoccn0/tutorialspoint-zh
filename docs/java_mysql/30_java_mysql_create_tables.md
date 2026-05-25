# Java 和 MySQL - 创建表示例

* * *

本章提供了如何使用 JDBC 应用程序创建表的示例。在执行以下示例之前，请确保您已准备好以下内容 -

*   要执行以下示例，您可以将*用户名*和*密码*替换为您的实际用户名和密码。

*   您的 MySQL 已启动并正在运行。

## 所需步骤

使用 JDBC 应用程序创建新数据库需要执行以下步骤 -

*   **导入包**- 要求您包含包含数据库编程所需的 JDBC 类的包。大多数情况下，使用*import java.sql.**就足够了。

*   **打开连接**- 需要使用*DriverManager.getConnection()*方法创建 Connection 对象，该对象表示与数据库服务器的物理连接。

*   **执行查询**- 需要使用 Statement 类型的对象来构建和提交 SQL 语句以在选定的数据库中创建表。

*   **清理环境**- 尝试使用资源自动关闭资源。

## 示例代码

将以下示例复制并粘贴到 TestApplication.java 中，编译并运行如下 -

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;

public class TestApplication {
   static final String DB_URL = "jdbc:mysql://localhost/TUTORIALSPOINT";
   static final String USER = "guest";
   static final String PASS = "guest123";

   public static void main(String[] args) {
      // Open a connection
      try(Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
         Statement stmt = conn.createStatement();
      ) {		      
          String sql = "CREATE TABLE REGISTRATION " +
                   "(id INTEGER not NULL, " +
                   " first VARCHAR(255), " + 
                   " last VARCHAR(255), " + 
                   " age INTEGER, " + 
                   " PRIMARY KEY ( id ))"; 

         stmt.executeUpdate(sql);
         System.out.println("Created table in given database...");   	  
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
Created table in given database...
C:\>

```