# java.lang.reflect - 字段类

## 介绍

`java.lang.reflect.Field`类提供有关类或接口的单个字段的信息和动态访问。反射字段可以是类（静态）字段或实例字段。`Field`允许在`get`或`set`访问操作期间发生扩大转换，但如果发生缩小转换，则会抛出`IllegalArgumentException`。

## 类声明

以下是`java.lang.reflect.Field`类的声明-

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
| 23 | [`void setChar(Object obj, char c)`](/javareflect/javareflect_field_setchar.htm) 将指定对象上的字段值设置为`char`。 |
| 24 | [`void setDouble(Object obj, double d)`](/javareflect/javareflect_field_setdouble.htm) 将指定对象上的字段值设置为`double`。 |
| 25 | [`void setFloat(Object obj, float f)`](/javareflect/javareflect_field_setfloat.htm) 将字段的值设置为指定对象上的`float`。 |
| 26 | [`void setInt(Object obj, int i)`](/javareflect/javareflect_field_setint.htm) 将指定对象上的字段值设置为`int`。 |
| 27 | [`void setLong(Object obj, long l)`](/javareflect/javareflect_field_setlong.htm) 将指定对象上的字段值设置为`long`。 |
| 28 | [`void setShort(Object obj, short s)`](/javareflect/javareflect_field_setshort.htm) 将指定对象上的字段值设置为`short`。 |
| 29 | [`String toGenericString()`](/javareflect/javareflect_field_togenericstring.htm) 返回描述此字段的字符串，包括其通用类型。 |
| 30 | [`String toString()`](/javareflect/javareflect_field_tostring.htm) 返回描述该字段的字符串。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.reflect.AccessibleObject`
*   `java.lang.Object`