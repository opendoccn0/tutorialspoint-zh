# SQLite - 真空

`VACUUM` 命令通过将其内容复制到临时数据库文件并从副本重新加载原始数据库文件来清理主数据库。这会消除空闲页面，将表数据对齐为连续，并以其他方式清理数据库文件结构。

`VACUUM` 命令可能会更改没有显式 `INTEGER PRIMARY KEY` 的表中条目的 `ROWID`。`VACUUM` 命令仅适用于主数据库。无法 `VACUUM` 附加的数据库文件。

如果存在活动事务，`VACUUM` 命令将失败。`VACUUM` 命令对于内存数据库来说是无操作的。由于 `VACUUM` 命令从头开始重建数据库文件，`VACUUM` 还可以用于修改许多特定于数据库的配置参数。

## 手动真空

以下是从命令提示符为整个数据库发出 `VACUUM` 命令的简单语法：

```
$sqlite3 database_name "VACUUM;"
```

您可以从 SQLite 提示符运行 `VACUUM`，如下所示：

```
sqlite> VACUUM;
```

您还可以在特定表上运行 `VACUUM`，如下所示：

```
sqlite> VACUUM table_name;
```

## 自动真空吸尘器

SQLite Auto-VACUUM 的作用与 `VACUUM` 不同，它只是将空闲页移至数据库末尾，从而减小数据库大小。通过这样做，它可以显着地分散数据库，而 `VACUUM` 可确保碎片整理。因此，Auto-VACUUM 只是保持数据库较小。

您可以通过在 SQLite 提示符下运行以下编译指示来启用/禁用 SQLite 自动清理：

```
sqlite> PRAGMA auto_vacuum = NONE; -- 0 means disable auto vacuum
sqlite> PRAGMA auto_vacuum = FULL; -- 1 means enable full auto vacuum
sqlite> PRAGMA auto_vacuum = INCREMENTAL; -- 2 means enable incremental vacuum
```

您可以从命令提示符运行以下命令来检查自动真空设置：

```
$sqlite3 database_name "PRAGMA auto_vacuum;"
```