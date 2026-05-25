# Angular CLI - ng 生成命令

本章通过示例解释了 `ng generate` 命令的语法、参数和选项。

## 语法

`ng generate` 命令的语法如下：

```
ng generate <schematic> [options]
ng g <schematic> [options]
```

`ng generate` 命令根据原理图生成和/或修改文件。

## 参数

`ng help` 命令的参数如下：

| 序号 | 参数和语法 | 描述 |
| :--- | :--- | :--- |
| 1 | `<schematic>` | 原理图集合：要生成的原理图。此选项可以采用以下子命令之一：<br> - `application`<br> - `app-shell`<br> - `class`<br> - `component`<br> - `directive`<br> - `enum`<br> - `guard`<br> - `interceptor`<br> - `interface`<br> - `library`<br> - `module`<br> - `pipe`<br> - `service`<br> - `service-worker`<br> - `web-worker` |

## 选项

选项是可选参数。

| 序号 | 选项和语法 | 描述 |
| :--- | :--- | :--- |
| 1 | `--default=true\|false` | 如果为 `true`，则禁用默认选项的交互式输入提示。 |
| 2 | `--dryRun=true\|false` | 如果为 `true`，则运行并报告活动而不写出结果。默认值：`false`。别名：`-d`。 |
| 3 | `--force=true\|false` | 如果为 `true`，则强制覆盖现有文件。默认值：`false`。别名：`-f`。 |
| 4 | `--help=true\|false\|json\|JSON` | 在控制台中显示此命令的帮助消息。默认值：`false`。 |
| 5 | `--interactive=true\|false` | 当为 `false` 时，禁用交互式输入提示。 |

首先移动到使用 `ng new` 命令创建的 Angular 项目，然后运行该命令。本章可从 [https://www.tutorialspoint.com/angular_cli/angular_cli_ng_new.htm](https://www.tutorialspoint.com/angular_cli/angular_cli_ng_new.htm) 获取。

### 例子

下面给出了 `ng generate` 命令的示例：

```
> Node > TutorialsPoint> ng generate component goals
CREATE src/app/goals/goals.component.html (20 bytes)
CREATE src/app/goals/goals.component.spec.ts (621 bytes)
CREATE src/app/goals/goals.component.ts (271 bytes)
CREATE src/app/goals/goals.component.css (0 bytes)
UPDATE src/app/app.module.ts (471 bytes)
```

在这里，`ng generate` 命令在我们的项目 `TutorialsPoint` 中创建了一个新组件，并在 `app.module.ts` 中添加了这个新组件条目。