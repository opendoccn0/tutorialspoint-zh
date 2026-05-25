# SAP UI5 - 记事本控件

* * *

控件用于定义外观和屏幕区域**。**它包含宽度和文本等属性。这些属性用于修改外观或更改控件显示的数据。您可以创建聚合控件或关联控件。

**控件的关联控件**被定义为松散相关的控件，它们不是子控件或主控件的一部分。控件用于触发明确定义的事件。

SAPUI5中的控件可以直接使用工具或JavaScript文件创建。使用extend()方法创建的控件也称为**记事本控件**。

以下代码用于使用 Extend 方法定义 Control -

```
Sap.ui.core.control.extend (sname, oDefinition);

```

传递给该控件的参数 -

*   控件名称
*   控件的定义

控件的定义包含控件API、聚合、事件等信息以及实现方法。

您还可以创建自定义控件。自定义控件的定义可以包含公共和私有方法、元数据和渲染方法等。

```
metadata:{
   properties: {},
   events: {},
   aggregations: {}
},

publicMethod: function() {},
_privateMethod: function() {},
init: function() {}
onclick: function(e) {},
renderer: function(rm, oControl) {}

```

创建一个新的控件继承自 Button -

```
Sap.ui.commons.Button.extend (sname, oDefinition);

```

**控件定义中的元数据**由控件属性、事件和聚合的对象组成。

## 财产

*   Type：控件属性的数据类型
*   String：字符串属性的字符串
*   数字属性的 Int 或 float
*   Int[] 表示整数数组
*   String[] 表示字符串数组

## 活动

事件仅由名称事件定义。您通常将空对象传递给事件。应用程序使用enablePreventDefault标志来中断事件。

```
Events: {
   Logout:{},
   Close: {
      enablePreventDefault : true
   }
}

```