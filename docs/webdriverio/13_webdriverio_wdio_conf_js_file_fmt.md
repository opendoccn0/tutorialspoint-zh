# WebdriverIO - Wdio.conf.js 文件

* * *

WebdriverIO 测试由配置文件控制。它通常被认为是 WebdriverIO 的核心。它包含有关要执行的规范文件、应运行测试的浏览器、全局信息 - 基本 URL、超时、报告、屏幕截图等的详细信息。

在 WebdriverIO 中，我们不执行单个测试。我们需要在测试运行器的帮助下触发配置文件。测试运行程序扫描配置文件中提供的信息，然后相应地触发测试。

要创建配置文件，我们必须运行以下命令 -

```
npx wdio config -y
```

成功执行此命令后，将在我们的项目中创建名为`wdio.conf.js`的配置文件。

您的计算机上将出现以下屏幕 -

![Wdio配置文件](img/fe812bdedc905686ed18d71e360a0957.png)

在此文件中，我们必须在`specs`参数中指定要执行的spec文件的路径。

默认情况下，提供的路径为：`./test/specs/**/*.js`。这意味着应该选择子文件夹`specs`（位于文件夹`test`下）下的任何`.js`文件来执行。

您的计算机上将出现以下屏幕 -

![小路](img/3ce914c11c4160dbb1e5814939370f3d.png)

要在`wdio.conf.js`文件的帮助下执行测试，我们必须运行命令 -

```
npx wdio run wdio.conf.js
```

您的计算机上将出现以下屏幕 -

![运行命令](img/b764e6286dbbb351039c1e1d17ee3020.png)

命令执行成功后，控制台中会获取到所启动的应用程序的页面标题。

但是，控制台中捕获了很多日志。这是因为`wdio.conf.js`文件中参数`logLevel`默认设置为`info`。

您的计算机上将出现以下屏幕 -

![日志级别](img/36fa9225c605410110f3817487f9ca0d.png)

为了摆脱一些日志并仅获取测试用例指示的日志，我们可以将此参数设置为`silent`。

您的计算机上将出现以下屏幕 -

![摆脱](img/7c139c7eea5528d7009a439e3d5fc989.png)

再次使用以下命令运行配置文件 -

```
npx wdio run wdio.conf.js
```

您的计算机上将出现以下屏幕 -

![再次运行](img/9bb2c926b811a38bbe905885e8236182.png)

命令执行成功后，我们发现日志较少，并且在控制台中获取了启动的应用程序的页面标题 - About Careers at Tutorials Point - Tutorialspoint。