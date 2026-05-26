# HSQLDB - 删除子句

每当您想要从任何 HSQLDB 表中删除记录时，都可以使用 `DELETE FROM` 命令。

## 句法

以下是从 HSQLDB 表中删除数据的 `DELETE` 命令的通用语法。

```
DELETE FROM table_name [WHERE Clause]
```

*   如果未指定 `WHERE` 子句，则将从给定 MySQL 表中删除所有记录。
*   您可以使用 `WHERE` 子句指定任何条件。
*   您一次可以删除单个表中的记录。

## 例子

让我们考虑一个示例，从 id 为 `105` 的名为 `tutorials_tbl` 的表中删除记录数据。以下是实现给定示例的查询。

```
DELETE FROM tutorials_tbl WHERE id = 105;
```

执行上述查询后，您将收到以下输出：

```
(1) rows effected
```

## HSQLDB – JDBC 程序

下面是实现给定示例的 JDBC 程序。将以下程序保存到 `DeleteQuery.java` 中。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.Statement;

public class DeleteQuery {

    public static void main(String[] args) {
        Connection con = null;
        Statement stmt = null;
        int result = 0;

        try {
            Class.forName("org.hsqldb.jdbc.JDBCDriver");
            con = DriverManager.getConnection(
                "jdbc:hsqldb:hsql://localhost/testdb", "SA", "");
            stmt = con.createStatement();
            result = stmt.executeUpdate(
                "DELETE FROM tutorials_tbl   WHERE id=105");
        } catch (Exception e) {
            e.printStackTrace(System.out);
        }
        System.out.println(result+" Rows effected");
    }
}
```

您可以使用以下命令启动数据库。

```
>cd C:\hsqldb-2.3.4\hsqldb
hsqldb>java -classpath lib/hsqldb.jar org.hsqldb.server.Server --database.0 file:hsqldb/demodb --dbname.0 testdb
```

使用以下命令编译并执行上述程序。

```
>javac DeleteQuery.java
>java DeleteQuery
```

执行上述命令后，您将收到以下输出：

```
1 Rows effected
```