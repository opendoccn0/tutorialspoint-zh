# 编写和执行测试用例

在本章中，我们将学习如何编写和执行测试用例。我们将在本章中涵盖以下领域：

*   项目设置
*   导入库
*   以表格格式编写测试用例
*   使用标签执行测试用例
*   使用测试用例的资源文件

## 项目设置

运行命令`ride.py`启动RIDE IDE。

### 命令

```robotframework
ride.py
```

![项目设置](img/9d3987682c089b640cb579448220428c.png)

单击**文件 -> 新项目**，如下所示：

![新项目设置](img/0efcfcb056d3368854ead3c17945ff43.png)

单击“新建项目”后，屏幕将显示如下所示：

![项目设置屏幕](img/c34c4615108433912a23ccf0d5acbadb.png)

新项目将类型显示为文件或目录。默认情况下，选择“文件”。我们将单击“目录”来创建测试套件，该目录中可以有许多测试套件。每个套件都有测试用例。

我们现在将使用`ROBOT`格式。

![机器人格式](img/a142f10e02eabe0d7f289c7c47441c78.png)

`Parent-Directory`是将创建`writingTestCases`目录的路径。单击“确定”保存测试套件目录。

![编写测试用例](img/b331af44ece2f77ca4f785591265dba0.png)

右键单击创建的目录，然后单击“新建套件”。您还可以在其中创建包含测试套件的子目录。

现在，我们将从创建测试套件开始，如下所示：

![测试套件创建](img/efb89b1e1f1afb682a85db64ce410389.png)

![添加套件创建](img/98eb92b5b524b7c26cac046a521079e1.png)

单击“确定”保存测试套件。

现在您可以将测试用例添加到套件中。右键单击创建的测试套件，如下所示：

![保存测试套件](img/4e138c2c70973a74996492fd4d84a96f.png)

单击“新建测试用例”。它将显示添加测试用例名称的屏幕，如下所示：

![显示屏](img/5d2ffd44bcd375b33cd32f9f74aa243c.png)

单击“确定”保存测试用例。我们已准备好项目设置。

## 导入库

`Robot Framework`有自己的内置库，不需要导入。但是我们需要与浏览器、数据库等进行交互。为了交互，我们需要导入库。

机器人框架支持的外部库列表在机器人框架官方网站上列出，如下所示：

![导入库](img/9ed36bf6556f6f6cb66e14cee8f7e8d1.png)

为了使用浏览器和 Web 应用程序，我们将导入`Selenium`库。**使用 Selenium 库使用浏览器**一章中讨论了安装过程。

要导入库，我们需要单击主项目。在右侧，设置将显示“添加导入”选项，如下所示：

![导入库](img/20698e1fd4ba7baf17f07b74ed934f50.png)

单击“库”并输入库的名称，如下所示：

![名称库](img/6f17ed57fb9a1f7e689e44b8bde3a997.png)

单击“确定”保存库。

设置将显示在设置中，如下所示：

![显示的](img/87fa861832a5376f7b2051cd6b547b59.png)

我们需要重复相同的步骤并为创建的测试套件添加库。单击创建的测试套件并导入库，如下所示：

![套件已创建](img/8f53cffc1aa7e2268fa2234ba363884c.png)

当您单击左侧的测试用例时，它将显示表格格式，您可以在其中输入关键字。现在，您可以使用内置关键字和`selenium`库中提供的关键字。

## 以表格格式编写测试用例

这是一个简单的测试用例，它在`Chrome`浏览器中打开`URL`。

![编写测试](img/1709599a0b7484f06413ccf73c5a10b9.png)

下面显示了测试用例的详细信息：

```robotframework
*** Settings ***
Library SeleniumLibrary

*** Test Cases ***
TC1
   Open Browser https://www.tutorialspoint.com/ chrome
   Maximize Browser Window
   Close Browser
```

我们将在同一项目中再添加一个测试用例：`TC2`。

![同一个项目](img/aeda09b53546df8a0c0855a5ba1b1c9d.png)

```robotframework
*** Settings ***
Library SeleniumLibrary

*** Variables ***
${number} 100

*** Test Cases ***
TC1
   Open Browser https://www.tutorialspoint.com/ chrome
   Maximize Browser Window
   Close Browser

TC2
   ${a} Set Variable Hi
   Log ${a}
   ${b} Set Variable If ${number}>0 Yes No
   Log ${b}
```

我们可以在创建的测试套件下添加多个测试用例。单击“运行”以执行测试用例。执行将根据添加的测试用例的数量进行：

![多个测试用例](img/b81f1f42ec57a94bb4bdf8906a6a0d63.png)

## 使用标签执行测试用例

如果您只想运行测试用例`TC2`，您可以对其进行标记。单击测试用例，然后单击跨标签编辑，如下所示：

![执行测试用例](img/0acfa7d22a1708384fc4e2d765f7104a.png)

单击“确定”保存标签。在运行中添加标签名称，如下所示：

![标签名](img/e4c71a335e3aea6c4904c6c745394f59.png)

我们选择了选项 -> **仅使用这些标签运行测试**并在其中添加了标签名称。现在，它将仅运行那些具有标签名称的测试用例。您可以指定任何名称并根据标签名称对测试用例进行分组并运行相同的测试用例。您还可以使用标签来跳过测试用例。

![添加的标签名称](img/5ba983782bebe31eb66ed6691abe74c4.png)

现在执行时我们只能看到`TC2`在运行。

## 使用测试用例的资源文件

机器人框架有资源选项，您可以在其中导入要与测试用例一起使用的机器人文件。

我们创建的测试用例`TC1`使用以下关键字：

![资源文件](img/58fea6ee670fb3826e726cfa9c528fe5.png)

我们使用了像这样的关键字：

*   `Open Browser`
*   `Maximize Browser Window`
*   `Close Browser`

我们将为上述测试用例使用用户定义的关键字。用户定义的关键字将在机器人文件中可用，该文件将用作资源。

我们将在同一目录中创建一个文件并编写关键字，如下所示：

请注意关键字的详细信息，即如何创建用户定义的关键字，请参阅*Robot Framework - 使用关键字*章节中的说明。

我们创建了一个名为`Test Browser`的用户定义关键字，如`browseropen.robot`文件所示：

```robotframework
*** Settings ***
Library SeleniumLibrary

*** Variables ***
${url} https://www.tutorialspoint.com/
${browser} chrome

*** Keywords ***
Test Browser
   Open Browser ${url} ${browser}
   Maximize Browser Window
```

该文件包含各种选项，例如设置、变量和关键字。请注意，我们不能在文件内编写测试用例以用作资源。我们将上传上述文件作为测试套件的资源，如下所示。

选择测试套件。在左侧，单击资源选项，如下所示：

![资源选项](img/d8049989adc821f8fbbdfd01b5ecfc37.png)

单击资源，它将询问导入机器人文件的路径：

![导入机器人文件](img/4eec33a3533b0edaa294781cdee75cee.png)

如上所示提及文件存储的路径，然后单击“确定”添加资源。它将显示如下：

![添加资源](img/8a1203d9591d347d9e3669ee256719ca.png)

现在，我们将更改测试用例`TC1`，其关键字如下所示：

![改变测试](img/226358a21fc9ea469b6fcbe83c8afbf1.png)

我们将从资源文件中将用户定义的关键字添加到`TC1`，即`Test Browser`关键字：

![测试浏览器](img/5603a95ba5336b3e72343b56b5d8c79d.png)

上传的资源文件如下所示：

![文件已上传](img/55cb7c3948481b3a1bf23518765c96dd.png)

用户定义的关键字用于测试用例`TC1`。

我们现在将执行测试用例：

![执行测试用例](img/e493dfab66cb7913da1dad96cda66028.png)

我们已经通过了两个测试用例。现在让我们查看报告和日志详细信息。

### 报告

![报告测试用例](img/321ba2c4990e17e84c7547a033ab480a.png)

### 日志

![记录测试用例](img/22715791772d90c1715efce3ea8d3fe3.png)

## 结论

本章详细介绍了如何编写测试用例、执行测试用例、如何标记测试用例、使用资源等。