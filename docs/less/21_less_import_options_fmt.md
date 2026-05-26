# LESS - 导入选项

在本章中，我们将了解LESS 中导入选项的重要性。LESS 提供了`@import`语句，允许样式表导入 LESS 和 CSS 样式表。

下表列出了将在导入语句中实现的导入指令。

| 先生。 | 导入选项和说明 |
| --- | --- |
| 1 | [参考](`/less/import_options_reference.htm`)它仅使用 LESS 文件作为参考，不会输出它。 |
| 2 | [排队](`/less/import_options_inline.htm`)它使您能够将 CSS 复制到输出中而不进行处理。 |
| 3 | [较少的](`/less/import_options_less.htm`)无论文件扩展名是什么，它都会将导入的文件视为常规 LESS 文件。 |
| 4 | [CSS](`/less/import_options_css.htm`)无论文件扩展名是什么，它都会将导入的文件视为常规 CSS 文件。 |
| 5 | [一次](`/less/import_options_once.htm`)它将仅导入该文件一次。 |
| 6 | [多种的](`/less/import_options_multiple.htm`)它将多次导入该文件。 |
| 7 | [选修的](`/less/import_options_optional.htm`)即使找不到要导入的文件，它也会继续编译。 |

`@import`语句中允许使用多个关键字，但必须使用逗号分隔关键字。

例如 -
```
@import (less, optional) "custom.css";
```