# JSF - 验证器标签

## 概述

JSF 提供内置验证器来验证其 UI 组件。这些标签可以验证字段的长度、输入的类型（可以是自定义对象）。

对于这些标签，您需要在 `html` 节点中使用以下 URI 命名空间。

```
<html 
   xmlns = "http://www.w3.org/1999/xhtml" 
   xmlns:f = "http://java.sun.com/jsf/core">
```

以下是 JSF 2.0 中重要的验证器标签：

| 序列号 | 标签和描述 |
| --- | --- |
| 1 | [`f:validateLength`](/jsf/jsf_validatelength_tag.htm)验证字符串的长度 |
| 2 | [`f:validateLongRange`](/jsf/jsf_validatelongrange_tag.htm)验证数值的范围 |
| 3 | [`f:validateDoubleRange`](/jsf/jsf_validatedoublerange_tag.htm)验证浮点值的范围 |
| 4 | [`f:validateRegex`](/jsf/jsf_validateregex_tag.htm)使用给定的正则表达式验证 JSF 组件 |
| 5 | [`f:validator`](/jsf/jsf_customvalidator_tag.htm)创建自定义验证器 |