# JDBC - 环境设置

* * *

要开始使用 JDBC 进行开发，您应该按照下面所示的步骤设置 JDBC 环境。我们假设您正在 Windows 平台上工作。

## 安装Java

Java SE 可供免费下载。要下载，请[单击此处](https://www.oracle.com/technetwork/java/javase/downloads/jdk9-downloads-3848520.html)，请下载与您的操作系统兼容的版本。

按照说明下载 Java，然后运行**​​.exe**以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录。

### 设置 Windows 2000/XP 的路径

假设您已将 Java 安装在 c:\Program Files\java\jdk 目录中 -

*   右键单击“我的电脑”并选择“属性”。

*   单击“高级”选项卡下的“环境变量”按钮。

*   现在，编辑“Path”变量并在其末尾添加 Java 可执行文件目录的路径。例如，如果路径当前设置为`C:\Windows\System32`，则按以下方式编辑它

```
C:\Windows\System32;c:\Program Files\java\jdk\bin

```

### 设置Windows 95/98/ME的路径

假设您已将 Java 安装在 c:\Program Files\java\jdk 目录中 -

*   编辑“C:\autoexec.bat”文件并在末尾添加以下行 -

```
SET PATH = %PATH%;C:\Program Files\java\jdk\bin

```

### 设置 Linux、UNIX、Solaris、FreeBSD 的路径

应将环境变量 PATH 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

**例如，如果您使用 bash 作为 shell，那么您可以在.bashrc**末尾添加以下行-

```
export PATH = /path/to/java:$PATH'

```

当您安装 J2SE 开发工具包时，您会自动获得 JDBC 包**java.sql**和**javax.sql**。

## 安装数据库

当然，您需要的最重要的东西是一个实际运行的数据库，其中包含可以查询和修改的表。

安装最适合您的数据库。您可以有很多选择，最常见的是 -

*   **MySQL DB** - MySQL 是一个开源数据库。[您可以从MySQL 官方网站](https://dev.mysql.com/downloads/mysql)下载它。我们建议下载完整的 Windows 安装。

    此外，下载并安装[MySQL Administrator](https://dev.mysql.com/downloads/gui-tools/)以及[MySQL Query Browser。](https://dev.mysql.com/downloads/gui-tools/)这些是基于 GUI 的工具，可以让您的开发变得更加容易。

    [最后，下载MySQL Connector/J](https://dev.mysql.com/downloads/connector/j/3.1.html)（MySQL JDBC 驱动程序）并将其解压到一个方便的目录中。出于本教程的目的，我们假设您已将驱动程序安装在 C:\Program Files\MySQL\mysql-connector-java-5.1.8 中。

    因此，将 CLASSPATH 变量设置为 C:\Program Files\MySQL\mysql-connector-java-5.1.8\mysql-connector-java-5.1.8-bin.jar。您的驱动程序版本可能会因您的安装而异。

## 设置数据库凭证

当我们安装 MySQL 数据库时，其管理员 ID 被设置为**root**，并且可以设置您选择的密码。

使用 root ID 和密码，您可以创建另一个用户 ID 和密码，也可以将 root ID 和密码用于 JDBC 应用程序。

有各种数据库操作，例如数据库创建和删除，需要管理员 ID 和密码。

对于 JDBC 教程的其余部分，我们将使用 MySQL 数据库，其中**guest**作为 ID，**guest123**作为密码。

如果您没有足够的权限来创建新用户，那么您可以要求数据库管理员 (DBA) 为您创建用户 ID 和密码。

## 创建数据库

要创建**TUTORIALSPOINT**数据库，请使用以下步骤 -

## 步骤1

打开**命令提示符**并更改为安装目录，如下所示 -

```
C:\>
C:\>cd Program Files\MySQL\bin
C:\Program Files\MySQL\bin>

```

**注意-** **mysqld.exe**的路径可能会有所不同，具体取决于系统上 MySQL 的安装位置。您还可以查看有关如何启动和停止数据库服务器的文档。

## 第2步

如果数据库服务器尚未运行，请执行以下命令来启动它。

```
C:\Program Files\MySQL\bin>mysqld
C:\Program Files\MySQL\bin>

```

## 步骤3

通过执行以下命令创建**TUTORIALSPOINT数据库 -**

```
C:\Program Files\MySQL\bin> mysqladmin create TUTORIALSPOINT -u guest -p
Enter password: ********
C:\Program Files\MySQL\bin>

```

## 创建表

要在 TUTORIALSPOINT 数据库中创建**员工**表，请使用以下步骤 -

## 步骤1

打开**命令提示符**并更改为安装目录，如下所示 -

```
C:\>
C:\>cd Program Files\MySQL\bin
C:\Program Files\MySQL\bin>

```

## 第2步

登录数据库如下 -

```
C:\Program Files\MySQL\bin>mysql -u guest -p
Enter password: ********
mysql>

```

## 步骤3

创建表**Employees**如下 -

```
mysql> use TUTORIALSPOINT;
mysql> create table Employees
    -> (
    -> id int not null,
    -> age int not null,
    -> first varchar (255),
    -> last varchar (255)
    -> );
Query OK, 0 rows affected (0.08 sec)
mysql>

```

## 创建数据记录

最后，您在 Employee 表中创建几条记录，如下所示 -

```
mysql> INSERT INTO Employees VALUES (100, 18, 'Zara', 'Ali');
Query OK, 1 row affected (0.05 sec)

mysql> INSERT INTO Employees VALUES (101, 25, 'Mahnaz', 'Fatma');
Query OK, 1 row affected (0.00 sec)

mysql> INSERT INTO Employees VALUES (102, 30, 'Zaid', 'Khan');
Query OK, 1 row affected (0.00 sec)

mysql> INSERT INTO Employees VALUES (103, 28, 'Sumit', 'Mittal');
Query OK, 1 row affected (0.00 sec)

mysql>

```

要完整了解 MySQL 数据库，请学习[MySQL 教程](/mysql/index.htm "MySQL 教程")。

现在您已准备好开始尝试 JDBC。下一章为您提供了有关 JDBC 编程的示例。