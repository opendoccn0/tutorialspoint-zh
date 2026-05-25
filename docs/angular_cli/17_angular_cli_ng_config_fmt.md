# Angular CLI - ng config 命令

本章通过示例解释了 `ng config` 命令的语法、参数和选项。

## 句法

`ng config` 命令的语法如下：

```
ng config <jsonPath> <value> [options]
```

`ng config` 命令检索或设置 `angular.json` 中的角度配置值。

## 论点

`ng config` 命令的参数如下：

| 先生。 | 参数和语法 | 描述 |
| :--- | :--- | :--- |
| 1 | `<jsonPath>` | 要设置或查询的配置键，采用 JSON 路径格式。例如：“a[3].foo.bar[2]”。如果没有提供新值，则返回该键的当前值。 |
| 2 | `<value>` | 如果提供，则为给定配置键的新值。 |

## 选项

选项是可选参数。

| 先生。 | 选项和语法 | 描述 |
| :--- | :--- | :--- |
| 1 | `--global=true\|false` | 如果为 true，则访问调用者主目录中的全局配置。默认值：`false`。别名：`-g` |
| 2 | `--help=true\|false\|json\|JSON` | 在控制台中显示此命令的帮助消息。默认值：`false` |

首先转到使用 `ng build` 命令更新的 Angular 项目。本章可在 [https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm](https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm) 上找到。

现在运行配置命令。

## 例子

下面给出了 `ng config` 命令的示例：

```
>Node>TutorialsPoint> ng config projects.TutorialsPoint.projectType
application
```