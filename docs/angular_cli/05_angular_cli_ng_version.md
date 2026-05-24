# Angular CLI - ng version 命令

* * *

本章解释了 ng version 命令的语法、选项以及示例。

## 句法

ng version 命令的语法如下 -

```
ng version [options]
ng v [options]

```

ng version 命令显示已安装的 Angular CLI 版本。

## 选项

选项是可选参数。

| 先生。 | 选项和语法 | 描述 |
| 1 | --help=true&#124;false&#124;json&#124;JSON | 在控制台中显示此命令的帮助消息。默认值： false |

## 例子

下面给出了 ng version 命令的示例 -

```
\>Node ng version

     _                      _                 ____ _     ___
    / \   _ __   __ _ _   _| | __ _ _ __     / ___| |   |_ _|
   / ? \ | '_ \ / _` | | | | |/ _` | '__|   | |   | |    | |
  / ___ \| | | | (_| | |_| | | (_| | |      | |___| |___ | |
 /_/   \_\_| |_|\__, |\__,_|_|\__,_|_|       \____|_____|___|
                |___/

Angular CLI: 9.1.0
Node: 12.16.1
OS: win32 x64

Angular:
...
Ivy Workspace:

Package                      Version
------------------------------------------------------
@angular-devkit/architect    0.901.0
@angular-devkit/core         9.1.0
@angular-devkit/schematics   9.1.0
@schematics/angular          9.1.0
@schematics/update           0.901.0
rxjs                         6.5.4

```