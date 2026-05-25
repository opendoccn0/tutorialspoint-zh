# DynamoDB - 操作工具

* * *

DynamoDB 提供了三种执行操作的选项：基于 Web 的 GUI 控制台、JavaScript shell 和您选择的编程语言。

在本教程中，我们将重点介绍如何使用 GUI 控制台和 Java 语言，以实现清晰度和概念理解。

## 图形用户界面控制台

GUI 控制台或适用于 Amazon DynamoDB 的 AWS 管理控制台可在以下地址找到 - [https://console.aws.amazon.com/dynamodb/home](https://console.aws.amazon.com/dynamodb/home)

它允许您执行以下任务 -

*   增删改查
*   查看表项目
*   执行表查询
*   设置表容量监控警报
*   实时查看表指标
*   查看表警报

![图形用户界面控制台](img/779e7b59a0657b9fad86c7bfee57682d.png)

如果您的 DynamoDB 账户没有表，则在访问时，它会指导您创建表。它的主屏幕提供了三个用于执行常见操作的快捷方式 -

*   创建表
*   添加和查询表
*   监控和管理表

## JavaScript 外壳

DynamoDB 包含一个交互式 JavaScript shell。shell 在 Web 浏览器内运行，推荐的浏览器包括 Firefox 和 Chrome。

![JavaScript 外壳](img/23e70242d1c7780a81e7d555290cba0a.png)

***注意**- 使用其他浏览器可能会导致错误。*

通过打开 Web 浏览器并输入以下地址来访问 shell - **http://localhost:8000/shell**

通过在左侧窗格中输入 JavaScript 来使用 shell，然后单击左侧窗格右上角的“Play”图标按钮来运行代码。代码结果显示在右侧窗格中。

### DynamoDB 和 Java

利用 Java 开发环境将 Java 与 DynamoDB 结合使用。操作符合正常的 Java 语法和结构。