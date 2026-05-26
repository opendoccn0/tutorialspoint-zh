# Java.io.SerializedPermission 类

## 介绍

`Java.io.SerializedPermission`类用于可序列化权限。`SerializedPermission`包含名称（也称为“目标名称”），但不包含操作列表；您要么拥有指定权限，要么没有。目标名称是可序列化权限的名称。

## 类声明

以下是`Java.io.SerializedPermission`类的声明：

```java
public final class SerializablePermission
   extends BasicPermission
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `SerializedPermission(String name)` 这将创建一个具有指定名称的新`SerializedPermission`。 |
| 2 | `SerializedPermission(String name, String actions)` 这将创建一个具有指定名称的新`SerializedPermission`对象。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.io.BasicPermission`
*   `java.io.Permission`
*   `java.lang.Object`