# java.lang.reflect - 接口

## 介绍

`java.lang.reflect` 接口包含用于获取有关类和对象的反射信息的接口。

## 接口概要

| 编号 | 接口及说明 |
| :--- | :--- |
| 1 | `AnnotatedElement` 表示当前在此 VM 中运行的程序的带注释的元素。 |
| 2 | `GenericArrayType` 表示一个数组类型，其组件类型可以是参数化类型，也可以是类型变量。 |
| 3 | `GenericDeclaration` 所有声明类型变量的实体的通用接口。 |
| 4 | `InvocationHandler` 是代理实例的调用处理程序实现的接口。 |
| 5 | `Member` 是一个接口，反映有关单个成员（字段或方法）或构造函数的标识信息。 |
| 6 | `ParameterizedType` 表示参数化类型，例如 `Collection<String>`。 |
| 7 | `Type` 是 Java 编程语言中所有类型的公共超级接口。 |
| 8 | `List<E>` 这是一个有序集合（也称为序列）。 |
| 9 | `TypeVariable<D extends GenericDeclaration>` `TypeVariable` 是各种类型变量的通用超级接口。 |
| 10 | `WildcardType` 表示通配符类型表达式，如 `?`、`? extends Number`，或 `? super Integer`。 |