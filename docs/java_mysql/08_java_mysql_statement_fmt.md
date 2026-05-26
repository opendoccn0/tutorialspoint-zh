# Java 和 MySQL - 声明

JDBC `Statement` 接口定义了将 SQL 命令发送到 MySQL 数据库并从数据库检索数据的方法和属性。语句用于对数据库进行通用访问。当您在运行时使用静态 SQL 语句时，它非常有用。`Statement` 接口不能接受参数。

在使用`Statement`对象执行SQL语句之前，您需要使用`Connection`对象的`createStatement()`方法创建一个`Statement`对象，如下例所示：

```java
Statement stmt = null;
try {
   stmt = conn.createStatement( );
   . . .
}
catch (SQLException e) {
   . . .
}
finally {
   . . .
}
```

创建 `Statement` 对象后，您可以使用它的三个执行方法之一来执行 SQL 语句。

*   `boolean execute(String SQL)` - 如果可以检索 `ResultSet` 对象，则返回布尔值 `true`；否则，返回 `false`。使用此方法执行 SQL DDL 语句或需要使用真正的动态 SQL 时。
*   `int executeUpdate(String SQL)` - 返回受 SQL 语句执行影响的行数。使用此方法执行您希望受影响的行数的 SQL 语句 - 例如 `INSERT`、`UPDATE` 或 `DELETE` 语句。
*   `ResultSet executeQuery(String SQL)` - 返回一个 `ResultSet` 对象。当您希望获得结果集时，请使用此方法，就像使用 `SELECT` 语句一样。

## 结束语对象

正如关闭 `Connection` 对象以节省数据库资源一样，出于同样的原因，您也应该关闭 `Statement` 对象。

简单地调用 `close()` 方法即可完成这项工作。如果先关闭 `Connection` 对象，它也会关闭 `Statement` 对象。但是，您应该始终显式关闭 `Statement` 对象以确保正确清理。

```java
Statement stmt = null;
try {
   stmt = conn.createStatement( );
   . . .
}
catch (SQLException e) {
   . . .
}
finally {
   stmt.close();
}
```

我们对资源使用 `try` 来自动处理资源关闭。以下示例演示了上述所有概念。

该代码是根据上一章完成的环境和数据库设置编写的。

将以下示例复制并粘贴到 `TestApplication.java` 中，编译并运行如下 -

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

public class TestApplication {
   static final String DB_URL = "jdbc:mysql://localhost/TUTORIALSPOINT";
   static final String USER = "guest";
   static final String PASS = "guest123";
   static final String QUERY = "SELECT id, first, last, age FROM Employees";
   static final String UPDATE_QUERY = "UPDATE Employees set age=30 WHERE id=103";

   public static void main(String[] args) {
      // Open a connection
      try(Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
         Statement stmt = conn.createStatement();
         ) {
         // Let us check if it returns a true Result Set or not.
         Boolean ret = stmt.execute(UPDATE_QUERY);
         System.out.println("Return value is : " + ret.toString() );

         // Let us update age of the record with ID = 103;
         int rows = stmt.executeUpdate(UPDATE_QUERY);
         System.out.println("Rows impacted : " + rows );

         // Let us select all the records and display them.
         ResultSet rs = stmt.executeQuery(QUERY);

         // Extract data from result set
         while (rs.next()) {
            // Retrieve by column name
            System.out.print("ID: " + rs.getInt("id"));
            System.out.print(", Age: " + rs.getInt("age"));
            System.out.print(", First: " + rs.getString("first"));
            System.out.println(", Last: " + rs.getString("last"));
         }
         rs.close();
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

当您运行`TestApplication`时，它会产生以下结果 -

```
C:\>java TestApplication
Return value is : false
Rows impacted : 1
ID: 100, Age: 18, First: Zara, Last: Ali
ID: 101, Age: 25, First: Mehnaz, Last: Fatma
ID: 102, Age: 30, First: Zaid, Last: Khan
ID: 103, Age: 30, First: Sumit, Last: Mittal
C:\>
```