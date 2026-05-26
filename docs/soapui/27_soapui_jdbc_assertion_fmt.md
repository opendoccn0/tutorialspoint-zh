# SoapUI - JDBC 断言

---

JDBC 请求还可以利用 SOAP 请求 TestSteps 的大多数断言。在 SoapUI 中，大多数断言都独立于 TestSteps。因此，`Contains` 和 `XPath Match` 等断言可以与 `JDBC Request TestStep` 一起使用。

通过单击 `JDBC Request TestStep` 顶部菜单中的“添加断言”图标，用户可以了解该 TestStep 支持哪些断言。

除了通用断言之外，还有两个 JDBC 请求 TestStep 特定断言 -

`JDBC Timeout` - 此断言可用于验证当前 SQL 查询是否在指定的查询超时属性值内执行。

`JDBC Status` - 为了检查 SQL 语句是否成功执行，我们可以使用 `JDBC Status` 断言。

![JDBC 状态](img/420002de43c969443e4a8f72d8d73c7e.png)

要设置查询超时，请在屏幕左侧提供属性`查询超时`的相应值。请记住，它接受以毫秒 (`ms`) 为单位的值。

![房产查询](img/d3749582d3d8b8f6a65d174319e91192.png)