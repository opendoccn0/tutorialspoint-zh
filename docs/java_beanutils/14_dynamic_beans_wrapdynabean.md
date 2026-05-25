# Java BeanUtils - WrapDynaBean

* * *

## 描述

正如我们在前面的章节中所看到的，DynaBeans API 提供了*get()*和*set()*方法来动态访问*DynaBeans的简单、索引和映射属性。*相反，您可以使用现有的标准 JavaBeans 类通过*WrapDynaBean*和*WrapDynaClass*来访问所有 bean 。正如名称本身所示，*WrapDynaBean*类用于在现有 JavaBean 类中包装*DynaBean API。*

要使用*WrapDynaBean*类，请创建包装器，如下面的简单代码所示：

```
BeanDemo bean = ...;
DynaBean wrapper = new WrapDynaBean(bean);
String yourName = wrapper.get("yourName");

```