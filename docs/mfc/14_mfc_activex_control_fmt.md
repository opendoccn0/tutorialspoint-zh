# MFC-Activex 控件

***

## ActiveX 控件容器

**ActiveX 控件容器**是一个父程序，为 ActiveX（以前称为 OLE）控件提供运行环境。

- ActiveX 控件是使用 Microsoft ActiveX 技术的控件。
- ActiveX 不是一种编程语言，而是一组应用程序如何共享信息的规则。
- 程序员可以使用多种语言开发 ActiveX 控件，包括 C、C++、Visual Basic 和 Java。
- 无论是否使用 MFC，您都可以创建能够包含 ActiveX 控件的应用程序，但使用 MFC 则要容易得多。

## 示例一：添加图片控件

让我们看一下在基于 MFC 对话框的应用程序中添加 ActiveX 控件的简单示例。

**步骤 1** - 右键单击​​设计器窗口中的对话框，然后选择插入 ActiveX 控件。

![插入 Activex 控件](img/df91f3036ca65a66810769e1d000e361.png)

**步骤 2** - 选择 `Microsoft Picture Clip Control` 并单击“确定”。

![微软优化校准](img/49ee018f74dd9b4edb9c3883acfad8dd.png)

**步骤 3** - 调整“图片”控件的大小，然后在“属性”窗口中单击“图片”字段。

**步骤 4** - 浏览包含图片的文件夹。选择任意图片。

**步骤 5** - 当您运行此应用程序时，您将看到以下输出。

![插入Activex](img/d7c6fd3994efa8c632ea85067b121d6e.png)

## 示例二：添加进度条控件

让我们看一下另一个简单的例子。

**步骤 1** - 右键单击​​设计器窗口中的对话框。

![设计师之窗](img/9228111f3d4e3cfe8cb6665588ac0769.png)

**步骤 2** - 选择插入 ActiveX 控件。

![设计师之窗](img/b57927a4f4cc41072a6527baa7ce4ddf.png)

**步骤 3** - 选择 `Microsoft ProgressBar Control 6.0`，单击“确定”。

**步骤 4** - 选择进度条并将其在属性窗口中的方向设置为 `1 – ccOrientationVertical`。

**步骤 5** - 为进度栏添加控制变量。

![设计师之窗](img/8b9572f6c473f660b46854f54ca4b8ce.png)

**步骤 6** - 在 `OnInitDialog()` 中添加以下代码。

```cpp
m_progBarCtrl.SetScrollRange(0,100,TRUE);
m_progBarCtrl.put_Value(53);
```

**步骤 7** - 当您再次运行此应用程序时，您也会看到垂直方向的进度条。

![设计师之窗](img/8f148140bdb9895a71518e2294f41d85.png)