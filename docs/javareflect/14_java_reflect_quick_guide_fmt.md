# java.lang.reflect - 快速指南

# java.lang.reflect - AccessibleObject 类

## 介绍

`java.lang.reflect.AccessibleObject`类是`Field`、`Method`和`Constructor`对象的基类。它提供了在使用反射对象时将其标记为抑制默认 Java 语言访问控制检查的功能。当字段、方法或构造函数分别用于设置或获取字段、调用方法或创建和初始化类的新实例时，将对公共、默认（包）访问、受保护和私有成员执行访问检查。在反射对象中设置可访问标志允许具有足够权限的复杂应用程序（例如 Java 对象序列化或其他持久性机制）以通常被禁止的方式操作对象。

## 类声明

以下是`java.lang.reflect.AccessibleObject`类的声明：

```
public class AccessibleObject
   extends Object
      implements AnnotatedElement
```

## 构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected AccessibleObject()` 构造函数：仅由 Java 虚拟机使用。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `<T extends Annotation> T getAnnotation(Class<T> annotationClass)` 如果存在指定类型的该元素的注释，则返回该元素的注释，否则返回 `null`。 |
| 2 | `Annotation[] getAnnotations()` 返回此元素上存在的所有注释。 |
| 3 | `Annotation[] getDeclaredAnnotations()` 返回直接出现在该元素上的所有注释。 |
| 4 | `boolean isAccessible()` 获取该对象的可访问标志的值。 |
| 5 | `boolean isAnnotationPresent(Class<? extends Annotation> annotationClass)` 如果此元素上存在指定类型的注释，则返回 `true`，否则返回 `false`。 |
| 6 | `static void setAccessible(AccessibleObject[] array, boolean flag)` 通过单个安全检查为对象数组设置可访问标志的便捷方法（为了提高效率）。 |
| 7 | `void setAccessible(boolean flag)` 将此对象的可访问标志设置为指示的布尔值。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`

# java.lang.reflect - Array 类

## 介绍

`java.lang.reflect.Array`类提供静态方法来动态创建和访问 Java 数组。数组允许在`get`或`set`操作期间发生扩大转换，但如果发生缩小转换，则会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Array`类的声明：

```
public final class Array
   extends Object
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `static Object get(Object array, int index)` 返回指定数组对象中索引组件的值。 |
| 2 | `static boolean getBoolean(Object array, int index)` 以布尔值形式返回指定数组对象中索引组件的值。 |
| 3 | `static byte getByte(Object array, int index)` 以字节形式返回指定数组对象中索引组件的值。 |
| 4 | `static char getChar(Object array, int index)` 以 `char` 形式返回指定数组对象中索引组件的值。 |
| 5 | `static double getDouble(Object array, int index)` 以双精度形式返回指定数组对象中索引组件的值。 |
| 6 | `static float getFloat(Object array, int index)` 以浮点形式返回指定数组对象中索引组件的值。 |
| 7 | `static int getInt(Object array, int index)` 以 `int` 形式返回指定数组对象中索引组件的值。 |
| 8 | `static int getLength(Object array)` 以 `int` 形式返回指定数组对象的长度。 |
| 9 | `static long getLong(Object array, int index)` 以 `long` 形式返回指定数组对象中索引组件的值。 |
| 10 | `static short getShort(Object array, int index)` 以短整型形式返回指定数组对象中索引组件的值。 |
| 11 | `static Object newInstance(Class<?> componentType, int... dimensions)` 创建具有指定组件类型和维度的新数组。 |
| 12 | `static Object newInstance(Class<?> componentType, int length)` 创建具有指定组件类型和长度的新数组。 |
| 13 | `static void set(Object array, int index, Object value)` 将指定数组对象的索引组件的值设置为指定的新值。 |
| 14 | `static void setBoolean(Object array, int index, boolean z)` 将指定数组对象的索引组件的值设置为指定的布尔值。 |
| 15 | `static void setByte(Object array, int index, byte b)` 将指定数组对象的索引组件的值设置为指定的字节值。 |
| 16 | `static void setChar(Object array, int index, char c)` 将指定数组对象的索引组件的值设置为指定的 `char` 值。 |
| 17 | `static void setDouble(Object array, int index, double d)` 将指定数组对象的索引组件的值设置为指定的 `double` 值。 |
| 18 | `static void setFloat(Object array, int index, float f)` 将指定数组对象的索引组件的值设置为指定的浮点值。 |
| 19 | `static void setInt(Object array, int index, int i)` 将指定数组对象的索引组件的值设置为指定的 `int` 值。 |
| 20 | `static void setLong(Object array, int index, long l)` 将指定数组对象的索引组件的值设置为指定的 `long` 值。 |
| 21 | `static void setShort(Object array, int index, short s)` 将指定数组对象的索引组件的值设置为指定的短值。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`

# java.lang.reflect - Constructor<T> 类

## 介绍

`java.lang.reflect.Constructor`类提供有关类的单个构造函数的信息和访问权限。当将`newInstance()`的实际参数与底层构造函数的形式参数匹配时，构造函数允许发生扩大转换，但如果发生缩小转换，则会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Constructor`类的声明：

```
public final class Constructor<T>
   extends AccessibleObject
      implements GenericDeclaration, Member
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `boolean equals(Object obj)` 将此构造函数与指定对象进行比较。 |
| 2 | `<T extends Annotation> T getAnnotation(Class<T> annotationClass)` 如果存在指定类型的该元素的注释，则返回该元素的注释，否则返回 `null`。 |
| 3 | `Annotation[] getDeclaredAnnotations()` 返回直接出现在该元素上的所有注释。 |
| 4 | `Class<T> getDeclaringClass()` 返回表示声明此 `Constructor` 对象表示的构造函数的 `Class` 对象。 |
| 5 | `Class<?>[] getExceptionTypes()` 返回 `Class` 对象的数组，这些对象表示声明为此 `Constructor` 对象表示的基础构造函数抛出的异常类型。 |
| 6 | `Type[] getGenericExceptionTypes()` 返回 `Type` 对象的数组，这些对象表示声明为此 `Constructor` 对象引发的异常。 |
| 7 | `Type[] getGenericParameterTypes()` 返回 `Type` 对象的数组，这些对象按声明顺序表示此 `Constructor` 对象表示的方法的形式参数类型。 |
| 8 | `int getModifiers()` 以整数形式返回由此 `Constructor` 对象表示的构造函数的 Java 语言修饰符。 |
| 9 | `String getName()` 以字符串形式返回此构造函数的名称。 |
| 10 | `Annotation[][] getParameterAnnotations()` 返回一个数组数组，这些数组按声明顺序表示此 `Constructor` 对象表示的方法的形式参数上的注释。 |
| 11 | `Class<?>[] getParameterTypes()` 返回一个 `Class` 对象数组，这些对象按声明顺序表示由此 `Constructor` 对象表示的构造函数的形式参数类型。 |
| 12 | `int hashCode()` 返回此构造函数的哈希码。 |
| 13 | `boolean isSynthetic()` 如果此构造函数是合成构造函数，则返回 `true`；否则返回 `false`。 |
| 14 | `boolean isVarArgs()` 如果此构造函数被声明为采用可变数量的参数，则返回 `true`；否则返回 `false`。 |
| 15 | `T newInstance(Object... initargs)` 使用此 `Constructor` 对象表示的构造函数来创建并初始化构造函数声明类的新实例，并使用指定的初始化参数。 |
| 16 | `String toGenericString()` 返回描述此构造函数的字符串，包括类型参数。 |
| 17 | `String toString()` 返回描述此构造函数的字符串。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.reflect.AccessibleObject`
*   `java.lang.Object`

# java.lang.reflect - Field 类

## 介绍

`java.lang.reflect.Field`类提供有关类或接口的单个字段的信息和动态访问。反射字段可以是类（静态）字段或实例字段。`Field`允许在`get`或`set`访问操作期间发生扩大转换，但如果发生缩小转换，则会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Field`类的声明：

```
public final class Field
   extends AccessibleObject
      implements Member
```

# java.lang.reflect - Field类

## 介绍

`java.lang.reflect.Field`类提供有关类或接口上单个字段的信息和访问权限。反射的字段可以是类字段（静态）或实例字段。`Field`允许在设置或获取字段值时进行扩展转换，但如果需要缩小转换，则会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Field`类的声明：

```
public final class Field
   extends AccessibleObject
      implements Member
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`boolean equals(Object obj)`](/javareflect/javareflect_field_equals.htm) 将此字段与指定对象进行比较。 |
| 2 | [`Object get(Object obj)`](/javareflect/javareflect_field_get.htm) 返回指定对象上此`Field`表示的字段的值。 |
| 3 | [`<T extends Annotation> T getAnnotation(Class<T> annotationClass)`](/javareflect/javareflect_field_getannotation.htm) 如果存在指定类型的该元素的注释，则返回该元素的注释，否则返回`null`。 |
| 4 | [`boolean getBoolean(Object obj)`](/javareflect/javareflect_field_getboolean.htm) 获取静态或实例`boolean`字段的值。 |
| 5 | [`byte getByte(Object obj)`](/javareflect/javareflect_field_getbyte.htm) 获取静态或实例`byte`字段的值。 |
| 6 | [`char getChar(Object obj)`](/javareflect/javareflect_field_getchar.htm) 获取`char`类型或可通过扩展转换转换为`char`类型的其他基本类型的静态或实例字段的值。 |
| 7 | [`Annotation[] getDeclaredAnnotations()`](/javareflect/javareflect_field_getdeclaredannotations.htm) 返回直接出现在该元素上的所有注释。 |
| 8 | [`Class<?> getDeclaringClass()`](/javareflect/javareflect_field_getdeclaringclass.htm) 返回表示声明此`Field`对象表示的字段的类或接口的`Class`对象。 |
| 9 | [`double getDouble(Object obj)`](/javareflect/javareflect_field_getdouble.htm) 获取`double`类型或可通过扩展转换转换为`double`类型的其他基本类型的静态或实例字段的值。 |
| 10 | [`float getFloat(Object obj)`](/javareflect/javareflect_field_getfloat.htm) 获取`float`类型或可通过扩展转换转换为`float`类型的其他基本类型的静态或实例字段的值。 |
| 11 | [`Type getGenericType()`](/javareflect/javareflect_field_getgenerictype.htm) 返回一个`Type`对象，该对象表示此`Field`对象表示的字段的声明类型。 |
| 12 | [`int getInt(Object obj)`](/javareflect/javareflect_field_getint.htm) 获取`int`类型或可通过扩展转换转换为`int`类型的其他基本类型的静态或实例字段的值。 |
| 13 | [`long getLong(Object obj)`](/javareflect/javareflect_field_getlong.htm) 获取`long`类型或可通过扩展转换转换为`long`类型的其他基本类型的静态或实例字段的值。 |
| 14 | [`int getModifiers()`](/javareflect/javareflect_field_getmodifiers.htm) 以整数形式返回由此`Field`对象表示的字段的Java语言修饰符。 |
| 15 | [`String getName()`](/javareflect/javareflect_field_getname.htm) 返回由此`Field`对象表示的字段的名称。 |
| 16 | [`short getShort(Object obj)`](/javareflect/javareflect_field_getshort.htm) 获取`Short`类型或可通过扩展转换转换为`Short`类型的其他基本类型的静态或实例字段的值。 |
| 17 | [`Class<?> getType()`](/javareflect/javareflect_field_gettype.htm) 返回一个`Class`对象，该对象标识由此`Field`对象表示的字段的声明类型。 |
| 18 | [`int hashCode()`](/javareflect/javareflect_field_hashcode.htm) 返回该字段的哈希码。 |
| 19 | [`boolean isEnumConstant()`](/javareflect/javareflect_field_isenumconstant.htm) 如果该字段表示枚举类型的元素，则返回`true`；否则返回`false`。 |
| 20 | [`boolean isSynthetic()`](/javareflect/javareflect_field_issynthetic.htm) 如果当前对象表示的字段是合成的，则此方法返回`true`，否则返回`false`。 |
| 21 | [`void setBoolean(Object obj, boolean z)`](/javareflect/javareflect_field_setboolean.htm) 将指定对象的字段值设置为`boolean`值。 |
| 22 | [`void setByte(Object obj, byte b)`](/javareflect/javareflect_field_setbyte.htm) 将指定对象上的字段值设置为`byte`。 |
| 23 | [`void setChar(Object obj, char c)`](/javareflect/javareflect_field_setchar.htm) 将指定对象上的字段值设置为字符。 |
| 24 | [`void setDouble(Object obj, double d)`](/javareflect/javareflect_field_setdouble.htm) 将指定对象上的字段值设置为双精度值。 |
| 25 | [`void setFloat(Object obj, float f)`](/javareflect/javareflect_field_setfloat.htm) 将字段的值设置为指定对象上的浮点数。 |
| 26 | [`void setInt(Object obj, int i)`](/javareflect/javareflect_field_setint.htm) 将指定对象上的字段值设置为`int`。 |
| 27 | [`void setLong(Object obj, long l)`](/javareflect/javareflect_field_setlong.htm) 将指定对象上的字段值设置为`long`。 |
| 28 | [`void setShort(Object obj, short s)`](/javareflect/javareflect_field_setshort.htm) 将指定对象上的字段值设置为短值。 |
| 29 | [`String toGenericString()`](/javareflect/javareflect_field_togenericstring.htm) 返回描述此字段的字符串，包括其通用类型。 |
| 30 | [`String toString()`](/javareflect/javareflect_field_tostring.htm) 返回描述该字段的字符串。 |

## 继承的方法

该类继承了以下类的方法：
* `java.lang.reflect.AccessibleObject`
* `java.lang.Object`

# java.lang.reflect - Method类

## 介绍

`java.lang.reflect.Method`类提供有关类或接口上的单个方法的信息和访问权限。反射的方法可以是类方法，也可以是实例方法（包括抽象方法）。当将要调用的实际参数与底层方法的形式参数相匹配时，方法允许发生扩大转换，但如果发生缩小转换，它会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Method`类的声明：

```
public final class Method
   extends AccessibleObject
      implements GenericDeclaration, Member
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`boolean equals(Object obj)`](/javareflect/javareflect_method_equals.htm) 将此方法与指定对象进行比较。 |
| 2 | [`<T extends Annotation> T getAnnotation(Class<T> annotationClass)`](/javareflect/javareflect_method_getannotation.htm) 如果存在指定类型的该元素的注释，则返回该元素的注释，否则返回`null`。 |
| 3 | [`Annotation[] getDeclaredAnnotations()`](/javareflect/javareflect_method_getdeclaredannotations.htm) 返回直接出现在该元素上的所有注释。 |
| 4 | [`Class<?> getDeclaringClass()`](/javareflect/javareflect_method_getdeclaringclass.htm) 返回表示声明此`Method`对象表示的方法的类的`Class`对象。 |
| 5 | [`Object getDefaultValue()`](/javareflect/javareflect_method_getdefaultvalue.htm) 返回此`Method`实例表示的注释成员的默认值。 |
| 6 | [`Class<?>[] getExceptionTypes()`](/javareflect/javareflect_method_getexceptiontypes.htm) 返回`Class`对象的数组，这些对象表示声明为此`Constructor`对象表示的基础构造函数抛出的异常类型。 |
| 7 | [`Type[] getGenericExceptionTypes()`](/javareflect/javareflect_method_getgenericexceptiontypes.htm) 返回`Type`对象的数组，这些对象表示声明为此`Constructor`对象引发的异常。 |
| 8 | [`Type[] getGenericParameterTypes()`](/javareflect/javareflect_method_getgenericparametertypes.htm) 返回`Type`对象的数组，这些对象按声明顺序表示此`Constructor`对象表示的方法的形式参数类型。 |
| 9 | [`Type getGenericReturnType()`](/javareflect/javareflect_method_getgenericreturntype.htm) 返回一个`Type`对象，该对象表示此`Method`对象表示的方法的正式返回类型。 |
| 10 | [`int getModifiers()`](/javareflect/javareflect_method_getmodifiers.htm) 以整数形式返回此`Method`对象表示的方法的Java语言修饰符。 |
| 11 | [`String getName()`](/javareflect/javareflect_method_getname.htm) 以字符串形式返回此方法的名称。 |
| 12 | [`Annotation[][] getParameterAnnotations()`](/javareflect/javareflect_method_getparameterannotations.htm) 返回一个数组数组，这些数组按声明顺序表示此`Method`对象表示的方法的形式参数上的注释。 |
| 13 | [`Class<?>[] getParameterTypes()`](/javareflect/javareflect_method_getparametertypes.htm) 返回`Class`对象数组，这些对象按声明顺序表示此`Method`对象表示的构造函数的形式参数类型。 |
| 14 | [`Class<?> getReturnType()`](/javareflect/javareflect_method_getreturntype.htm) 返回一个`Class`对象，该对象表示此`Method`对象表示的方法的正式返回类型。 |
| 15 | [`int hashCode()`](/javareflect/javareflect_method_hashcode.htm) 返回此构造函数的哈希码。 |
| 16 | [`Object invoke(Object obj, Object... args)`](/javareflect/javareflect_method_invoke.htm) 使用指定参数在指定对象上调用此`Method`对象表示的基础方法。 |
| 17 | [`boolean isBridge()`](/javareflect/javareflect_method_isbridge.htm) 如果此方法是桥接方法，则返回`true`；否则返回`false`。 |
| 18 | [`boolean isSynthetic()`](/javareflect/javareflect_method_issynthetic.htm) 如果此方法是合成方法，则返回`true`；否则返回`false`。 |
| 19 | [`boolean isVarArgs()`](/javareflect/javareflect_method_isvarargs.htm) 如果此方法被声明为采用可变数量的参数，则返回`true`；否则返回`false`。 |
| 20 | [`String toGenericString()`](/javareflect/javareflect_method_togenericstring.htm) 返回描述此方法的字符串，包括类型参数。 |
| 21 | [`String toString()`](/javareflect/javareflect_method_tostring.htm) 返回描述此方法的字符串。 |

## 继承的方法

该类继承了以下类的方法：
* `java.lang.reflect.AccessibleObject`
* `java.lang.Object`

# java.lang.reflect - Modifier类

## 介绍

`java.lang.reflect.Modifier`类提供静态方法和常量来解码类和成员访问修饰符。修饰符组被表示为具有代表不同修饰符的不同位位置的整数。表示修饰符的常量值取自《Java虚拟机规范》第4.1、4.4、4.5和4.7节中的表。

## 类声明

以下是`java.lang.reflect.Modifier`类的声明：

```
public class Modifier
   extends Object
```

## 字段

以下是`java.lang.reflect.Modifier`类的字段：
* `static int ABSTRACT` - 表示`abstract`修饰符的`int`值。
* `static int FINAL` - 表示`final`修饰符的`int`值。
* `static int INTERFACE` - 表示`interface`修饰符的`int`值。
* `static int NATIVE` - 表示`native`修饰符的`int`值。
* `static int PRIVATE` - 表示`private`修饰符的`int`值。
* `static int PROTECTED` - 表示`protected`修饰符的`int`值。
* `static int PUBLIC` - 表示`public`修饰符的`int`值。
* `static int STATIC` - 表示`static`修饰符的`int`值。
* `static int STRICT` - 表示`strictfp`修饰符的`int`值。
* `static int SYNCHRONIZED` - 表示`synchronized`修饰符的`int`值。
* `static int TRANSIENT` - 表示`transient`修饰符的`int`值。
* `static int VOLATILE` - 表示`volatile`修饰符的`int`值。

## 构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Modifier()` 默认构造函数。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`static int classModifiers()`](/javareflect/javareflect_modifier_classmodifiers.htm) 返回一个 `int` 值，将可应用于类的源语言修饰符组合在一起。 |
| 2 | [`static int constructorModifiers()`](/javareflect/javareflect_modifier_constructormodifiers.htm) 返回一个 `int` 值，将可应用于构造函数的源语言修饰符组合在一起。 |
| 3 | [`static int fieldModifiers()`](/javareflect/javareflect_modifier_fieldmodifiers.htm) 返回一个 `int` 值，将可应用于字段的源语言修饰符组合在一起。 |
| 4 | [`static int interfaceModifiers()`](/javareflect/javareflect_modifier_interfacemodifiers.htm) 返回一个 `int` 值，将可应用于接口的源语言修饰符组合在一起。 |
| 5 | [`static boolean isAbstract(int mod)`](/javareflect/javareflect_modifier_isabstract.htm) 如果整数参数包含 `abstract` 修饰符，则返回 `true`，否则返回 `false`。 |
| 6 | [`static boolean isFinal(int mod)`](/javareflect/javareflect_modifier_isfinal.htm) 如果整数参数包含 `final` 修饰符，则返回 `true`，否则返回 `false`。 |
| 7 | [`static boolean isInterface(int mod)`](/javareflect/javareflect_modifier_isinterface.htm) 如果整数参数包含 `interface` 修饰符，则返回 `true`，否则返回 `false`。 |
| 8 | [`static boolean isNative(int mod)`](/javareflect/javareflect_modifier_isnative.htm) 如果整数参数包含 `native` 修饰符，则返回 `true`，否则返回 `false`。 |
| 9 | [`static boolean isPrivate(int mod)`](/javareflect/javareflect_modifier_isprivate.htm) 如果整数参数包含 `private` 修饰符，则返回 `true`，否则返回 `false`。 |
| 10 | [`static boolean isProtected(int mod)`](/javareflect/javareflect_modifier_isprotected.htm) 如果整数参数包含 `protected` 修饰符，则返回 `true`，否则返回 `false`。 |
| 11 | [`static boolean isPublic(int mod)`](/javareflect/javareflect_modifier_ispublic.htm) 如果整数参数包含 `public` 修饰符，则返回 `true`，否则返回 `false`。 |
| 12 | [`static boolean isStatic(int mod)`](/javareflect/javareflect_modifier_isstatic.htm) 如果整数参数包含 `static` 修饰符，则返回 `true`，否则返回 `false`。 |
| 13 | [`static boolean isStrict(int mod)`](/javareflect/javareflect_modifier_isstrict.htm) 如果整数参数包含 `strictfp` 修饰符，则返回 `true`，否则返回 `false`。 |
| 14 | [`static boolean isSynchronized(int mod)`](/javareflect/javareflect_modifier_issynchronized.htm) 如果整数参数包含 `synchronized` 修饰符，则返回 `true`，否则返回 `false`。 |
| 15 | [`static boolean isTransient(int mod)`](/javareflect/javareflect_modifier_istransient.htm) 如果整数参数包含 `transient` 修饰符，则返回 `true`，否则返回 `false`。 |
| 16 | [`static boolean isVolatile(int mod)`](/javareflect/javareflect_modifier_isvolatile.htm) 如果整数参数包含 `volatile` 修饰符，则返回 `true`，否则返回 `false`。 |
| 17 | [`static int methodModifiers()`](/javareflect/javareflect_modifier_methodmodifiers.htm) 返回一个 `int` 值，将可应用于方法的源语言修饰符组合在一起。 |
| 18 | [`static String toString(int mod)`](/javareflect/javareflect_modifier_tostring.htm) 返回描述指定修饰符中的访问修饰符标志的字符串。 |

## 继承的方法

该类继承了以下类的方法 -
*   `java.lang.Object`

# java.lang.reflect - 代理类

## 介绍

`java.lang.reflect.Proxy` 类提供了用于创建动态代理类和实例的静态方法，它也是由这些方法创建的所有动态代理类的超类。

## 类声明

以下是 `java.lang.reflect.Proxy` 类的声明 -
```
public class Proxy
   extends Object
      implements Serializable
```

## 领域

以下是 `java.lang.reflect.Proxy` 类的字段 -
*   `protected InvocationHandler h` - 此代理实例的调用处理程序。

## 构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected Proxy(InvocationHandler h)` 从子类（通常是动态代理类）构造一个新的 `Proxy` 实例，并为其调用处理程序指定值。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`static InvocationHandler getInvocationHandler(Object proxy)`](/javareflect/javareflect_proxy_getinvocationhandler.htm) 返回指定代理实例的调用处理程序。 |
| 2 | [`static Class<?> getProxyClass(ClassLoader loader, Class<?>... interfaces)`](/javareflect/javareflect_proxy_getproxyclass.htm) 返回给定类加载器和接口数组的代理类的 `java.lang.Class` 对象。 |
| 3 | [`static boolean isProxyClass(Class<?> cl)`](/javareflect/javareflect_proxy_isproxyclass.htm) 当且仅当指定的类是使用 `getProxyClass` 方法或 `newProxyInstance` 方法动态生成为代理类时，才返回 `true`。 |
| 4 | [`static Object newProxyInstance(ClassLoader loader, Class<?>[] interfaces, InvocationHandler h)`](/javareflect/javareflect_proxy_newproxyinstance.htm) 返回指定接口的代理类实例，该接口将方法调用分派到指定的调用处理程序。 |

## 继承的方法

该类继承了以下类的方法 -
*   `java.lang.Object`

# java.lang.reflect - 接口

## 介绍

`java.lang.reflect` 接口包含用于获取有关类和对象的反射信息的接口。

## 接口概要

| 序号 | 接口及说明 |
| :--- | :--- |
| 1 | `AnnotatedElement` 表示当前在此 VM 中运行的程序的带注释的元素。 |
| 2 | `GenericArrayType` 表示一个数组类型，其组件类型可以是参数化类型，也可以是类型变量。 |
| 3 | `GenericDeclaration` 所有声明类型变量的实体的通用接口。 |
| 4 | `InvocationHandler` 是代理实例的调用处理程序实现的接口。 |
| 5 | `Member` 是一个接口，反映有关单个成员（字段或方法）或构造函数的标识信息。 |
| 6 | `ParameterizedType` 表示参数化类型，例如 `Collection<String>`。 |
| 7 | `Type` 是 Java 编程语言中所有类型的公共超级接口。 |
| 8 | `List<E>` 这是一个有序集合（也称为序列）。 |
| 9 | `TypeVariable<D extends GenericDeclaration>` 是各种类型变量的通用超级接口。 |
| 10 | `WildcardType` 表示通配符类型表达式，如 `?`、`? extends Number`，或 `? super Integer`。 |

# java.lang.reflect - 异常

## 介绍

`java.lang.reflect` 异常包含反射操作期间可能发生的异常。

## 例外情况总结

| 序号 | 异常情况及说明 |
| :--- | :--- |
| 1 | `InvocationTargetException` 是一个检查异常，它包装由调用的方法或构造函数引发的异常。 |
| 2 | `MalformedParameterizedTypeException` 当需要实例化的反射方法遇到语义错误的参数化类型时抛出。 |
| 3 | `UndeclaredThrowableException` 如果代理实例的调用处理程序的 `invoke` 方法抛出一个已检查异常（不可分配给 `RuntimeException` 或 `Error` 的 `Throwable`），且该异常不可分配给该方法的 `throws` 子句中声明的任何异常类型，则由代理实例上的方法调用引发。在代理实例上调用并分派到调用处理程序。 |

# java.lang.reflect - 错误

## 介绍

`java.lang.reflect` 错误包含反射操作期间可能发生的错误。

## 错误摘要

| 序号 | 错误及描述 |
| :--- | :--- |
| 1 | `GenericSignatureFormatError` 当需要解释类型、方法或构造函数的通用签名信息的反射方法遇到语法错误的签名属性时抛出。 |