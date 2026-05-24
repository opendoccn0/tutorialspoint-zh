# EmberJS - 安装

* * *

在您的系统中配置 Ember.js 很容易。通过使用 Ember CLI（命令行界面）实用程序，您可以创建和管理 Ember 项目。Ember CLI 处理不同类型的应用程序资产管理，例如串联、缩小和版本控制，还提供生成器来生成组件、路由等。

要安装 Ember CLI，您需要具有以下依赖项 -

*   **Git** - 它是一个开源版本控制系统，用于跟踪文件中所做的更改。[更多信息请查看git](https://git-scm.com/)官方网站。Ember 使用 Git 来管理其依赖项。

    *   *在 Linux 上安装 Git*：使用此链接在 Linux 上安装 Git - [http://git-scm.com/download/linux](https://git-scm.com/download/linux)

    *   *在 Mac 上安装 Git*：使用此链接在 Mac 操作系统上安装 Git - [https://git-scm.com/download/mac](https://git-scm.com/download/mac)

    *   *在 Linux 上安装 Git*：使用此链接在 Windows 上安装 Git - [https://git-scm.com/download/win](https://git-scm.com/download/win)

*   **Node.js 和 npm** - Node.js 是开源的，用于开发服务器端和网络应用程序。它是用 JavaScript 编写的。NPM 是一个节点包管理器，用于安装、共享和管理项目中的依赖项。Ember CLI 使用 Node.js 运行时和 npm 来获取依赖项。

*   **Bower** - 它用于管理 HTML、CSS、JavaScript、图像文件等组件，可以使用 npm 安装。

*   **Watchman** - 此可选依赖项可用于监视文件或目录并在它们更改时执行一些操作。

*   **PhantomJS** - 此可选依赖项可用于运行基于浏览器的单元测试以与网页交互。

## 安装 Ember CLI

Ember CLI 将 Ember 模式集成到开发流程中，轻松关注开发人员的生产力。它用于使用 Ember.js 和 Ember 数据创建 Ember 应用程序。

您可以使用 npm 安装 Ember，如下所示 -

```
npm install -g ember-cli

```

要安装测试版，请使用以下命令 -

```
npm install -g ember-cli@2.10

```

要检查 Ember 是否安装成功，请使用以下命令 -

```
ember -v

```

执行上述命令后，它将显示如下内容 -

```
ember-cli: 2.10.1
node: 0.12.7
os: win32 ia32

```