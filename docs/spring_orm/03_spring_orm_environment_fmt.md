# Spring ORM - 环境设置

本章将指导您如何准备开发环境以开始使用 Spring 框架。它还将教您如何在设置 Spring 框架之前在您的计算机上设置 JDK、Maven 和 Eclipse。

## 设置 Java 开发工具包 (JDK)

[您可以从 Oracle 的 Java 站点 - Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载最新版本的 SDK 。您将在下载的文件中找到安装 JDK 的说明，按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 Windows 并已将 JDK 安装在 `C:\jdk-11.0.11` 中，则必须将以下行放入 `C:\autoexec.bat` 文件中。

```
set PATH=C:\jdk-11.0.11;%PATH% 
set JAVA_HOME=C:\jdk-11.0.11 
```

或者，在 Windows NT/2000/XP 上，您必须右键单击“我的电脑”，选择“属性”→“高级”→“环境变量”。然后，您必须更新 `PATH` 值并单击“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 `/usr/local/jdk-11.0.11` 中并且您使用 C shell，则必须将以下内容放入 `.cshrc` 文件中。

```
setenv PATH /usr/local/jdk-11.0.11/bin:$PATH 
setenv JAVA_HOME /usr/local/jdk-11.0.11
```

或者，如果您使用集成开发环境 (IDE)，如 Borland JBuilder、Eclipse、IntelliJ IDEA 或 Sun ONE Studio，则必须编译并运行一个简单的程序来确认 IDE 知道您安装了 Java 的位置。否则，您将必须按照 IDE 文档中的规定进行正确的设置。

## 设置 Eclipse IDE

本教程中的所有示例都是使用 Eclipse IDE 编写的。因此，我们建议您应该在计算机上安装最新版本的 Eclipse。

[要安装 Eclipse IDE，请从 www.eclipse.org/downloads/](https://www.eclipse.org/downloads/) 下载最新的 Eclipse 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 `C:\eclipse` 中，或在 Linux/Unix 上的 `/usr/local/eclipse` 中，最后适当地设置 `PATH` 变量。

Eclipse 可以通过在 Windows 机器上执行以下命令来启动，或者只需双击 `eclipse.exe`

```
C:\eclipse\eclipse.exe 
```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 Eclipse -

```
/usr/local/eclipse/eclipse
```

成功启动后，如果一切正常，那么它应该显示以下结果 -

![Eclipse 主页](img/a5625fed4c728b2daa44c4711c76f2db.png)

## 安装 MySQL 数据库

当然，您需要的最重要的东西是一个实际运行的数据库，其中包含可以查询和修改的表。

*   **MySQL DB** - MySQL 是一个开源数据库。[您可以从 MySQL 官方网站](https://dev.mysql.com/downloads/mysql)下载它。我们建议下载完整的 Windows 安装。

    此外，下载并安装[MySQL Administrator](https://dev.mysql.com/downloads/gui-tools/)以及[MySQL Query Browser。](https://dev.mysql.com/downloads/gui-tools/)这些是基于 GUI 的工具，可以让您的开发变得更加容易。

    [最后，下载 MySQL Connector/J](https://dev.mysql.com/downloads/connector/j/3.1.html)（MySQL JDBC 驱动程序）并将其解压到一个方便的目录中。出于本教程的目的，我们假设您已将驱动程序安装在 `C:\Program Files\MySQL\mysql-connector-java-5.1.8` 中。

    因此，将 `CLASSPATH` 变量设置为 `C:\Program Files\MySQL\mysql-connector-java-5.1.8\mysql-connector-java-5.1.8-bin.jar`。您的驱动程序版本可能会因您的安装而异。

## 设置数据库凭证

当我们安装 MySQL 数据库时，其管理员 ID 被设置为 `root`，并且可以设置您选择的密码。

使用 `root` ID 和密码，您可以创建另一个用户 ID 和密码，也可以将 `root` ID 和密码用于 JDBC 应用程序。

有各种数据库操作，例如数据库创建和删除，需要管理员 ID 和密码。

如果您没有足够的权限来创建新用户，那么您可以要求数据库管理员 (DBA) 为您创建用户 ID 和密码。

## 创建数据库

要创建 `TUTORIALSPOINT` 数据库，请使用以下步骤 -

### 步骤1

打开命令提示符并更改为安装目录，如下所示 -

```
C:\>
C:\>cd Program Files\MySQL\bin
C:\Program Files\MySQL\bin>
```

**注意-** `mysqld.exe` 的路径可能会有所不同，具体取决于系统上 MySQL 的安装位置。您还可以查看有关如何启动和停止数据库服务器的文档。

### 第2步

如果数据库服务器尚未运行，请执行以下命令来启动它。

```
C:\Program Files\MySQL\bin>mysqld
C:\Program Files\MySQL\bin>
```

### 步骤3

通过执行以下命令创建 `TUTORIALSPOINT` 数据库 -

```
C:\Program Files\MySQL\bin> create database TUTORIALSPOINT;
```

**注意-** `mysqld.exe` 的路径可能会有所不同，具体取决于系统上 MySQL 的安装位置。您还可以查看有关如何启动和停止数据库服务器的文档。

要完整了解 MySQL 数据库，请学习[MySQL 教程](/mysql/index.htm "MySQL 教程")。

## 设置 Maven

在本教程中，我们使用 Maven 来运行和构建基于 Spring 的示例。按照[Maven - 环境设置](/maven/maven_environment_setup.htm)安装 Maven。