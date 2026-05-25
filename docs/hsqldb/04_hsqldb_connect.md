# HSQLDB - 连接

* * *

在安装章节中，我们讨论了如何手动连接数据库。在本章中，我们将讨论如何以编程方式连接数据库（使用Java编程）。

看一下下面的程序，它将启动服务器并在 Java 应用程序和数据库之间创建连接。

## 例子

```
import java.sql.Connection;
import java.sql.DriverManager;

public class ConnectDatabase {
   public static void main(String[] args) {
      Connection con = null;

      try {
         //Registering the HSQLDB JDBC driver
         Class.forName("org.hsqldb.jdbc.JDBCDriver");
         //Creating the connection with HSQLDB
         con = DriverManager.getConnection("jdbc:hsqldb:hsql://localhost/testdb", "SA", "");
         if (con!= null){
            System.out.println("Connection created successfully");

         }else{
            System.out.println("Problem with creating connection");
         }

      }  catch (Exception e) {
         e.printStackTrace(System.out);
      }
   }
}

```

将此代码保存到**ConnectDatabase.java**文件中。您必须使用以下命令启动数据库。

```
\>cd C:\hsqldb-2.3.4\hsqldb
hsqldb>java -classpath lib/hsqldb.jar org.hsqldb.server.Server --database.0
file:hsqldb/demodb --dbname.0 testdb

```

您可以使用以下命令来编译并执行代码。

```
\>javac ConnectDatabase.java
\>java ConnectDatabase

```

执行上述命令后，您将收到以下输出 -

```
Connection created successfully

```