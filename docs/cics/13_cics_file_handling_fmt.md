# CICS - 文件处理

CICS 允许我们以多种方式访问​​文件数据。在线系统中大多数文件访问都是随机的，因为要处理的事务没有批量处理和排序为任何类型的顺序。因此，CICS 支持通常的直接访问方法 - `VSAM` 和 `DAM`（直接访问方法）。它还允许我们使用数据库管理器访问数据。

## 随机访问

以下是用于随机处理的命令 -

| 先生编号 | 命令和说明 |
| --- | --- |
| 1 | [`READ`](/cics/cics_read.htm) 命令使用主键从文件中读取数据。 |
| 2 | [`WRITE`](/cics/cics_write.htm) 命令用于向文件添加新记录。 |
| 3 | [`REWRITE`](/cics/cics_rewrite.htm) 命令用于修改文件中已存在的记录。 |
| 4 | [`DELETE`](/cics/cics_delete.htm) 命令用于删除文件中存在的记录。 |

## 顺序存取

以下是用于顺序处理的命令 -

| 先生编号 | 命令和说明 |
| --- | --- |
| 1 | [`STARTBR`](/cics/cics_startbr.htm) 被称为开始浏览。 |
| 2 | [`READNEXT`/`READPREV`](/cics/cics_readnext_readprev.htm) 当我们发出 `STARTBR` 命令时，它不会使记录可用。 |
| 3 | [`RESETBR`](/cics/cics_resetbr.htm) 命令允许我们在浏览过程中重置起点。 |
| 4 | [`ENDBR`](/cics/cics_endbr.htm) 当我们完成顺序读取文件后，我们使用 `ENDBR` 命令终止浏览。 |