# SAP Web Dynpro - 协助课程

* * *

在Web Dynpro组件中，您可以创建从抽象类继承的唯一分配的类。辅助类可以存储组件中所需的编码，但不与布局链接。

您可以在辅助类中存储动态文本、在运行时组合的文本或包含可以存储在文本池中的变量。

在 Assistance 类中，您还可以保存不与应用程序布局或控制器直接链接的代码。

使用方法 _WD_COMPONENT_ASSISTANCE~GET_TEXT( ) 允许您访问组件控制器中辅助类的文本符号。当您调用该方法时，将使用文本符号的 3 位 id -

```
method MY_CONTROLLER_METHOD .
data: my_text type string.
my_text = WD_ASSIST->IF_WD_COMPONENT_ASSISTANCE~GET_TEXT( KEY = ‘001’ ).
Endmethod

```

您可以使用每个控制器在辅助类中维护文本符号。单击菜单中的转到 → 文本符号。

**注意**- 每个 ABAP 类都可以充当辅助类，但仅当辅助类派生自类 - CL_WD_COMPONENT_ASSISTANCE 时，与 Web Dynpro 应用程序集成的服务才可用。