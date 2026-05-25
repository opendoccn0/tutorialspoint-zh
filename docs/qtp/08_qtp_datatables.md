# QTP - 数据表

* * *

DataTable 与 Microsoft Excel 类似，可以帮助测试人员创建可用于多次运行 Action 的数据驱动测试用例。有两种类型的数据表 -

*   **本地数据表**- 每个操作都有自己的私有数据表，也称为本地数据表，也可以跨操作访问。

*   **全局数据表**- 每个测试都有一个可跨操作访问的全局数据表。

可以从 QTP 的“数据”选项卡访问数据表，如下所示 -

![QTP中的数据表](img/d34aec7581736425e01ddf7ef9d88e4a.png)

要执行某个指定迭代次数的测试用例，可以在“测试设置”对话框中设置全局数据表的迭代，可以使用“文件”→“设置”→“运行”(Tab) 访问该对话框，如下所示 -

![QTP中的数据表](img/678508e10eaaf3c5dc0ada9318dcfcf2.png)

### 例子

例如，如果用户想要参数化可以使用[http://easycalculation.com/compound-interest.php](http://easycalculation.com/compound-interest.php)访问的[http://easycalculation.com/](http://easycalculation.com/)的“复合兴趣” 。可以如下所示创建参数。Excel 的大部分功能也可以在数据表中使用。

![QTP中的数据表](img/49be55ef36e47f838632d7c9491a80e4.png)

## 数据表操作

访问 DataTable 的对象分为三种类型。通过遍历以下内容可以很好地理解数据表操作 -

| 先生。 | 对象类型和描述 |
| 1 | [数据表方法](/qtp/qtp_data_table_methods.htm)提供有关数据表方法的详细信息。 |
| 2 | [DTParameter 对象方法](/qtp/qtp_dt_parameter.htm)提供有关 DTParameter 方法的详细信息。 |
| 3 | [DTSheet 对象方法](/qtp/qtp_dt_sheet.htm)提供有关 DTSheet 方法的详细信息。 |