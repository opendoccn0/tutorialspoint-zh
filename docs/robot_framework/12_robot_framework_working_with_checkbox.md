# 机器人框架 - 使用复选框

* * *

对于测试来说，了解如何与浏览器交互并定位 html 元素变得很重要。使用机器人框架处理输入字段非常容易。在本章中，我们将学习如何使用 Selenium 库来使用复选框。要使用复选框，我们需要定位器，它是该复选框的主要唯一标识符。定位器可以是 id、name、class 等。

## 复选框测试的项目设置

我们将首先在 Ride 中创建一个与浏览器一起使用的项目。从命令行使用**ride.py**打开ride 。

![复选框测试](img/e4a778f642bfb8c243acab5614df8d8c.png)

单击*“新建项目”*并输入项目*名称，如下面的屏幕截图所示。*

![复选框测试屏幕截图](img/2e1e93c7dea28dc2522ef441bbf1d154.png)

该项目的名称是 Checkbox。单击“确定”保存项目。

右键单击创建的项目名称，然后单击*新建测试用例*-

![复选框测试测试用例](img/5f31e3b7e8eaf19e7082868dc6239231.png)

![复选框测试测试用例Ex](img/3ae0ea355f44de71ad9937b6b24e0fdf.png)

为测试用例命名并单击“确定”。我们已经完成了项目设置。现在我们将为复选框编写测试用例。由于我们需要 Selenium 库，因此我们需要在项目中导入它。

单击左侧的项目并使用*“添加导入”*中的*“库”*。

*![复选框测试库](img/96be4a59be5fbef3431ea3d4b745e918.png)

现在，单击库。将出现一个屏幕，您需要在其中输入库名称 -

![复选框测试出现](img/f6a19a80c2465dd9555d02ab206095e4.png)

单击“确定”，该库将显示在设置中。

![显示复选框测试](img/5aba3921a31237a65454e067f57f2137.png)

给定的名称必须与站点包中安装的文件夹的名称匹配。如果名称不匹配，库名称将显示为红色 -

![复选框测试站点包](img/eb10ea45bfc72b2264889c2b89ab0abb.png)

## 复选框的测试用例

在测试用例中，我们将选中该复选框。要选择该复选框，我们需要标识符定位器。

现在考虑以下复选框的 html 显示 -

```
<input type="checkbox" name="option1" value="Car"> Car

```

对于复选框，我们将名称*作为*定位器。在上面的示例中，*名称*为*option1*。我们还需要该值，以便我们可以选择相同的值。**Car**保存上例中的值。

现在，我们将创建一个带有复选框的测试页面。在浏览器中打开复选框并选择值。

测试用例详细信息如下 -

*   打开浏览器 - URL – Chrome 中的**http://localhost/robotframework/checkbox.html**

*   输入复选框的详细信息。

*   执行测试用例。

在编写测试用例的关键字时，请按 Ctrl + 空格键。它提供了命令的所有详细信息。复选框的详细信息。

用于复选框的关键字是 -

```
Select checkbox name:nameofcheckbox value

```

骑行的命令详细信息如下 -

![复选框名称](img/e9a3fdf7a0152c32bc97e190e29db1af.png)

因此，参数是复选框的定位器。以下是复选框选择测试用例的详细信息 -

![复选框选择](img/7b32f92e9703f4b66ff711e9b95709db.png)

URL 是这样的 -

![复选框网址](img/6c10748688f6bb003c8c644b6cd1c0e8.png)

### 复选框.html

```
<html>
   <head>
      <title>Checkbox Test Page>/title>
   </head>
   <body>
      <form name="myform" method="POST">
         <b>How would you like to travel?</b>
         <div><br>
            <input type="checkbox" name="option1" value="Car"> Car<br>
            <input type="checkbox" name="option2" value="Bus"> Bus<br>
            <input type="checkbox" name="option3" value="Train"> Train<br>
            <input type="checkbox" name="option4" value="Air"> Airways<br>
            <br>
         </div>
      </form>
   </body>
</html>

```

在上面的表单中，我们计划选择 Car，这是一个复选框。测试用例中给出了详细信息。现在，我们将执行测试用例并检查上述表单的复选框的选择。

![复选框规划](img/322090284c4ebaf6ec18f1693e5531ff.png)

执行测试用例时，它会打开 URL **http://localhost/robotframework/checkbox.html**并选择测试用例中给出的名称 Car。

以下是执行细节 -

![复选框执行](img/7d85ef021682b775010406f91ccd4945.png)

### 报告详情

![复选框报告](img/bdb9fa2f746bf17d0101cb302ecab17e.png)

![复选框测试日志](img/d97105153d83c97422c659c56b7dd393.png)

### 日志详情

![复选框详细信息日志](img/c99dcc4e1c95d6eae75c524662ff7f91.png)

## 结论

在本章中，我们学习了如何通过给出复选框的定位器来选择复选框。日志和报告提供了测试用例执行的详细信息以及每个测试用例所花费的时间。*