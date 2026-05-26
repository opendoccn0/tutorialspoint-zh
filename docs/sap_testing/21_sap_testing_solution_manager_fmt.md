# SAP 测试 - 解决方案经理

* * *

要执行 SAP Automation 测试，需要在 SAP TAO、SAP Solution Manager 和要测试的系统之间建立通信。

要设置此配置，您需要 SAP SOLMAN 的管理授权。这是访问和修改数据表内容所必需的。

T 代码：`SE16`

您需要显示表名称：`AGS_TAO_SETTING` 并将 `AGS_TAO_ENABLE_SM_SETUP` 的值更改为 ON。

接下来，检查 SAP TAO 和 Solution Manager 的兼容性矩阵。SAP TAO 3.0 包含一个流程分析器记录向导，可用于简化测试记录。

**注意**- SAP TAO 3.0 是 Solution Manager 7.1 的组件，不支持 Solution Manager 7.0。打开 SAP Solution Manager 配置工作中心并运行事务代码 - `SOLMAN_SETUP`。

打开 SAP Logon，在 logon 下添加要测试的系统。

![打开 SAP 登录](img/5fef366c23e4600ee50e8410a954a7c9.png)

## 如何将 SAP SOLMAN 连接到 TAO？

转至 SAP TAO 并登录，然后在列表中选择 SAP SOLMAN。SAP TAO 中的系统列表是从 SAP 登录的配置文件中获取的。要在 SAP TAO 中添加系统，您需要在 SAP Logon 中添加新系统并刷新 TAO 中的列表。

![解决方案经理](img/335cf3f754a97dc539e1500bc711a62f.png)

输入登录凭据并单击登录。SAP TAO 将连接到 SAP Solution Manager，并且 TAO 配置向导将打开。