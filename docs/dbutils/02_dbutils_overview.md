# Apache Commons DBUtils - 概述

* * *

Apache Commons DbUtils 库是一个非常小的类集，旨在使 JDBC 调用处理更容易，而不会造成资源泄漏，并具有更清晰的代码。由于 JDBC 资源清理非常繁琐且容易出错，DBUtils 类有助于抽象出样板代码，以便开发人员可以只专注于数据库相关操作。

## DBUtils 的优点

使用 Apache Commons DBUtils 的优点解释如下 -

*   **无资源泄漏**- DBUtils 类确保不会发生资源泄漏。

*   **干净清晰的代码**- DBUtils 类提供干净清晰的代码来执行数据库操作，无需编写清理或资源泄漏预防代码。

*   **Bean 映射**- DBUtils 类支持从结果集中自动填充 javabean。

## DBUtils 设计原则

Apache Commons DBUtils 的设计原则如下：

*   **小**- DBUtils 库非常小，类较少，因此很容易理解和使用。

*   **透明**- DBUtils 库在幕后没有做太多工作。它只需要查询并执行。

*   **快速**- DBUtils 库类不会创建许多后台对象，并且数据库操作执行速度相当快。