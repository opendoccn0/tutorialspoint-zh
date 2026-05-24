# Magento - 设置翻译

* * *

您可以通过 csv 文件翻译 Magento 默认前端，如下所示 -

查看您的 (root)/app/locale/en_US 文件夹。那里有 .csv 来进行翻译。Mage_Catalog.csv包含使用**/app/code/core/Mage/Catalog/classes**和**/app/design/frontend/default/default/locale/en_US/translate.csv****模板**文件的所有文件的翻译。在这里，您还可以找到**Mage_Adminhtml.csv**，它处理大部分管理翻译。

 ******如果 Magento 翻译失败，您应该检查管理面板中的商店设置，看看您的语言环境是否有问题。

*   在 Magento 管理面板上，转到**“系统”**菜单，然后单击**“配置”**选项。

*   选择左上角商店视图的配置范围。

在常规配置页面上，展开**区域设置选项**部分。

在**“区域设置选项”**下，将“区域设置”设置为商店视图的新语言，然后单击“保存配置”按钮。

![Magento 设置翻译](img/930a1c34df57896aca0d50b44eee4377.png)******