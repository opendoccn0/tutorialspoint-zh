# Cypress - 支持的浏览器

Cypress 可以在 Chrome、Electron 和 Firefox 等浏览器中运行测试。在测试运行器中，我们可以选择从右上角选择浏览器。

另外，必须注意的是，如果浏览器选项不可用，则意味着我们的系统中没有该浏览器的最新版本。

![Cypress电子](img/355379372c7b4cce7c74f3e91f4c5908.png)

## 从其他浏览器执行

下面解释了从命令行从其他浏览器执行的情况 -

要**在 Chrome 中运行执行**，您需要运行下面提到的命令 -

```
./node_modules/.bin/cypress run -- browser chrome

```

您可以看到以下屏幕 -

![在 Chrome 中执行](img/767600f0d40c0374f5b7b3a5540b96cb.png)

要**在 Firefox 中运行执行**，请运行下面给出的命令 -

```
./node_modules/.bin/cypress run -- browser firefox

```

您可以看到以下屏幕 -

![以 Headed 模式执行，](img/514dac576005e35b5f81f2c7cdafe168.png)

要**以 head 模式运行执行**，请运行下面给出的命令 -

```
./node_modules/.bin/cypress run -- headed

```

如果未指定选项，Cypress 将在命令行中以无头模式执行测试。