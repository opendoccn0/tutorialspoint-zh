# phpMyAdmin - 导入

* * *

phpMyAdmin 提供了一个直观的用户界面来导入数据库。

![导入仪表板](img/1cbaaa2b4ccb8a6205266bfa558f249a.png)

选择要导入的文件。phpMyAdmin 允许导入 zip 文件以及未压缩的文件。最大大小限制为 2GB。单击Go按钮，phpMyAdmin将导入数据库并相应地显示成功/失败/错误消息。

![导入成功](img/28bbc861a98258a3402d922d182e5c66.png)

现在选择自定义选项，phpMyAdmin 将显示很多选项，例如

![导入选项](img/a0dfb00b202534d1c9a13c480f752ec1.png)

*   **部分导入**- 此选项在导入大型数据库时非常方便。它可以防止 PHP 超时并允许跳过查询。

*   **其他选项**- 检查外部完整性检查的选项。

*   **格式**- phpMyAdmin 允许在导入过程中使用六种不同的格式。

![导入格式](img/d25abd503e815caacad4aaf9e7f96241.png)

*   **Format Specific Options** - 选择数据库特定格式的选项。对于零值，可以禁用自动增量。