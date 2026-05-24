# PHP - 简单的 XML

* * *

## 简单的 XML 解析器

简单的 XML 解析器用于解析名称、属性和文本内容。

简单的 XML 函数如下所示 -

## simplexml_load_file()

该函数接受文件路径作为第一个参数，并且它是强制性的。

```
simplexml_load_file(($fileName,$class,$options,$ns,$is_prefix)

```

## simplexml_load_string()

该函数接受字符串而不是文件引用。

```
simplexml_load_string($XMLData,$class,$options,$ns,$is_prefix)

```

## simplexml_import_dom()

该函数接受 DOM 格式的 XML 内容并将其转换为简单的 XML。

```
simplexml_load_string($DOMNode,$class)

```

以下示例显示如何解析 xml 数据文件。

```
<?php
   $data = "<?xml version = '1.0' encoding = 'UTF-8'?>

   <note>
      <Course>Android</Course>
      <Subject>Android</Subject>
      <Company>TutorialsPoint</Company>
      <Price>$10</Price>
   </note>";

   $xml = simplexml_load_string($data) or die("Error: Cannot create object");
?>
<html>

   <head>
      <body>

         <?php
            print_r($xml);
         ?>

      </body>
   </head>

</html>

```

它将产生以下结果 -

```
SimpleXMLElement Object ( [Course] => Android [Subject] => Android [Company] => TutorialsPoint [Price] => $10 )

```

我们还可以调用 xml 数据文件，如下所示，它会产生与上面所示相同的结果 -

```
<?php
   $xml = simplexml_load_file("data") or die("Error: Cannot create object");
   print_r($xml);
?>

```