# Angular CLI - ng 分析命令

本章通过示例解释了 `ng Analytics` 命令的语法、参数和选项。

## 句法

`ng Analytics` 命令的语法如下 -

```
ng analytics <settingOrProject> <projectSetting> [options]
```

`ng Analytics` 命令配置 Angular CLI 使用指标。

## 论点

`ng Analytics` 命令的参数如下 -

| 先生。 | 参数和语法 | 描述 |
| --- | --- | --- |
| 1 | `<settingOrProject>=on&#124;off&#124;ci&#124;project&#124;prompt` | 直接启用或禁用用户的所有使用情况分析，或提示用户交互式设置状态，或设置项目的默认状态。以下是选项的详细信息。<br>* `on` - 为用户启用分析收集和报告。<br>* `off` - 禁用用户的分析收集和报告。<br>* `ci` - 启用分析并配置报告以与持续集成一起使用，持续集成使用通用 CI 用户。<br>* `prompt` - 提示用户以交互方式设置状态。<br>* `project` - 将项目的默认状态设置为 `projectSetting` 值，该值可以是任何其他值。对于 `settingOrProject` 的所有其他值，将忽略 `projectSetting` 参数。 |
| 2 | `<projectSetting>=on&#124;off&#124;prompt` | 设置项目的默认分析启用状态。 |

## 选项

选项是可选参数。

| 先生。 | 选项和语法 | 描述 |
| --- | --- | --- |
| 1 | `--help=true&#124;false&#124;json&#124;JSON` | 在控制台中显示此命令的帮助消息。默认值：`false` |

首先转到使用 `ng build` 命令更新的 Angular 项目，该命令位于 [https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm。](https://www.tutorialspoint.com/angular_cli/angular_cli_ng_build.htm)

现在运行分析命令。

## 例子

下面给出了 `ng analysis` 命令的示例 -

```
>Node>TutorialsPoint> ng analytics off
```