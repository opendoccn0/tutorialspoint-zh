# Magento - 设置联系人

* * *

Magento 有内置的联系表单，可用于一般联系，可以在 Magento 安装的页脚部分找到。

以下是在 Magento 中创建联系表单的步骤 -

**步骤 1** - 登录到您的 Magento 管理面板。

**步骤 2** - 转到**CMS**菜单并单击**页面**选项。

![Magento 设置](img/e79e204d4385d3b491818aa88c04a30b.png)

**步骤 3** - 选择您要编辑的页面，或者您可以通过单击“**添加新页面”**按钮创建新页面。

![Magento 设置](img/96e2eba66550854bbdf858a083b19c74.png)

**步骤 4** - 单击页面左侧的**内容**选项，这将打开所见即所得编辑器，然后单击显示**HTML 源编辑器窗口的****HTML**选项并粘贴以下代码。

 **```
<!- CONTACT FORM- >
   {{block type = "core/template" name = "contactForm" 
      form_action = "/contacts/index/post" template = "contacts/form.phtml"}}
<!- END OF CONTACT FORM- >

```

**步骤 5** - 单击**“保存页面”**按钮并预览创建的页面以查看联系表单。

![Magento 设置](img/032269e5f9d0ab88db40f2a79b591625.png)**