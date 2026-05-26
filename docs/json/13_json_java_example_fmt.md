# JSON 与 Java

本章介绍如何使用 Java 编程语言对 JSON 对象进行编码和解码。让我们从准备环境开始使用 Java for JSON 进行编程。

## 环境

在开始使用 Java 编码和解码 JSON 之前，您需要安装任何可用的 JSON 模块。在本教程中，我们下载并安装了[JSON.simple](https://code.google.com/p/json-simple/)，并将`json-simple-1.1.1.jar`文件的位置添加到环境变量`CLASSPATH`中。

## JSON 和 Java 实体之间的映射

`JSON.simple`在解码或解析时将实体从左侧映射到右侧，在编码时将实体从右侧映射到左侧。

| JSON | Java |
| :--- | :--- |
| string | `java.lang.String` |
| number | `java.lang.Number` |
| true\|false | `java.lang.Boolean` |
| null | `null` |
| array | `java.util.List` |
| object | `java.util.Map` |

解码时，`java.util.List`的默认具体类是`org.json.simple.JSONArray`，`java.util.Map`的默认具体类是`org.json.simple.JSONObject`。

## 用 Java 编码 JSON

以下是使用 Java `JSONObject`编码 JSON 对象的简单示例，Java `JSONObject`是`java.util.HashMap`的子类。不提供订购。如果需要严格的元素排序，请使用`JSONValue.toJSONString(map)`方法和有序映射实现，例如`java.util.LinkedHashMap`。

```java
import org.json.simple.JSONObject;

class JsonEncodeDemo {

   public static void main(String[] args) {
      JSONObject obj = new JSONObject();

      obj.put("name", "foo");
      obj.put("num", new Integer(100));
      obj.put("balance", new Double(1000.21));
      obj.put("is_vip", new Boolean(true));

      System.out.print(obj);
   }
}
```

编译并执行上述程序时，将生成以下结果 -

```json
{"balance": 1000.21, "num":100, "is_vip":true, "name":"foo"}
```

以下是另一个示例，显示使用 Java `JSONObject`进行 JSON 对象流式传输 -

```java
import org.json.simple.JSONObject;

class JsonEncodeDemo {

   public static void main(String[] args) {

      JSONObject obj = new JSONObject();

      obj.put("name","foo");
      obj.put("num",new Integer(100));
      obj.put("balance",new Double(1000.21));
      obj.put("is_vip",new Boolean(true));

      StringWriter out = new StringWriter();
      obj.writeJSONString(out);

      String jsonText = out.toString();
      System.out.print(jsonText);
   }
}
```

编译并执行上述程序时，会生成以下结果 -

```json
{"balance": 1000.21, "num":100, "is_vip":true, "name":"foo"}
```

## 用 Java 解码 JSON

以下示例使用`JSONObject`和`JSONArray`，其中`JSONObject`是`java.util.Map`，`JSONArray`是`java.util.List`，因此您可以使用`Map`或`List`的标准操作来访问它们。

```java
import org.json.simple.JSONObject;
import org.json.simple.JSONArray;
import org.json.simple.parser.ParseException;
import org.json.simple.parser.JSONParser;

class JsonDecodeDemo {

   public static void main(String[] args) {

      JSONParser parser = new JSONParser();
      String s = "[0,{\"1\":{\"2\":{\"3\":{\"4\":[5,{\"6\":7}]}}}}]";

      try{
         Object obj = parser.parse(s);
         JSONArray array = (JSONArray)obj;

         System.out.println("The 2nd element of array");
         System.out.println(array.get(1));
         System.out.println();

         JSONObject obj2 = (JSONObject)array.get(1);
         System.out.println("Field \"1\"");
         System.out.println(obj2.get("1"));    

         s = "{}";
         obj = parser.parse(s);
         System.out.println(obj);

         s = "[5,]";
         obj = parser.parse(s);
         System.out.println(obj);

         s = "[5,,2]";
         obj = parser.parse(s);
         System.out.println(obj);
      }catch(ParseException pe) {

         System.out.println("position: " + pe.getPosition());
         System.out.println(pe);
      }
   }
}
```

编译并执行上述程序时，将生成以下结果 -

```text
The 2nd element of array
{"1":{"2":{"3":{"4":[5,{"6":7}]}}}}

Field "1"
{"2":{"3":{"4":[5,{"6":7}]}}}
{}
[5]
[5,2]
```