# SoapUI - JDBC 属性

* * *

JDBC 有自己的添加属性部分，可以用作 SQL 查询中的变量。

让我们看看它的Behave方式 -

假设，在 JDBC 步骤中需要执行的 SQL 查询是 Select * fromCurrency whereCurrencyCode = 'xxx'。

在这种情况下，CurrencyCode 可以根据请求输入进行更改。如果用户提供硬编码值，则 JDBC 步骤将不会针对请求中给定的货币执行。

为了克服这种情况，JDBC 支持添加属性，可以定义属性代码，并使用属性传输步骤不断更改。

SQL 查询将根据属性代码的当前值运行，并且 SQL 查询将参数化CurrencyCode =:Code。

单击“添加属性+”，将名称命名为“代码”，并给出值或保留空白以使用“属性转移”步骤来提供它。

![添加属性](img/b76862bc01a7ac180886fbc2a01ad85f.png)