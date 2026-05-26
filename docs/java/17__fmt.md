# Java.io.FilePermission 类

## 介绍

`Java.io.FilePermission`类表示对文件或目录的访问。它由一个路径名和一组对该路径名有效的操作组成。以下是有关`FilePermission`的要点 -

*   要授予的操作以包含一个或多个逗号分隔关键字列表的字符串形式传递给构造函数。可能的关键字是`read`、`write`、`execute`和`delete`。
*   代码始终可以从文件所在的同一目录（或该目录的子目录）中读取文件；这样做不需要明确的许可。

## 类声明

以下是`Java.io.FilePermission`类的声明-

```
public final class FilePermission
   extends Permission
      implements Serializable
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `FilePermission(String path, String actions)` 这将创建一个具有指定操作的新`FilePermission`对象。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`boolean equals(Object obj)`](/java/io/filepermission_equals.htm) 此方法检查两个`FilePermission`对象是否相等。 |
| 2 | [`String getActions()`](/java/io/filepermission_getactions.htm) 此方法返回操作的“规范字符串表示形式”。 |
| 3 | [`int hashCode()`](/java/io/filepermission_hashcode.htm) 此方法返回该对象的哈希码值。 |
| 4 | [`boolean implies(Permission p)`](/java/io/filepermission_implies.htm) 此方法检查此`FilePermission`对象是否“隐含”指定的权限。 |
| 5 | [`PermissionCollection newPermissionCollection()`](/java/io/filepermission_newpermissioncollection.htm) 此方法返回一个新的`PermissionCollection`对象，用于存储`FilePermission`对象。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.Permission`
*   `Java.io.Object`