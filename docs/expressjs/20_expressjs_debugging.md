# ExpressJS - 调试

* * *

Express 使用[Debug](https://www.npmjs.com/package/debug)模块在内部记录有关路由匹配、中间件函数、应用程序模式等信息。

要查看 Express 中使用的所有内部日志，请在启动应用程序时将 DEBUG 环境变量设置为**Express:* -**

```
DEBUG = express:* node index.js

```

将显示以下输出。

![调试日志](img/7b90b29762aae41d048bf5128208bb99.png)

当应用程序的某个组件无法正常运行时，这些日志非常有用。这个冗长的输出可能有点让人不知所措。您还可以将 DEBUG 变量限制为要记录的特定区域。例如，如果您希望将记录器限制为应用程序和路由器，则可以使用以下代码。

```
DEBUG = express:application,express:router node index.js

```

调试默认关闭，在生产环境中自动打开。调试还可以扩展以满足您的需求，您可以在[其 npm 页面阅读更多相关信息。](https://www.npmjs.com/package/debug)