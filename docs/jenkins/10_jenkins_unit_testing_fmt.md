# Jenkins - 单元测试

Jenkins 为 `Junit` 提供了开箱即用的功能，并提供了许多用于其他技术的单元测试的插件，例如用于 `.Net` 单元测试的 `MSTest`。如果您访问链接 [https://wiki.jenkins-ci.org/display/JENKINS/xUnit+Plugin](https://wiki.jenkins-ci.org/display/JENKINS/xUnit+Plugin)，它将提供可用的单元测试插件列表。

![单元测试](img/0fc05e4e741d5ac2a49d1d4b77976334.png) ![单元测试插件](img/41561580a3540e10efdc42d4bcf6742f.png)

## Jenkins 中的 Junit 测试示例

下面的例子将考虑：

*   一个基于 `Junit` 的简单 `HelloWorldTest` 类。
*   `Ant` 作为 Jenkins 中的构建工具来相应地构建类。

### 步骤 1
转到 Jenkins 仪表板并单击现有的 `HelloWorld` 项目并选择“配置”选项。

![联合测试示例](img/aaeb73d14a6226c17a3a536d87e3cf28.png)

### 步骤 2
浏览到“添加构建步骤”部分，然后选择“调用 `Ant`”选项。

![调用Ant](img/e29a40418ac9b15200b62683bcce5e21.png)

### 步骤 3
单击“高级”按钮。

![高级按钮](img/31cfbf7e1a416f5c01160d8bfb07d259.png)

### 步骤 4
在构建文件部分中，输入 `build.xml` 文件的位置。

![XML 位置](img/49bd41b95425eba2655273475e1dd1af.png)

### 步骤 5
接下来单击“添加构建后选项”选项，然后选择“发布 `Junit` 测试结果报告”选项。

![发布 Junit 报告](img/29e342e49a900d270ac31aaf3ddb0096.png)

### 步骤 6
在测试报告 `XML` 中，输入如下所示的位置。确保 `Reports` 是在 `HelloWorld` 项目工作区中创建的文件夹。`“*.xml”` 基本上告诉 Jenkins 获取由运行 `Junit` 测试用例生成的结果 `xml` 文件。这些 `xml` 文件随后会转换为可供稍后查看的报告。

完成后，单击最后的“保存”选项。

![报告测试 XML](img/f91a2c06f3476c8d20179cfe87886c83.png)

### 步骤 7
保存后，您可以单击“立即构建”选项。

构建完成后，构建状态将显示构建是否成功。在构建输出信息中，您现在会注意到一个名为“测试结果”的附加部分。在我们的例子中，我们输入了一个负面的测试用例，这样结果就会失败，只是作为一个例子。

![构建选项](img/ef5f164c33c1005d58cd378b39a09447.png)

人们可以转到控制台输出来查看更多信息。但更有趣的是，如果您单击“测试结果”，您现在将看到测试结果的详细信息。

![测试结果](img/b9d19526c9a98be959e7102fa9781321.png)