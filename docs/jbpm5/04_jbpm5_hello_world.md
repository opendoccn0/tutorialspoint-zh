# jBPM5 - 世界你好！

* * *

在本章中，我们将使用 jBPM 编写第一个程序“Hello World”。请按照以下步骤操作 -

转到文件 → 新建 → Drools 项目 -

![新项目](img/74f2ff23a9a45de726fb65d75ac213f6.png)

单击**“下一步”**。为第一个项目指定一个适当的名称：在我们的例子中为“HelloWorld”。

![流口水项目](img/ba848026a0959f9febab072191d05ee2.png)

单击**“下一步”**。选择底部的两个复选框，即 -

*   将示例 HelloWorld 流程文件添加到此项目
*   添加用于加载和执行HelloWorld进程的示例类

![新流口水项目](img/a9fb735e2a5d3e86d46bcf899671219b.png)

单击**“下一步”**。单击配置工作区设置（在以下屏幕截图中标记为红色） -

![流口水运行时](img/75582ef92e47e2963a43ffeee840d331.png)

单击**添加**按钮 -

![添加](img/0bec9870da38cac37441217bf191d4f5.png)

单击**“添加”**按钮后，将出现以下屏幕。单击“创建新的 Drools5 运行时”

![Drools5 运行时](img/11cb80a73eec9f90f7434db629baa415.png)

提供下载[droolsjbpm-tools-distribution-5.3.0.Final.zip的二进制文件夹的路径](http://download.jboss.org/drools/release/5.3.0.Final/droolsjbpm-tools-distribution-5.3.0.Final.zip)

然后，选择已安装的 Drools 运行时并单击**“确定”**。

![安装的 Drools 运行时](img/cd7803ac075e0e9141b55c81a20defba.png)

出现以下屏幕。单击**完成**按钮。

![完成按钮](img/d2cdab6e84a24b71cfd9ea9d2b3a841f.png)

现在，在 Eclipse 中打开 Package Explorer 视图。您将看到以下屏幕 -

![包浏览器](img/a15731a64afa28a03f2a19a4b2b1137d.png)

ProcessTest.java类是加载ruleflow(rf) 文件的类，**ruleflow.rf****是**为HelloWorld 项目创建的基本规则流。

双击**ruleflow.rf**文件，您将看到以下规则流 -

![规则流](img/ac84c299dc770cd0df487b613a2a118f.png)

绿色圆圈表示工作流程的开始，而**红色圆圈表示工作流程****的**结束。

 **左侧所示的面板列出了工作流程中使用的不同组件。除了 START 和 END 之外，还有很多组件可以在工作流程中使用，我们将在下一节中介绍它们。

START 和 END 事件之间的 Hello 是一个脚本任务，脚本任务的名称是**Hello**。要查看脚本任务“Hello”中编写了哪些代码，请转到 Windows → 显示视图 → 其他 → 属性。

![显示视图](img/88f11433040949ad594acdffbc50bc8a.png)

**注意**- 在使用 jBPM 时，请始终保持属性视图打开，因为所有配置仅在属性视图中可见。

单击**“确定”**按钮。现在，选择**Hello**，您可以看到“Hello”事件的属性 -

![你好的属性](img/507e10a2887ee7a86e1a50ba71d74bd3.png)

要查看“Hello”事件中编写的完整代码，请选择“ **Action”**属性。

![动作属性](img/5148bb13f6c8bfd075c6a3bd3164ae4e.png)

红色标记的圆圈是操作属性的编辑。单击编辑后 -

![动作编辑器](img/1f6e347a96ff2e221560050a5b5aa98a.png)

您可以编辑此内容并在“Hello”脚本任务中编写要执行的代码。让我们编辑它 -

![动作编辑器](img/d5b8608b201c112da18bc4493f0fc06d.png)

单击**“确定”**。现在打开 ProcessTest.java 类并将其作为 Java 应用程序运行。下面给出的是它的输出 -

![Java应用程序](img/b3e34b8640b58ea352690d85175151ed.png)

ProcessTest.java 类中使用的术语与 Drools 中使用的术语相同。ProcessTest.java 类中需要注意的一点是 -

```
ksession.startProcess("com.sample.ruleflow");

```

**当您编写启动流程的代码时，传递给startProcess**方法的字符串是我们打开工作流程时的 id 属性。

![启动流程](img/3279a25b57d798e532314dea1a125c92.png)**