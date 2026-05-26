# java.lang.reflect - 修饰符类

***

## 介绍

`java.lang.reflect.Modifier`类提供静态方法和常量来解码类和成员访问修饰符。修饰符组被表示为具有代表不同修饰符的不同位位置的整数。表示修饰符的常量值取自《Java 虚拟机规范》第 4.1、4.4、4.5 和 4.7 节中的表。

## 类声明

以下是`java.lang.reflect.Modifier`类的声明-

```
public class Modifier
   extends Object
```

## 领域

以下是`java.lang.reflect.Modifier`类的字段-

*   `static int ABSTRACT` - 表示抽象修饰符的 int 值。
*   `static int FINAL` - 表示最终修饰符的 int 值。
*   `static int INTERFACE` - 表示接口修饰符的 int 值。
*   `static int NATIVE` - 表示本机修饰符的 int 值。
*   `static int PRIVATE` - 表示私有修饰符的 int 值。
*   `static int PROTECTED` - 表示受保护修饰符的 int 值。
*   `static int PUBLIC` - 表示 public 修饰符的 int 值。
*   `static int STATIC` - 表示 static 修饰符的 int 值。
*   `static int STRICT` - 表示 strictfp 修饰符的 int 值。
*   `static int SYNCHRONIZED` - 表示同步修饰符的 int 值。
*   `static int TRANSIENT` - 表示瞬态修饰符的 int 值。
*   `static int VOLATILE` - 表示 volatile 修饰符的 int 值。

## 构造函数

| 先生。 | 构造函数及描述 |
| --- | --- |
| 1 | `Modifier()`默认构造函数。 |

## 类方法

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [static int classModifiers()](/javareflect/javareflect_modifier_classmodifiers.htm)返回一个 int 值，将可应用于类的源语言修饰符组合在一起。 |
| 2 | [static int constructorModifiers()](/javareflect/javareflect_modifier_constructormodifiers.htm)返回一个 int 值，将可应用于构造函数的源语言修饰符组合在一起。 |
| 3 | [static int fieldModifiers()](/javareflect/javareflect_modifier_fieldmodifiers.htm)返回一个 int 值，将可应用于字段的源语言修饰符组合在一起。 |
| 4 | [static int interfaceModifiers()](/javareflect/javareflect_modifier_interfacemodifiers.htm)返回一个 int 值，将可应用于接口的源语言修饰符组合在一起。 |
| 5 | [static boolean isAbstract(int mod)](/javareflect/javareflect_modifier_isabstract.htm)如果整数参数包含抽象修饰符，则返回 true，否则返回 false。 |
| 6 | [static boolean isFinal(int mod)](/javareflect/javareflect_modifier_isfinal.htm)如果整数参数包含 Final 修饰符，则返回 true，否则返回 false。 |
| 7 | [static boolean isInterface(int mod)](/javareflect/javareflect_modifier_isinterface.htm)如果整数参数包含接口修饰符，则返回 true，否则返回 false。 |
| 8 | [static boolean isNative(int mod)](/javareflect/javareflect_modifier_isnative.htm)如果整数参数包含 native 修饰符，则返回 true，否则返回 false。 |
| 9 | [static boolean isPrivate(int mod)](/javareflect/javareflect_modifier_isprivate.htm)如果整数参数包含 private 修饰符，则返回 true，否则返回 false。 |
| 10 | [static boolean isProtected(int mod)](/javareflect/javareflect_modifier_isprotected.htm)如果整数参数包含 protected 修饰符，则返回 true，否则返回 false。 |
| 11 | [static boolean isPublic(int mod)](/javareflect/javareflect_modifier_ispublic.htm)如果整数参数包含 public 修饰符，则返回 true，否则返回 false。 |
| 12 | [static boolean isStatic(int mod)](/javareflect/javareflect_modifier_isstatic.htm)如果整数参数包含 static 修饰符，则返回 true，否则返回 false。 |
| 13 | [static boolean isStrict(int mod)](/javareflect/javareflect_modifier_isstrict.htm)如果整数参数包含 strictfp 修饰符，则返回 true，否则返回 false。 |
| 14 | [static boolean isSynchronized(int mod)](/javareflect/javareflect_modifier_issynchronized.htm)如果整数参数包含同步修饰符，则返回 true，否则返回 false。 |
| 15 | [static boolean isTransient(int mod)](/javareflect/javareflect_modifier_istransient.htm)如果整数参数包含瞬态修饰符，则返回 true，否则返回 false。 |
| 16 | [static boolean isVolatile(int mod)](/javareflect/javareflect_modifier_isvolatile.htm)如果整数参数包含 volatile 修饰符，则返回 true，否则返回 false。 |
| 17 | [static int methodModifiers()](/javareflect/javareflect_modifier_methodmodifiers.htm)返回一个 int 值，将可应用于方法的源语言修饰符组合在一起。 |
| 18 | [static String toString(int mod)](/javareflect/javareflect_modifier_tostring.htm)返回描述指定修饰符中的访问修饰符标志的字符串。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.Object`