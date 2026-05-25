# C++ 库 - 类型信息

## 介绍

它在头文件中定义，与操作符`typeid`和`dynamic_cast`相关。

## 声明

以下是 `std::type_info` 的声明。

```cpp
class type_info;
```

### C++11

```cpp
class type_info;
```

### 类型

| 先生。 | 类型和描述 |
| --- | --- |
| 1 | [`类型信息`](/cpp_standard_library/cpp_type_info.htm) 它包含类型信息。 |
| 2 | [`坏演员`](/cpp_standard_library/cpp_bad_cast.htm) 它会在动态转换失败时引发异常。 |
| 3 | [`坏类型ID`](/cpp_standard_library/cpp_bad_typeid.htm) 它在 null 点的 `typeid` 上引发异常。 |