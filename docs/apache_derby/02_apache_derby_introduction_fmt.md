# Apache Derby - 简介

***

Apache Derby 是一个**关系数据库管理系统**，完全基于 Java 编程语言（编写/实现）。它是由 Apache 软件基金会开发的开源数据库。

Oracle 发布了 Apache Derby 的等效项，名称为 JavaDB。

## Apache Derby 的特点

以下是 Derby 数据库的显着特征 -

*   **平台无关**- Derby 使用光盘数据库格式，其中的数据库存储在光盘中与数据库同名的目录中的文件中。
*   **不修改数据**- 因此，您可以将 derby 数据库移动到其他计算机而无需修改数据。
*   **事务支持**- Derby 为事务提供完整的支持，确保数据完整性。
*   **包括数据库**- 您可以将预构建/现有数据库包含到当前的德比应用程序中。
*   **占用空间更少**- Derby 数据库占用空间小，即占用空间少，并且易于使用和部署。
*   **嵌入 Java 应用程序**- Derby 提供了一个嵌入式数据库引擎，可以嵌入到 Java 应用程序中，并且它将在与应用程序相同的 JVM 中运行。只需加载驱动程序即可启动数据库并随应用程序一起停止。

## Apache Derby 的局限性

以下是 Apache Derby 的限制 -

*   Derby 不支持 BLOB 和 LONGVARCHAR 等数据类型的索引。
*   如果 Derby 没有足够的磁盘空间，它将立即关闭。

## 数据存储

在存储数据时，Apache Derby 遵循一个称为`conglomerate`的概念。在这种情况下，表的数据将存储在单独的文件中。同样，表的每个索引也存储在单独的文件中。因此，数据库中的每个表或索引都会有一个单独的文件。

## Apache Derby 库/组件

Apache Derby 发行版提供了各种组件。在您下载的 apache 发行版的 lib 文件夹中，您可以观察代表各种组件的 jar 文件。

| JAR 文件 | 组件 | 描述 |
| :--- | :--- | :--- |
| `derby.jar` | 数据库引擎和 JDBC 驱动程序 | Apache Derby 的数据库引擎是一个嵌入式关系数据库引擎，支持 JDBC 和 SQL API。它也充当嵌入式驱动程序，通过它您可以使用 Java 应用程序与 Derby 进行通信。 |
| `derbynet.jar` `derbyrun.jar` | 网络服务器 | Apache Derby 的网络服务器提供客户端服务器功能，客户端可以通过网络连接到 Derby 服务器。 |
| `derbyclient.jar` | 网络客户端 JDBC 驱动程序 | |
| `derbytools.jar` | 命令行工具 | 该 jar 文件包含`sysinfo`、`ij`和`dblook`等工具。 |
| `derbyoptionaltools.jar` | 可选的命令行实用程序（工具） | 该 jar 文件提供了可选工具：databaseMetaData 可选工具、foreignViews 可选工具、luceneSupport 可选工具、rawDBReader 可选工具、simpleJson 可选工具等 |
| `derbyLocale_XX.jar` | 用于本地化消息的 JAR 文件 | 除了上面提到的 jar 文件之外，您还可以看到几个 `derbyLocale_XX.jar`（es、fr、hu、it、ja 等）。使用这些，您可以本地化 Apache Derby 的消息。 |