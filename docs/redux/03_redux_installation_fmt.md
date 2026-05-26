# Redux - 安装

在安装 Redux 之前，我们必须安装 `Nodejs` 和 `NPM`。以下是帮助您安装它的说明。如果您的设备中已安装 `Nodejs` 和 `NPM`，则可以跳过这些步骤。

*   访问 [https://nodejs.org/](https://nodejs.org/) 并安装包文件。
*   运行安装程序，按照说明进行操作并接受许可协议。
*   重新启动您的设备以运行它。
*   您可以通过打开命令提示符并键入 `node -v` 来检查安装是否成功。这将向您显示系统中 `Node` 的最新版本。
*   要检查 `npm` 是否安装成功，您可以输入 `npm –v`，它会返回最新的 `npm` 版本。

## 安装 Redux

要安装 `redux`，您可以按照以下步骤操作。

在命令提示符中运行以下命令来安装 `Redux`。

```
npm install --save redux
```

要将 `Redux` 与 `React` 应用程序一起使用，您需要安装额外的依赖项，如下所示。

```
npm install --save react-redux
```

要安装 `Redux` 开发人员工具，您需要安装以下依赖项。

在命令提示符中运行以下命令来安装 `Redux` 开发工具。

```
npm install --save-dev redux-devtools
```

如果您不想安装 `Redux` 开发工具并将其集成到您的项目中，可以安装适用于 `Chrome` 和 `Firefox` 的 `Redux DevTools 扩展`。