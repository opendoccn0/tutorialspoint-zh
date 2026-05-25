# Angular CLI - ng update 命令

***

本章通过示例解释了 `ng update` 命令的语法、参数和选项。

## 句法

`ng update` 命令的语法如下：

```
ng update [options]
```

`ng update` 命令更新应用程序及其依赖项。

## 论点

`ng update` 命令的参数如下：

| 先生。 | 参数和语法 | 描述 |
| --- | --- | --- |
| 1 | `<关键字>` | 要搜索的关键字，如 `angular.io` 的搜索栏中提供的那样。 |

## 选项

选项是可选参数。

| 先生。 | 选项和语法 | 描述 |
| --- | --- | --- |
| 1 | `--all=true\|false` | 是否更新 `package.json` 中的所有包。默认值：`false` |
| 2 | `--allowDirty=true\|false` | 当存储库包含已修改或未跟踪的文件时是否允许更新。 |
| 3 | `--createCommits=true\|false` | 创建更新和迁移的源代码控制提交。默认值：`false` 别名：`-C` |
| 4 | `--force=true\|false` | 如果为 `false`，如果安装的软件包与更新不兼容，将会出错。默认值：`false` |
| 5 | `--from=from` | 从中迁移的版本。仅适用于正在更新的单个包，并且仅适用于迁移。 |
| 6 | `--help=true\|false\|json\|JSON` | 在控制台中显示此命令的帮助消息。默认值：`false` |
| 7 | `--migrateOnly=true\|false` | 仅执行迁移，不更新已安装的版本。 |
| 8 | `--next=true\|false` | 使用最大的版本，包括 beta 和 RC。默认值：`false` |
| 9 | `--package` | 要更新的包的名称。 |
| 10 | `--to=to` | 应用迁移的最高版本。仅适用于正在更新的单个包，并且仅适用于迁移。需要指定 `from` 。默认为检测到的已安装版本。 |
| 11 | `--verbose=true\|false` | 显示执行期间有关内部操作的其他详细信息。默认值：`false` |

首先转到使用 `ng build` 命令更新的 Angular 项目。本章可在 `https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm` 上找到。

现在运行更新命令。现在 `ng` 将使用 `npm` 更新依赖项。

## 例子

下面给出了 `ng update` 命令的示例：

```
>Node>TutorialsPoint> ng update
Using package manager: 'npm'
Collecting installed dependencies...
Found 31 dependencies.
   We analyzed your package.json and everything seems to be in order. Good work!
```