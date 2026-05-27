# Spring DI - Autowiring

## 什么是自动装配？

你已经学会了如何在XML配置文件中使用`<bean>`元素声明Bean，以及使用`<constructor-arg>`和`<property>`元素注入Bean。

Spring容器可以在不使用`<constructor-arg>`和`<property>`元素的情况下，**自动装配**协作Bean之间的关系，这有助于减少为大型基于Spring的应用程序编写的XML配置量。

## 自动装配模式

以下是可用于指示Spring容器进行依赖注入自动装配的模式。你可以使用`<bean/>`元素的`autowire`属性来为Bean定义指定**自动装配**模式。

| 序号 | 模式与描述 |
| :--- | :--- |
| 1 | **`no`**<br/>这是默认设置，表示不进行自动装配，你应该使用显式的Bean引用来进行装配。对于这种装配方式，你不需要做任何特殊处理。这就是你在依赖注入章节中已经了解的内容。 |
| 2 | [byName](/spring_dependency_injection/spring_dependency_injection_autowiring_byname.htm)<br/>按属性名自动装配。Spring容器会查看XML配置文件中`autowire`属性设置为*byName*的Bean的属性。然后它尝试将其属性与配置文件中定义的同名Bean进行匹配和装配。 |
| 3 | [byType](/spring_dependency_injection/spring_dependency_injection_autowiring_bytype.htm)<br/>按属性数据类型自动装配。Spring容器会查看XML配置文件中`autowire`属性设置为*byType*的Bean的属性。然后，如果某个属性的**类型**与配置文件中的一个Bean名称完全匹配，它就会尝试进行匹配和装配。如果存在多个这样的Bean，则会抛出致命异常。 |
| 4 | [constructor](/spring_dependency_injection/spring_dependency_injection_autowiring_constructor.htm)<br/>类似于按类型装配，但类型适用于构造函数参数。如果容器中没有恰好一个与构造函数参数类型匹配的Bean，将引发致命错误。 |
| 5 | **`autodetect`**<br/>Spring首先尝试通过*constructor*进行自动装配，如果不起作用，Spring再尝试通过*byType*进行自动装配。 |

你可以使用**`byType`**或**`constructor`**自动装配模式来装配数组和其他类型化的集合。

## 自动装配的限制

当在整个项目中一致地使用自动装配时，效果最佳。如果通常不使用自动装配，那么仅对一两个Bean定义使用它可能会让开发人员感到困惑。虽然自动装配可以显著减少指定属性或构造函数参数的需要，但在使用前你应该考虑自动装配的限制和缺点。

| 序号 | 限制与描述 |
| :--- | :--- |
| 1 | **覆盖的可能性**<br/>你仍然可以使用`<constructor-arg>`和`<property>`设置来指定依赖关系，这些设置将始终覆盖自动装配。 |
| 2 | **基本数据类型**<br/>你无法自动装配所谓的简单属性，如基本类型、`String`和`Class`。 |
| 3 | **本质上的模糊性**<br/>自动装配不如显式装配精确，因此如果可能，优先使用显式装配。 |