# Angular CLI - ng doc 命令

* * *

本章通过示例解释了 ng doc 命令的语法、参数和选项。

## 句法

ng doc 命令的语法如下 -

```
ng doc <keyword> [options]
ng d <keyword> [options]

```

ng doc 命令在浏览器中打开 Angular 官方文档，并搜索给定的关键字。选项是可选参数。

## 论点

ng doc 命令的参数如下 -

| 先生。 | 参数和语法 | 描述 |
| 1 | <关键字> | 要搜索的关键字，如 angular.io 的搜索栏中提供的那样。 |

## 选项

选项是可选参数。

| 先生。 | 选项和语法 | 描述 |
| 1 | --help=true&#124;false&#124;json&#124;JSON | 在控制台中显示此命令的帮助消息。默认值：假 |

首先转到使用**ng build**命令更新的 Angular 项目。本章可在[https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm 上找到。](https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm)

现在运行 doc 命令。

## 例子

下面给出了 ng doc 命令的示例 -

```
\>Node\>TutorialsPoint> ng doc build

```

现在将打开一个浏览器窗口并搜索相关关键字。

![文档搜索](img/ae685a845bfe6d72ec39acc6a8aecd3b.png)