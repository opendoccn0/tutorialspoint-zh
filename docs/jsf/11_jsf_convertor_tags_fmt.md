# JSF - 转换器标签

---

JSF 提供内置转换器，将其 UI 组件的数据转换为托管 bean 中使用的对象，反之亦然。例如，这些标签可以将文本转换为日期对象，也可以验证输入的格式。

对于这些标签，您需要在 `html` 节点中使用以下 URI 命名空间。

```
<html 
   xmlns = "http://www.w3.org/1999/xhtml" 
   xmlns:f = "http://java.sun.com/jsf/core">
```

以下是 JSF 2.0 中重要的转换器标签：

| 序列号 | 标签和描述 |
| :--- | :--- |
| 1 | [`f:转换数字`](/jsf/jsf_convertnumber_tag.htm) 将字符串转换为所需格式的数字 |
| 2 | [`f:转换日期时间`](/jsf/jsf_convertdatetime_tag.htm) 将字符串转换为所需格式的日期 |
| 3 | [`定制转换器`](/jsf/jsf_customconvertor_tag.htm) 创建自定义转换器 |