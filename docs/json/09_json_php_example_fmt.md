# JSON 与 PHP

本章介绍如何使用 PHP 编程语言对 JSON 对象进行编码和解码。让我们从准备环境开始使用 PHP for JSON 进行编程。

## 环境

从 PHP 5.2.0 开始，JSON 扩展默认捆绑并编译到 PHP 中。

## JSON 函数

| 功能 | 图书馆 |
| --- | --- |
| `json_encode` | 返回值的 JSON 表示形式。 |
| `json_decode` | 解码 JSON 字符串。 |
| `json_last_error` | 返回最后发生的错误。 |

## 在 PHP 中编码 JSON (`json_encode`)

PHP `json_encode()` 函数用于在 PHP 中对 JSON 进行编码。该函数在成功时返回值的 JSON 表示形式，在失败时返回 `FALSE` 值。

### 句法

```
string json_encode ( $value [, $options = 0 ] )
```

### 参数

*   `value` - 正在编码的值。此函数仅适用于 UTF-8 编码的数据。
*   `options` - 此可选值是由 `JSON_HEX_QUOT`、`JSON_HEX_TAG`、`JSON_HEX_AMP`、`JSON_HEX_APOS`、`JSON_NUMERIC_CHECK`、`JSON_PRETTY_PRINT`、`JSON_UNESCAPED_SLASHES`、`JSON_FORCE_OBJECT` 组成的位掩码。

### 例子

以下示例展示了如何使用 PHP 将数组转换为 JSON -

```
<?php
   $arr = array('a' => 1, 'b' => 2, 'c' => 3, 'd' => 4, 'e' => 5);
   echo json_encode($arr);
?>
```

执行时，这将产生以下结果 -

```
{"a":1,"b":2,"c":3,"d":4,"e":5}
```

以下示例显示了如何将 PHP 对象转换为 JSON -

```
<?php
   class Emp {
      public $name = "";
      public $hobbies  = "";
      public $birthdate = "";
   }

   $e = new Emp();
   $e->name = "sachin";
   $e->hobbies  = "sports";
   $e->birthdate = date('m/d/Y h:i:s a', "8/5/1974 12:20:03 p");
   $e->birthdate = date('m/d/Y h:i:s a', strtotime("8/5/1974 12:20:03"));

   echo json_encode($e);
?>
```

执行时，这将产生以下结果 -

```
{"name":"sachin","hobbies":"sports","birthdate":"08\/05\/1974 12:20:03 pm"}
```

## 在 PHP 中解码 JSON (`json_decode`)

PHP `json_decode()` 函数用于在 PHP 中解码 JSON。此函数返回从 json 解码为适当的 PHP 类型的值。

### 句法

```
mixed json_decode ($json [,$assoc = false [, $depth = 512 [, $options = 0 ]]])
```

### 参数

*   `json_string` - 它是一个编码字符串，必须是 UTF-8 编码数据。
*   `assoc` - 这是一个布尔类型参数，当设置为 `TRUE` 时，返回的对象将被转换为关联数组。
*   `深度` - 它是一个整数类型参数，指定递归深度。
*   `options` - 它是 JSON 解码的整数类型位掩码，支持 `JSON_BIGINT_AS_STRING`。

### 例子

以下示例显示了如何使用 PHP 来解码 JSON 对象 -

```
<?php
   $json = '{"a":1,"b":2,"c":3,"d":4,"e":5}';

   var_dump(json_decode($json));
   var_dump(json_decode($json, true));
?>
```

执行时，它将产生以下结果 -

```
object(stdClass)#1 (5) {
   ["a"] => int(1)
   ["b"] => int(2)
   ["c"] => int(3)
   ["d"] => int(4)
   ["e"] => int(5)
}

array(5) {
   ["a"] => int(1)
   ["b"] => int(2)
   ["c"] => int(3)
   ["d"] => int(4)
   ["e"] => int(5)
}
```