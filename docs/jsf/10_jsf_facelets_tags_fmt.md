# JSF - Facelets 标签

JSF 提供了特殊的标签来为 Web 应用程序创建通用布局，称为 Facelets 标签。这些标签提供了在一个位置管理多个页面的公共部分的灵活性。

对于这些标签，您需要在 `html` 节点中使用以下 URI 命名空间。

```xml
<html  
   xmlns = "http://www.w3.org/1999/xhtml"  
   xmlns:ui = "http://java.sun.com/jsf/facelets">
```

## Facelets 标签列表

以下是 JSF 2.0 中重要的 Facelets 标签。

| 序列号 | 标签和描述 |
| :--- | :--- |
| 1 | [模板](/jsf/jsf_templates_tag.htm) 我们将演示如何使用以下标签使用模板 <br> * `<ui:insert>` <br> * `<ui:define>` <br> * `<ui:include>` <br> * `<ui:compose>` |
| 2 | [参数](/jsf/jsf_parameters_tag.htm) 我们将演示如何使用以下标签将参数传递到模板文件 <br> * `<ui:param>` |
| 3 | [风俗](/jsf/jsf_custom_tag.htm) 我们将演示如何创建自定义标签 |
| 4 | [消除](/jsf/jsf_remove_tag.htm) 我们将演示从生成的 HTML 页面中删除 JSF 代码的功能 |