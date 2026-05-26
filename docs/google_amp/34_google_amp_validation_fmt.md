# Google AMP - 验证

Google AMP 是一种让网页在设备上更快加载的方法。要使用 `amp`，我们可以使用 HTML5、CSS 和 `amp` 组件。

Google Amp 提供了多种验证 `amp` 页面的方法。我们将在本章中讨论的一些重要内容是 -

*   使用`#development=1`
*   使用放大器验证器
*   使用命令行

让我们详细讨论它们中的每一个。

## 使用 `#development=1`

一旦您知道您的页面已准备好进行验证，只需将 `#development=1` 添加到页面 URL 的末尾，并在 Chrome 开发人员工具中进行相同的测试。

您可以将`#development=1`添加到您的 `html` 页面网址末尾，如下面给出的示例所示 -

```
http://localhost:8080/googleamp/test_amp.html#development=1
```

在浏览器和 Google Chrome 控制台中点击上述网址。它将列出 `amp` 认为从 `amp` 规格角度来看无效的错误。

以下是我们在 `test_amp.html` 中遇到的错误。

![测试放大器](img/29bdedd71af1e7389febbd55ca001b2a.png)

您可以修复显示的错误，修复所有错误后，它将显示如下 -

![已修复错误](img/9cb9193fca7b557d6282b78a54e0830b.png)

## 使用放大器验证器

`Amp` 有一个验证器工具，我们可以在其中输入 `HTML` 内容，它会显示状态为 `PASS` 或 `ERROR`，并在页面上显示错误。链接是 - [https://validator.ampproject.org/](https://validator.ampproject.org/)

`amp`验证器工具的显示如下所示 -

![验证器工具](img/2e460f211a94a7078f2d06d77aee1ed5.png)

页面内容中的错误示例如下所示 -

![页面内容](img/c727675aca862b8cfe0fbbebad033373.png)

## 使用命令行

您可以使用以下命令安装 `npm` 包 -

```
npm install -g amphtml-validator
```

![命令行](img/6a25ed2efd03d06fc94e3bab35a57e4a.png)

我们创建了一个文件夹`amptest/`并将`amp_test.html`文件保存在该文件夹中。让我们在命令行中使用以下命令来验证`amp_test.html`。

```
amphtml-validator youramppage.html
```

![删除标签](img/3937c2ee11ff2f59b80af4ed10e1239d.png)

让我们从页面中删除一些标签，看看它是否显示错误。

![删除标签](img/523e28c06cc473f0a64c17017cd4aa53.png)

可以修复显示的错误，直到我们获得 `PASS` 状态。