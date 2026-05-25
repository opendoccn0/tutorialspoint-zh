# Cypress - 报告

Cypress 与 Mocha 捆绑在一起。因此，任何可以为 Mocha 生成的报告也可以在 Cypress 中使用。除此之外，Cypress 还有其他第三方报告器，例如 JUnit 和 TeamCity。

## Mochawesome 报告

Mochawesome 报告是 Cypress 最重要的报告之一。

要安装 `mochawesome`，请运行此处给出的命令：

```
npm install mochawesome --save-dev
```

您的计算机上将出现以下屏幕：

![安装 Mochawesome](img/73eb7bb75598920042d945fd2de5942f.png)

要安装 `mocha`，请运行下面提到的命令：

```
npm install mocha --save-dev
```

您的计算机上将出现以下屏幕：

![安装摩卡](img/d46ebde4eef3e352450020a045be2eb1.png)

要合并 `mochawesome` JSON 报告，请运行以下命令：

```
npm install mochawesome-merge --save-dev
```

您的计算机上将出现以下屏幕：

![合并 Mochawesome JSON 报告](img/57928f17c4b5df44f1fb0a69be57b699.png)

安装后的所有这些包都应该反映在 `package.json` 文件中。

要将多个报告合并到一个报告中，请运行以下命令：

```
npm run combine-reports
```

### cypress.json 文件中的配置

在 `cypress.json` 文件中，我们可以为 `mochawesome` 报告设置以下配置：

*   `overwrite` - 如果其值设置为 `false`，则不应覆盖先前生成的报告。
*   `reportDir` - 这是保存报告的位置。
*   `quiet` - 如果其值设置为 `true`，则不应有任何与 Cypress 相关的输出。只需打印 `mochawesome` 输出。
*   `html` - 如果其值设置为 `false`，则执行后不应生成任何 HTML 报告。
*   `json` - 如果其值设置为 `true`，将生成一个包含执行详细信息的 JSON 文件。

### 在 cypress.json 中实现

`cypress.json` 中 `mochawesome` 报告的实现如下：

```
{
   "reporter": "mochawesome",
   "reporterOptions": {
      "reportDir": "cypress/results",
      "overwrite": false,
      "html": false,
      "json": true
   }
}
```

要生成 Cypress 项目集成文件夹中所有规格的报告，请运行以下命令：

```
npx cypress run
```

要运行特定测试，请运行以下命令：

```
npx cypress run --spec "<path of spec file>"
```

执行完成后，Cypress 项目中会生成 `mochawesome-report` 文件夹，其中包含 HTML 和 JSON 格式的报告。

![JSON 格式。](img/5f9a9701bcc5e50fef9a46d9a8b4a5ad.png)

右键单击 `mochawesome.html` 报告。然后，选择“复制路径”选项并在浏览器中打开复制的路径。

![令人惊叹的 HTML](img/d09c83dd5b74cdbd0f3e7f3f0a808804.png)

`mochawesome` 报告将打开，其中包含执行结果、持续时间、测试用例名称、测试步骤等详细信息。

单击屏幕左上角的图标（上图中突出显示），会显示更多选项。

![Mochawesome 报告](img/4775851b279f612a00418f39da6caa62.png)

我们可以获得不同的视图来选择通过、失败、待定、跳过的测试用例以及应用于测试的钩子。

## JUnit 报告

Cypress 提供了另一种类型的报告，称为 JUnit 报告。

要安装 JUnit 报告包，请运行以下命令：

```
npm install cypress-junit-reporter --save-dev
```

您的计算机上将出现以下屏幕：

![JUnit 报告](img/5ab1040ab69d3cf7b6c557822ca69bf2.png)

### 在 cypress.json 中实现

下面给出的是 `cypress.json` 中 JUnit 报告的实现：

```
{
   "reporter": "junit",
   "reporterOptions": {
      "mochaFile": "cypress/results/results.xml",
      "toConsole": true
   }
}
```

如果我们在一次运行中运行多个测试，并且希望为各个规范文件提供唯一的报告，则必须在 `cypress.json` 的 `mochaFile` 参数中添加 `[hash]`。

### 实施以避免覆盖报告

以下是 `cypress.json` 中的实现，以避免 Cypress 中的覆盖报告：

```
{
   "reporter": "junit",
   "reporterOptions": {
      "mochaFile": "cypress/results/results-[hash].xml",
      "toConsole": true
   }
}
```

要生成 Cypress 项目集成文件夹中所有规格的报告，请运行以下命令：

```
npx cypress run --reporter junit
```

您的计算机上将出现以下屏幕：

![Cypress项目](img/d1a8363830a91e30a4d5088247de4ebb.png)

执行完成后，Cypress 项目中会生成 `results` 文件夹，其中包含 XML 格式的报告。

## TeamCity 报告

Cypress 提供了另一种类型的报告，称为 TeamCity 报告。

要安装 TeamCity 报告包，请运行以下命令：

```
npm install cypress-teamcity-reporter --save-dev
```

您的计算机上将出现以下屏幕：

![团队城市报告](img/e116b194d828e28688dd2ca850c931fe.png)

要生成 Cypress 项目集成文件夹中所有规格的报告，请运行以下命令：

```
npx cypress run --reporter teamcity
```

您的计算机上将出现以下屏幕：

![跑步](img/608734e332c9db72b649073ecd4d1f84.png)