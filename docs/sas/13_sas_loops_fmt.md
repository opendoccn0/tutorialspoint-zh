# SAS - 循环

您可能会遇到这样的情况：一段代码需要执行多次。一般来说，语句是按顺序执行的 - 首先执行函数中的第一个语句，然后执行第二个语句，依此类推。但是当你想要一次又一次地执行同一组语句时，我们就需要循环的帮助。

在 SAS 中，循环是通过使用 `DO` 语句完成的。它也称为 `DO 循环`。下面给出的是 SAS 中 `DO` 循环语句的一般形式。

## 流程图

![SAS_do_while_loop.jpg](img/95fa1f47069d66935c1e3bc89d116d7a.png)

以下是 SAS 中 `DO` 循环的类型。

| 序号 | 循环类型和描述 |
|---|---|
| 1 | [`DO INDEX`](/sas/sas_do_index.htm)：循环从索引变量的起始值一直持续到停止值。 |
| 2 | [`DO WHILE`](/sas/sas_do_while.htm)：循环继续，直到 `WHILE` 条件变为 false。 |
| 3 | [`DO UNTIL`](/sas/sas_do_until.htm)：循环继续直到 `UNTIL` 条件变为 True。 |