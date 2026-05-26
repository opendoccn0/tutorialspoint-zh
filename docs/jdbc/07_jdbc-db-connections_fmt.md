# JDBC - 数据库连接

安装适当的驱动程序后，就可以使用 JDBC 建立数据库连接了。

建立 JDBC 连接所涉及的编程相当简单。以下是这四个简单的步骤：

*   **导入 JDBC 包** - 将`导入`语句添加到 Java 程序中，以导入 Java 代码中所需的类。
*   **注册 JDBC 驱动程序** - 此步骤使 JVM 将所需的驱动程序实现加载到内存中，以便它可以满足您的 JDBC 请求。
*   **数据库 URL 公式** - 这是为了创建一个格式正确的地址，指向您想要连接的数据库。
*   **创建连接对象** - 最后，编写对`DriverManager`对象的`getConnection()`方法的调用来建立实际的数据库连接。

## 导入 JDBC 包

`Import`语句告诉 Java 编译器在哪里可以找到您在代码中引用的类，并且这些语句被放置在源代码的最开头。

要使用标准 JDBC 包（允许您选择、插入、更新和删除 SQL 表中的数据），请将以下`导入`添加到源代码中：

```java
import java.sql.* ;  // for standard JDBC programs
import java.math.* ; // for BigDecimal and BigInteger support
```

## 注册 JDBC 驱动程序

在使用该驱动程序之前，您必须在程序中注册该驱动程序。注册驱动程序是将Oracle驱动程序的类文件加载到内存中的过程，因此可以将其用作JDBC接口的实现。

您只需在程序中进行一次此注册。您可以通过两种方式之一注册驱动程序。

### 方法一 - Class.forName()

注册驱动程序最常见的方法是使用 Java 的`Class.forName()`方法，将驱动程序的类文件动态加载到内存中，内存会自动注册它。此方法更可取，因为它允许您使驱动程序注册可配置且可移植。

以下示例使用`Class.forName()`注册 Oracle 驱动程序：

```java
try {
   Class.forName("oracle.jdbc.driver.OracleDriver");
}
catch(ClassNotFoundException ex) {
   System.out.println("Error: unable to load driver class!");
   System.exit(1);
}
```

您可以使用`getInstance()`方法来解决不兼容的 JVM，但是您必须为两个额外的异常编写代码，如下所示：

```java
try {
   Class.forName("oracle.jdbc.driver.OracleDriver").newInstance();
}
catch(ClassNotFoundException ex) {
   System.out.println("Error: unable to load driver class!");
   System.exit(1);
catch(IllegalAccessException ex) {
   System.out.println("Error: access problem while loading!");
   System.exit(2);
catch(InstantiationException ex) {
   System.out.println("Error: unable to instantiate driver!");
   System.exit(3);
}
```

### 方法二 - DriverManager.registerDriver()

注册驱动程序的第二种方法是使用静态`DriverManager.registerDriver()`方法。

如果您使用的是不兼容 JDK 的 JVM（例如 Microsoft 提供的 JVM），则应该使用`registerDriver()`方法。

以下示例使用`registerDriver()`注册 Oracle 驱动程序：

```java
try {
   Driver myDriver = new oracle.jdbc.driver.OracleDriver();
   DriverManager.registerDriver( myDriver );
}
catch(ClassNotFoundException ex) {
   System.out.println("Error: unable to load driver class!");
   System.exit(1);
}
```

## 数据库 URL 制定

加载驱动程序后，您可以使用`DriverManager.getConnection()`方法建立连接。为了便于参考，让我列出三个重载的`DriverManager.getConnection()`方法：

*   `getConnection(String url)`
*   `getConnection(String url, Properties prop)`
*   `getConnection(String url, String user, String password)`

这里每个表单都需要一个数据库 URL。数据库 URL 是指向您的数据库的地址。

大多数与建立连接相关的问题都发生在制定数据库 URL 的地方。

下表列出了流行的 JDBC 驱动程序名称和数据库 URL。

| 关系型数据库管理系统 | JDBC 驱动程序名称 | 网址格式 |
| :--- | :--- | :--- |
| MySQL | `com.mysql.jdbc.Driver` | `jdbc:mysql://`主机名/数据库名 |
| 甲骨文公司 | `oracle.jdbc.driver.OracleDriver` | `jdbc:oracle:thin:@`主机名:端口号:数据库名称 |
| 数据库2 | `COM.ibm.db2.jdbc.net.DB2Driver` | `jdbc:db2:`主机名:端口号/数据库名称 |
| 赛贝斯 | `com.sybase.jdbc.SybDriver` | `jdbc:sybase:Tds:`主机名:端口号/数据库名称 |

URL 格式中所有突出显示的部分都是静态的，您只需根据数据库设置更改其余部分。

## 创建连接对象

我们列出了三种形式的`DriverManager.getConnection()`方法来创建连接对象。

### 使用带有用户名和密码的数据库 URL

`getConnection()`最常用的形式要求您传递数据库 URL、`用户名`和`密码`。

假设您使用 Oracle 的`瘦`驱动程序，您将为 URL 的数据库部分指定 `host:port:databaseName` 值。

如果您有一个 TCP/IP 地址为 `192.0.0.1`、主机名为 `amrood` 的主机，并且您的 Oracle 侦听器配置为侦听端口 `1521`，并且您的数据库名称为 `EMP`，则完整的数据库 URL 将是：

```
jdbc:oracle:thin:@amrood:1521:EMP
```

现在您必须使用适当的用户名和密码调用 `getConnection()` 方法来获取`Connection`对象，如下所示：

```java
String URL = "jdbc:oracle:thin:@amrood:1521:EMP";
String USER = "username";
String PASS = "password"
Connection conn = DriverManager.getConnection(URL, USER, PASS);
```

### 仅使用数据库 URL

`DriverManager.getConnection()`方法的第二种形式只需要一个数据库 URL：

```java
DriverManager.getConnection(String url);
```

然而，在这种情况下，数据库 URL 包括用户名和密码，并具有以下一般形式：

```
jdbc:oracle:driver:username/password@database
```

因此，可以按如下方式创建上述连接：

```java
String URL = "jdbc:oracle:thin:username/password@amrood:1521:EMP";
Connection conn = DriverManager.getConnection(URL);
```

### 使用数据库 URL 和属性对象

`DriverManager.getConnection()`方法的第三种形式需要数据库 URL 和 `Properties` 对象：

```java
DriverManager.getConnection(String url, Properties info);
```

`Properties`对象保存一组关键字-值对。它用于在调用 `getConnection()` 方法期间将驱动程序属性传递给驱动程序。

要建立与前面示例相同的连接，请使用以下代码：

```java
import java.util.*;

String URL = "jdbc:oracle:thin:@amrood:1521:EMP";
Properties info = new Properties( );
info.put( "user", "username" );
info.put( "password", "password" );

Connection conn = DriverManager.getConnection(URL, info);
```

## 关闭 JDBC 连接

在 JDBC 程序结束时，需要显式关闭与数据库的所有连接以结束每个数据库会话。但是，如果您忘记了，Java 的垃圾收集器将在清理陈旧对象时关闭连接。

依赖垃圾收集，尤其是在数据库编程中，是一种非常糟糕的编程实践。您应该养成始终使用与连接对象关联的 `close()` 方法关闭连接的习惯。

为了确保连接关闭，您可以在代码中提供“finally”块。无论是否发生异常，`finally`块都会执行。

要关闭上面打开的连接，您应该调用 `close()` 方法，如下所示：

```java
conn.close();
```

显式关闭连接可以节省 DBMS 资源，这会让数据库管理员感到高兴。

为了更好地理解，我们建议您学习我们的[JDBC - 示例代码教程](/jdbc/jdbc-sample-code.htm)。