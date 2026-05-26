# OrientDB - 移动顶点

---

OrientDB中的移动顶点命令是将一个或多个顶点从当前位置移动到不同的类或簇。如果您在特定顶点上应用移动命令，那么它将更新连接到该顶点的所有边。如果您指定一个集群来移动顶点，那么它会将顶点移动到目标集群的服务器所有者。

以下语句是“移动顶点命令”的基本语法。

```sql
MOVE VERTEX <source> TO <destination> 
[SET [<field>=<value>]* [,]] 
[MERGE <JSON>] 
[BATCH <batch-size>]
```

以下是有关上述语法中的选项的详细信息。

`<source>` - 定义要移动的顶点。它接受特定顶点的记录 ID 或顶点的记录 ID 数组。

`<destination>` - 定义要将顶点移动到的位置。它支持类或集群作为目标。

`SET` - 将值设置为字段。

`MERGE` - 通过 JSON 将值设置为字段。

`BATCH` - 定义批量大小。

**注**- 此命令更新所有连接的边，但不更新链接。使用Graph API时，建议使用连接到顶点的边。

## 例子

尝试以下示例来了解如何移动顶点。

执行以下查询将记录 ID `#11:2` 的单个顶点从其当前位置移动到 `Employee` 类。

```sql
orientdb> MOVE VERTEX #11:2 TO CLASS:Employee
```

如果上述查询执行成功，您将得到以下输出 -

```bash
Move vertex command executed with result '[{old:#11:2, new:#13:0}]' in 0.022000 sec(s)
```

执行以下查询将顶点集从类 `Customer` 移动到类 `Employee`。

```sql
orientdb> MOVE VERTEX (SELECT FROM Customer) TO CLASS:Employee
```

如果上述查询执行成功，您将得到以下输出。

```bash
Move vertex command executed with result '[{old:#11:0, 
new:#13:1},{old:#11:1, new:#13:2},{old:#11:2, new:#13:3}]' in 0.011000 sec(s)
```