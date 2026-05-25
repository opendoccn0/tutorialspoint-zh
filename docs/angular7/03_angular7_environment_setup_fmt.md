# Angular7 - 环境设置

---

在本章中，我们将讨论 Angular 7 所需的环境设置。要安装 Angular 7，我们需要以下内容：

*   `Nodejs`
*   `npm`
*   `Angular CLI`
*   用于编写代码的 IDE

## Nodejs

要检查您的系统上是否安装了 `nodejs`，请在终端中输入 `node -v`。这将帮助您查看系统上当前安装的 `Nodejs` 版本。

`Nodejs` 必须大于 8.x 或 10.x，`npm` 必须大于 5.6 或 6.4。

```
C:\>node -v
v10.15.1
```

如果它没有打印任何内容，请在您的系统上安装 `nodejs`。要安装 `nodejs`，请进入 `nodejs` 主页 [https://nodejs.org/en/download/](https://nodejs.org/en/download/) 并根据您的操作系统安装软件包。

`Nodejs` 的主页如下：

![Nodejs](img/8800574c53ec50cec4dd4ee8c8e02df1.png)

根据您的操作系统，安装所需的软件包。一旦安装了 `nodejs`，`npm` 也会随之安装。要检查 `npm` 是否已安装，请在终端中输入 `npm -v`，如下所示。它将显示 `npm` 的版本。

```
C:\>npm -v
6.4.1
```

## npm

在 `Angular CLI` 的帮助下，Angular 7 安装非常简单。访问 Angular 主页 [https://cli.angular.io/](https://cli.angular.io/) 获取命令参考。

![CLI 角度](img/40d42f7e986e002e8507d474658a6f0e.png)

## Angular CLI

在命令提示符中键入 `npm install -g @angular/cli`，以在系统上安装 `Angular cli`。安装需要一段时间，完成后您可以使用以下命令检查版本：

```
ng version
```

它将显示 `Angular-cli` 的版本详细信息以及其他软件包的版本，如下所示：

![版本 CLI](img/4206c9507b2d45f34f83fb0be2e9da00.png)

## IDE 选择

我们已经完成了 Angular 7 的安装。您可以使用您选择的任何 IDE（即 `WebStorm`、`Atom`、`Visual Studio Code`）开始使用 Angular 7。

项目设置的详细信息将在下一章中解释。