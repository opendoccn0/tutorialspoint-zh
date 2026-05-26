# Peewee - 数据库错误

* * *

Python 的 `DB-API` 标准（`PEP 249` 推荐）指定了任何 `DB-API` 兼容模块（例如 `pymysql`、`pyscopg2` 等）定义的 `Exception` 类的类型。

`Peewee` API 为这些异常提供了易于使用的包装器。`PeeweeException`是 `Peewee` API 中定义以下 `Exception` 类的基类 -

*   数据库错误
*   数据错误
*   完整性错误
*   接口错误
*   内部错误
*   不支持错误
*   操作错误
*   编程错误

我们可以从 `Peewee` 实现上述异常，而不是尝试 `DB-API` 特定的异常。