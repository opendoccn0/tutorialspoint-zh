# 移动 Angular UI - 安装

在本章中，我们将安装 Mobile Angular UI，以便我们可以在项目中使用它。

有两种方法安装移动 Angular UI -

*   从Github下载
*   使用 Npm

## 从Github下载

转到以下 github 链接 - [https://github.com/mcasimir/mobile-angular-ui/releases](https://github.com/mcasimir/mobile-angular-ui/releases)，您可以下载最新的 Angular 移动 UI。移动Angular ui的github链接如下

![下载Github](img/b110e8a353524b5ef4968104c2a77764.png)

单击克隆或下载按钮（以蓝色突出显示），它会显示可克隆的 GitHub 链接（以橙色突出显示）和下载 ZIP（以黑色突出显示），您可以在其中下载 Angular Mobile UI 的完整代码。

要克隆 GitHub 链接，您需要安装 git。如果您不必点击此链接来安装 GIT，请确保您的系统上安装了[`git`](/git/index.htm)。

首先将克隆 github 链接 - [https://github.com/mcasimir/mobile-angular-ui.git。](https://github.com/mcasimir/mobile-angular-ui)

![GitHub 链接](img/4422548dbcac82a048bdb2641214fce3.png)

获取移动 Angular UI 文件 - `cd mobile-angular-ui/src/js`。

![用户界面文件](img/9364791dd0ac93a980f3e19b6c92c80f.png)

您需要的文件如上所示。

## 使用 Npm

使用 npm 是最简单的安装方法。确保已安装 Nodejs 和 npm。如果没有，请点击此链接在您的系统上安装[`Nodejs`](/nodejs/index.htm)。

打开命令提示符并创建一个名为`uiformobile/`的目录。使用 `cd` 命令进入`uiformobile/`内部。

现在执行以下命令 -

```
npm init
```

命令 `npm init` 将初始化项目 -

![命令 npm](img/75472bd63321641ed02c7cb3dd461e1b.png)

它将创建 `package.json` ，如下所示 -

```
{
   "name": "uiformobile",
   "version": "1.0.0",
   "description": "",
   "main": "index.js",
   "scripts": {
      "test": "echo \"Error: no test specified\" && exit 1"
   },
   "author": "",
   "license": "ISC"
}
```

现在运行以下命令来安装移动 Angular UI。

```
npm install --save mobile-angular-ui
```

![保存 npm](img/e7bea9b026c04032a544c1cba7dcb9c6.png)

您已完成移动 Angular UI 的安装，现在让我们看看如何使用它来创建移动应用程序。