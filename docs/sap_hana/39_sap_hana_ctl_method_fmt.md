# SAP HANA - CTL Method

---

打开 `SAP HANA Studio`，在 `Catalog` 标签下创建 Schema。 <从这里开始>

准备数据并将其保存为 `csv` 格式。现在创建一个扩展名为 `.ctl` 的文件，并遵循以下语法：

```
import data into table Schema."Table name"
from 'file.csv'
records delimited by '\n'
fields delimited by ','
Optionally enclosed by '"'
error log 'table.err'
```

将该 `.ctl` 文件传输到 `FTP` 并执行此文件以导入数据：

`import from 'table.ctl'`

通过导航到 `HANA Studio` → `Catalog` → `Schema` → `Tables` → `View Content` 来检查表中的数据。