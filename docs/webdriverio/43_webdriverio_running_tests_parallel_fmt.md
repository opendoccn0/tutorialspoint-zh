# WebdriverIO - 并行运行测试

我们可以以并行模式运行 WebdriverIO 测试。为此，我们必须在测试文件夹中创建多个规范文件。可以运行并行测试的线程数由配置文件 - `wdio.conf.js` 文件中的参数定义。

有关如何创建配置文件的详细信息将在章节 - `Wdio.conf.js` 文件和章节 - 生成配置文件以存储 WebdriverIO 设置中详细讨论。

## 并行模式配置

让我们采取一个在测试文件夹中包含三个规范文件的项目。您的计算机上将出现以下屏幕 -
![运行测试](img/e708aae132d94734739c74587fe8367e.png)

要以并行模式执行所有这些文件，我们必须首先在 `wdio.conf.js` 文件的 `specs` 字段下指定`"./test/specs/**/*.js"`。这意味着测试文件夹中的所有规范文件都会在运行下面给出的命令时被触发 -

```
npx wdio run wdio.conf.js
```

您的计算机上将出现以下屏幕 -
![运行命令](img/c4bc915ae7a3f2c8ba4ed8bf5589db29.png)

命令成功执行后，我们将看到所有三个规范文件 - `testcase1.js`、`testcase2.js` 和 `testcase3.js` 被同时触发执行。

您的计算机上将出现以下屏幕 -
![同时执行](img/4058201189b29b0aaf0cdcf1f23c9b3c.png)

## 配置示例

此外，`wdio.conf.js` 中的 `maxInstances` 字段确定可能触发并行执行的最大线程数。默认情况下，该值设置为 10。这里，我们有三个规范文件，因此 `maxInstances = 10` 成立。

您的计算机上将出现以下屏幕 -
![最大实例数](img/89ad7b78cb5eca93921a5e73182c48b8.png)

`wdio.conf.js` 文件中还有另一个名为“功能”的字段。其中，我们有一个名为 `maxInstances` 的参数。它决定了并行运行期间 Chrome 浏览器可以同时打开的实例数量。

让我们将“功能”字段外部的参数 `maxInstances` 设置为 3，然后将“功能”字段内部的 `maxInstances` 字段设置为 2。“功能”内的 `maxInstances` 设置的值会覆盖“功能”外的 `maxInstances` 设置的值。

运行以下命令 -

```
npx wdio run wdio.conf.js
```

## 执行结果

命令成功执行后，我们将看到两个规范文件 - `testcase1.js` 和 `testcase2.js` 在 Chrome 中被触发同时执行。它们最初处于 `RUNNING` 状态。

一旦 `testcase2.js` 的状态变为 `PASSED`，第三个规范 `testcase3.js` 的状态就变为 `RUNNING`。您的计算机上将出现以下屏幕 -
![运行状态](img/5c2a02c8d070f8b23f27544f02a1b8ac.png)