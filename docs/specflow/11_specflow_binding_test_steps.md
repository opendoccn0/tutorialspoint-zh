# SpecFlow - 结合测试步骤

* * *

## 功能文件中的测试步骤

要访问功能文件中的步骤，请转至**解决方案资源管理器**中的 SpecFlow 项目。然后单击**功能**文件夹。应显示特征文件。

![解决方案浏览器](img/6e0a1fed0b7d88660636f172ac8bb41c.png)

功能文件可用于以纯文本格式记录应用程序的预期特征，也可用于自动化。SpecFlow 中使用关键字**Give、Then、When**等来描述**Gherkin**语言中的场景。

## 测试步骤绑定

上述Feature文件已由SpecFlow项目默认添加。它还生成应运行功能文件中定义的场景的测试方法。右键单击**Scenario**关键字后面的任意行。然后单击**“转到定义”**选项。

![运行场景](img/2f2d49cdee6d1eb21d46e0cb21a8e159.png)

Visual Studio 标识此步骤对应的步骤定义。在此示例中，它打开类**CalculatorStepDefinitions**并移至**GiveTheFirstNumberIs**方法。

![工作室标识](img/841dd01e6924a19ec80fda4e784d2cf6.png)