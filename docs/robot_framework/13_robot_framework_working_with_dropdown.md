# 机器人框架 - 使用下拉菜单

* * *

在本章中，我们将学习如何使用 Selenium 库使用下拉菜单。

## 下拉测试的项目设置

我们将首先在 Ride 中创建一个与浏览器一起使用的项目。从命令行使用ride.py 打开骑行 -

![下拉测试](img/0778699dc939bd839676e0196f4837f1.png)

单击*“新建项目”*并为您的项目命名。

![下拉新项目](img/080e0cd880fb5df34b967d87ab799787.png)

给出的名称是下拉菜单。单击“确定”保存项目。

右键单击创建的项目名称，然后单击*新建测试用例*-

![下拉新测试用例](img/33795c2f8e98348e318c8c37b9f750f2.png)

![下拉新测试用例 Ex](img/3ca931adeff9549c03afa689deee4a84.png)

为测试用例命名并单击“确定”保存它。

我们已经完成了项目设置。现在，我们将为下拉菜单编写测试用例。由于我们需要 Selenium 库，因此我们需要在项目中导入它。

单击左侧的项目并使用*添加导入*中的*库*，如下所示 -

*![下拉添加导入](img/3d97b6248516e2ce580e538c7cb3b7f1.png)

现在，单击*库*。将出现一个屏幕，您需要在其中输入库名称 -

![下拉库](img/23f8d4dd2f379323abec0d007a2a40cc.png)

单击*“确定”*，该库将显示在设置中。

![显示下拉菜单](img/e646a2dcf1660e037c7f274fd259d19d.png)

给定的名称必须与站点包中安装的文件夹的名称匹配。

如果名称不匹配，库名称将显示为红色 -

![下拉网站包](img/fa7b6496830840c8137aed3cf4705eb0.png)

红色的库导入与 python 中不存在该库一样好。所以现在我们已经完成了 selenium 库导入。

## 下拉测试用例

下拉列表的测试用例将从下拉列表中选择值。要处理这个问题，我们需要该下拉列表的定位器（标识符）。

考虑以下 html 显示的下拉菜单 -

```
<select name = "carbrand">
   <option value = "">Select car brand..</option>
   <option value = "audi">AUDI</option>
   <option value = "bmw">BMW</option>
   <option value = "chevrolet">CHEVROLET</option>
   <option value = "datsun">DATSUN</option>
</select>

```

对于下拉菜单，*名称*是*locator*。在上面的示例中，*名称*是*carbrand*。我们还需要该值，以便我们可以选择相同的值。上面示例中的值是 – *audi、bmw、chevrolet 和 datsun*。

现在，我们将创建一个带有下拉列表的测试页面，在浏览器中打开它并从下拉列表中选择值。

测试用例详细信息如下 -

*   在 Chrome 中打开浏览器 URL - **http://localhost/robotframework/dropdown.html**

*   输入下拉列表的详细信息

*   执行测试用例

在 RIDE 中编写测试用例的关键字时，按 Ctrl + 空格键。这给出了命令的所有详细信息。

对于下拉菜单，我们有三种方法 -

*   按索引从列表中选择
*   按标签从列表中选择
*   按值从列表中选择

我们将通过一个示例来展示上述所有情况的工作原理。

在我们的测试页面中，我们将创建 3 个下拉列表，并将使用上述测试用例按索引、标签和值选择下拉列表。

### 下拉菜单.html

```
<html>
   <head>
      <title>Dropdown</title>
   </head>
   <body>
      <form name="myform" method="POST">
         <div>
            Dropdown By Index:
            <select name = "months">
               <option value = "">Select Months.</option>
               <option value = "Jan">January</option>
               <option value = "Feb">February</option>
               <option value = "Mar">March</option>
               <option value = "Apr">April</option>
               <option value = "May">May</option>
               <option value = "Jun">June</option>
               <option value = "Jul">July</option>
               <option value = "Aug">August</option>
               <option value = "Sept">September</option>
               <option value = "Oct">October</option>
               <option value = "Nov">November</option>
               <option value = "Dec">December</option>
            </select>
         </div>
         <br/>
         <br/>
         <div>
            Dropdown By Label:
            <select name = "days">
               <option value = "">Select Day..</option>
               <option value = "01">01</option>
               <option value = "02">02</option>
               <option value = "03">03</option>
               <option value = "04">04</option>
               <option value = "05">05</option>
               <option value = "06">06</option>
               <option value = "07">07</option>
               <option value = "08">08</option>
               <option value = "09">09</option>
               <option value = "10">10</option>
               <option value = "11">11</option>
               <option value = "12">12</option>
               <option value = "13">13</option>
               <option value = "14">14</option>
               <option value = "15">15</option>
               <option value = "16">16</option>
               <option value = "17">17</option>
               <option value = "18">18</option>
               <option value = "19">19</option>
               <option value = "20">20</option>
               <option value = "21">21</option>
               <option value = "22">22</option>
               <option value = "23">23</option>
               <option value = "24">24</option>
               <option value = "25">25</option>
               <option value = "26">26</option>
               <option value = "27">27</option>
               <option value = "28">28</option>
               <option value = "29">29</option>
               <option value = "30">30</option>
               <option value = "31">31</option>
            </select>
         </div>
         <br/>
         <br/>
         <div>
            Dropdown By Value:
            <select name = "year">
               <option value = "">Select year..</option>
               <option value = "0">2000</option>
               <option value = "1">2001</option>
               <option value = "2">2002</option>
               <option value = "3">2003</option>
               <option value = "4">2004</option>
               <option value = "5">2005</option>
               <option value = "6">2006</option>
               <option value = "7">2007</option>
               <option value = "8">2008</option>
               <option value = "9">2009</option>
               <option value = "10">2010</option>
               <option value = "11">2011</option>
               <option value = "12">2012</option>
               <option value = "13">2013</option>
               <option value = "14">2014</option>
               <option value = "15">2015</option>
               <option value = "16">2016</option>
               <option value = "17">2017</option>
               <option value = "18">2018</option>
            </select>
         </div>
      </form>
   </body>
</html>

```

![下拉示例](img/e2d591f845661fc4d43ffa18b085460b.png)

我们将为 Ride 中的所有 3 个下拉选项添加测试用例。

对于索引，我们需要传递该下拉列表的定位器 – 名称或 id 以及需要选择的元素的索引。

### 按索引选择列表 – 示例

```
<select name = "months">
   <option value = "">Select Months.</option> // index 0
   <option value = "Jan">January</option> //index 1
   <option value = "Feb">February</option> // index 2
   <option value = "Mar">March</option> // index 3
   <option value = "Apr">April</option> // index 4
   <option value = "May">May</option> // index 5
   <option value = "Jun">June</option> // index 6
   <option value = "Jul">July</option> // index 7
   <option value = "Aug">August</option> // index 8
   <option value = "Sept">September</option> //index 9
   <option value = "Oct">October</option> //index 10
   <option value = "Nov">November</option> //index 11
   <option value = "Dec">December</option> // index 12
</select>

```

现在，我们要选择月份为 5 月，因此测试用例中给出的索引为 5。

当您打开屏幕上的下拉菜单时，会看到标签。

![下拉屏幕](img/0ce8416853a24e597e70b1d31c12b8eb.png)

如果您想选择一天，可以从下拉列表中选择一天。

### 按值从列表中选择

这是今年的名单。该列表的值从 0 到 18。

```
<select name = "year">
   <option value = "">Select year..</option>
   <option value = "0">2000</option>
   <option value = "1">2001</option>
   <option value = "2">2002</option>
   <option value = "3">2003</option>
   <option value = "4">2004</option>
   <option value = "5">2005</option>
   <option value = "6">2006</option>
   <option value = "7">2007</option>
   <option value = "8">2008</option>
   <option value = "9">2009</option>
   <option value = "10">2010</option>
   <option value = "11">2011</option>
   <option value = "12">2012</option>
   <option value = "13">2013</option>
   <option value = "14">2014</option>
   <option value = "15">2015</option>
   <option value = "16">2016</option>
   <option value = "17">2017</option>
   <option value = "18">2018</option>
</select>

```

如果要选择任何年份，请获取与该年份对应的值并在测试用例中添加相同的值。例如，如果您要选择 2017 年，则值为 17。

这是测试用例的最终列表 -

![下拉测试用例](img/ea881c487dcc49f7f8de5a42f834c033.png)

执行后，这是根据测试用例对下拉列表进行的选择 -

![下拉选择](img/8d7a03988193dd8191198c0a5fcf3aef.png)

### 执行详情

![下拉执行详细信息](img/725dad2abdd9a74896652147f5c06f60.png)

### 报告详情

![下拉报告详细信息](img/3b26608379c235e26fbf76d3db629655.png)

### 日志详细信息

![下拉日志详细信息](img/b0b9a7ae9b762cf14d685f094160fdc7.png)

### 日志中的测试用例详细信息

![下拉测试用例详细信息](img/651fcc6fef2043752a8730f5a341141b.png)

## 结论

我们已经了解了如何按值、索引和标签使用下拉菜单。我们可以参考日志和报告来获取执行的测试用例的详细信息。*