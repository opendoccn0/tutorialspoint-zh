# Salesforce - 使用表单

* * *

Salesforce 是一个数据驱动的平台。因此，在其应用程序中查看和编辑数据是一项基本要求。与传统的 HTML 表单一样，我们可以在 Saleforce 中创建类似的表单来编辑 Salesforce 中的数据。

## 创建输入表单

输入表单是使用 Visualforce 页面创建的。我们使用路径**Developer Console → File → New → Visualforce Page**打开一个新的 Visualforce 页面。我们编写如下所示的代码，使用**联系人**作为标准控制器，目的是编辑 3 个字段中的值 - 姓名、电子邮件和电话。

![visulaforce 表格代码 1](img/d10e02e49c1abdcc022f6323fce41912.png)

在为 Visualforce 页面运行上述代码后，我们得到以下输出。

![visulaforce 形成结果 1](img/83530ac25cc2a2565de1fa850cddf118.png)

但是我们可以通过将字段对齐到一列并将所有输入字段和标签放入一个块中来进一步改进上述形式。下面给出的代码显示了我们如何向表单添加一个部分和块，并将字段放入一列中。

![visulaforce 表格代码 2](img/d1b748d4ccad2941a751655e5dddd0fa.png)

在 Visualforce 页面运行上述代码后，我们收到以下输出。

![visulaforce 形成结果 2](img/6fffe0f6c1fd1353aae54df54b4a0a39.png)