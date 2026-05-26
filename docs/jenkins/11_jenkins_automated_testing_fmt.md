# Jenkins - 自动化测试

持续集成的基本原则之一是构建应该是可验证的。您必须能够客观地确定特定构建是否已准备好进入构建过程的下一阶段，而最方便的方法是使用自动化测试。如果没有适当的自动化测试，您会发现自己必须保留许多构建工件并手动测试它们，这几乎不符合持续集成的精神。以下示例展示了如何使用 `Selenium` 运行自动化 Web 测试。

## 步骤 1
转到管理插件。

![自动化测试](img/27dda7a4b64b4028f89be7200e0eccd2.png)

## 步骤 2
找到 `Hudson Selenium` 插件并选择安装。重新启动 `Jenkins` 实例。

![哈德森Selenium测试](img/c6c13c368187f8a2e2dfb9326bf23217.png)

## 步骤 3
转到配置系统。

![配置系统](img/a57649d56b9d986741b0e49c0379fae3.png)

## 步骤 4
配置 `selenium` 服务器 `jar` 并单击“保存”按钮。

![配置 Selenium 服务器](img/c82aaea0528c5dad7e022b5286d6ebd9.png)

**注意**- `selenium jar` 文件可以从 [`SeleniumHQ`](http://www.seleniumhq.org/download/) 位置下载。

单击 `Selenium` 独立服务器的下载。

![下载 Selenium 独立服务器](img/e87b60bbaee59dbb57d2f0eadff362fe.png)

## 步骤 5
返回仪表板并单击 `HelloWorld` 项目的“配置”选项。

![配置](img/48a4eeee2390e66112ea8c527d1fbcbc.png)

## 步骤 6
单击“添加构建步骤”并选择“`SeleniumHQ htmlSuite Run`”选项。

![SeleniumHQ htmlSuite 运行](img/c3f9899bd6a4c5fbce43855a1b9ae8ee.png)

## 步骤 7
添加 `Selenium` 测试所需的详细信息。这里的 `suiteFile` 是使用 `Selenium IDE` 生成的 `TestSuite`。单击保存并执行构建。现在构建后将启动 `selenium` 驱动程序，并执行 `html` 测试。

![Selenium 驱动程序 HTML 测试](img/f2d4589cab7f9b19fb5180d94b4903ad.png)