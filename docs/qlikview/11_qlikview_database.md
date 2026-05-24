# QlikView - 数据库连接

* * *

QlikView可以连接到大多数流行的数据库，如MySQL、SQL Server、Oracle、Postgress等。它可以将数据和表结构提取到QlikView环境中，并将结果存储在内存中以供进一步分析。连接到任何这些数据库的步骤包括使用 DSN 创建 ODBC 连接，然后使用该 DSN 获取数据。

在本教程中，我们将连接到 MySQL 数据库。本教程假设您有可用的 MySQL 环境。按照以下步骤为 MySQL 创建 ODBC DSN（数据源名称）：[创建 DSN。](https://dev.mysql.com/doc/connector-odbc/en/connector-odbc-configuration-dsn-windows.html)将 DSN 命名为**mysqluserdsn**，或者如果您已经为 MySql 创建了 DSN，则您可能更愿意使用现有的 DSN。

### 连接到数据库

在本章中，我们将使用名为**sakila**的 MySql 内置数据库。我们创建一个新的 QlikView 文档并打开脚本编辑器（按 Control+E）。**在“数据”**选项卡下，我们找到名为“数据库”的部分。从下拉列表中选择 ODBC，然后单击连接。将打开以下窗口。**选择名为mysqluserdns**的 DSN ，然后单击“测试连接”。应出现**“连接测试成功”**消息。

![数据库文件连接](img/4125a590a8cc6c93bf87c0a61cc1a497.png)

### 验证与数据库的连接

连接成功后，将出现以下屏幕，在脚本编辑器的主窗口中显示与数据库的连接。

![数据库连接](img/419eac130990d394fa338b3c78114595.png)

### 选择数据库表

单击上面窗口中的**选择**以获取表和列的列表。在这里，我们创建了 DSN，并将**sakila**作为默认数据库，我们从该数据库中获取表和列的列表。我们可以从数据库下拉列表中选择另一个数据库，如下面的屏幕截图所示。本章我们将继续使用 sakila 数据库。

![数据库选择表](img/f796f46fbc068e65a3f259269dfc225e.png)

### 表加载器脚本

在上面的窗口中单击“确定”后，我们返回主脚本编辑器，显示使用名为**actor**的表的脚本。

![数据库表脚本](img/f708598abb27d4aca500ec2c250d220c.png)

### 在 qvd 文件中显示结果

现在加载到 QlikView 文档中的数据需要永久存储以供进一步分析。为此，我们将编辑脚本以将数据存储为 qvd 文件的形式。按**Control+E**打开编辑脚本窗口并编写以下代码。

在代码中，我们为列指定适当的名称，并在加载语句上方提及表名称。此外，我们还给出了生成的 qvd 文件的存储路径。将此文件另存为**QV_mysql.qvw**

![数据库到qvd](img/61e65da1d399b412c6a41fe648f43cc3.png)

### 使用 qvd 文件

qvd 文件可以加载到主文档中并用于创建图形和表格以进行进一步分析。按**Control+R**重新加载**QV_mysql.qvw**文件，然后在图表向导中单击**“下一步” 。**选择要创建的垂直表，以 actor_id、first_name、last_name 为维度，以 actor_id 的计数为表达式。图表如下所示。

![数据库图表](img/ebe8d28e4cd3c75add838fd497acde81.png)