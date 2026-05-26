# Java BeanUtils - 实用程序对象和类

## 描述

实用程序类（例如`BeanUtils`、`ConvertUtils`和`PropertyUtils`）可以通过实用程序对象访问，并共享相同的缓存和注册的转换器。您可以为每个静态实用程序类实例化具有相同功能的相应类。

静态实用程序类是仅具有对作为参数传递的对象执行某些操作的静态方法的类。通常这样的类没有状态。

下表显示了静态实用程序类和实用程序对象：

| 序列号 | 静态实用程序类 | 实用对象 |
| --- | --- | --- |
| 1 | `BeanUtils` | `BeanUtilsBean` |
| 2 | `ConvertUtils` | `ConvertUtilsBean` |
| 3 | `PropertyUtils` | `PropertyUtilsBean` |