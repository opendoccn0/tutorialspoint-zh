# SoapUI - 测试套件

**`TestSuite`**是测试用例的集合，可用于将功能测试分组为逻辑单元。可以在 SoapUI 项目内创建任意数量的 TestSuite 以支持大规模测试场景。

## 创建测试套件

**步骤 1** - 在项目中，右键单击接口（项目名称旁边），然后单击“生成 TestSuite”。

这里，SOAP – Example 是项目名称，而`CurrencyConvertorSoap`和`CurrencyConvertorSoap12`是接口。

![生成测试套件](img/24f7ca858df55e1f7cd953a02828e0be.png)

**步骤 2** - 将打开一个新向导。根据要求选择选项。

**步骤 3** - 做出选择后，单击“确定”。

![创建测试套件](img/0ac604d1b745ab5f8bb71d4d2d61f54a.png)

**步骤 4** - 检查生成负载测试的复选框。这将为该 TestSuite 中创建的每个测试用例生成一个 `LoadTest`。

**步骤 5** - 在新向导中输入 `TestSuite` 名称，然后单击“确定”。

![测试套件名称](img/2779c72f62b6aab276aaa42e62b23505.png)

创建的 TestSuite 将显示在导航面板中，如以下屏幕截图所示。

![显示导航](img/ce4913b64cd483cbf41a8a3cb8866780.png)

**步骤 6** - 双击 TestSuite 名称，TestSuite 窗口将在右侧面板中打开。由于没有添加测试用例，因此它是空白的。

![右面板](img/9bde417c401623a9686699da44556cd3.png)

TestSuite 属性可以在导航面板的底部看到。可以在 TestSuite 级别添加新的自定义属性。

![自定义属性](img/e41a00035ffebf1828c7f1ea3732e4a7.png)