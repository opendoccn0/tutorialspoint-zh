# Jackson - 树模型

* * *

树模型准备 JSON 文档的内存中树表示。ObjectMapper 构建 JsonNode 节点树。这是最灵活的方法。它类似于 XML 的 DOM 解析器。

## 从 JSON 创建树

ObjectMapper 在读取 JSON 后提供指向树的根节点的指针。根节点可以用来遍历完整的树。考虑以下代码片段来获取所提供的 JSON 字符串的根节点。

```
//Create an ObjectMapper instance
ObjectMapper mapper = new ObjectMapper();	
String jsonString = "{\"name\":\"Mahesh Kumar\", \"age\":21,\"verified\":false,\"marks\": [100,90,85]}";
//create tree from JSON
JsonNode rootNode = mapper.readTree(jsonString);

```

## 遍历树模型

遍历树时使用到根节点的相对路径获取每个节点并处理数据。考虑以下代码片段，该代码片段遍历提供根节点的树。

```
JsonNode nameNode = rootNode.path("name");
System.out.println("Name: "+ nameNode.textValue());

JsonNode marksNode = rootNode.path("marks");
Iterator<JsonNode> iterator = marksNode.elements();

```

## 例子

**在C:\>Jackson_WORKSPACE**中创建一个名为 JacksonTester 的 java 类文件。

*文件：JacksonTester.java*

```
导入java.io.IOException；
导入 java.util.Iterator;

导入 com.fasterxml.jackson.core.JsonParseException；
导入 com.fasterxml.jackson.databind.JsonMappingException；
导入 com.fasterxml.jackson.databind.JsonNode;
导入 com.fasterxml.jackson.databind.ObjectMapper;

公共类 JacksonTester {
   公共静态无效主（字符串参数[]）{

      尝试 {
         ObjectMapper 映射器 = new ObjectMapper();
         String jsonString = "{\"姓名\":\"Mahesh Kumar\",\"年龄\":21,\"已验证\":false,\"分数\":[100,90,85]}";
         JsonNode rootNode = mapper.readTree(jsonString);

         JsonNode nameNode = rootNode.path("name");
         System.out.println("名称："+ nameNode.textValue());

         JsonNode AgeNode = rootNode.path("age");
         System.out.println("年龄：" +ageNode.intValue());

         JsonNode verifyNode = rootNode.path("已验证");
         System.out.println("已验证：" + (verifiedNode.booleanValue() ? "是":"否"));

         JsonNodemarksNode = rootNode.path("marks");
         Iterator<JsonNode> iterator =marksNode.elements();
         System.out.print("标记：[ ");

         while (iterator.hasNext()) {
            JsonNode 标记 = iterator.next();
            System.out.print(marks.intValue() + " ");
         }

         System.out.println("]");
      }
      catch (JsonParseException e) { e.printStackTrace(); }
      catch (JsonMappingException e) { e.printStackTrace(); }
      catch (IOException e) { e.printStackTrace(); }
   }
}

```

**验证结果**

**使用javac**编译器编译类，如下所示：

```
C:\Jackson_WORKSPACE>javac JacksonTester.java

```

现在运行 jacksonTester 查看结果：

```
C:\Jackson_WORKSPACE>java JacksonTester

```

验证输出

```
Name: Mahesh Kumar
Age: 21
Verified: No
Marks: [ 100 90 85 ]

```

[树到 JSON](/jackson/jackson_tree_to_json.htm)

[树到 Java 对象](/jackson/jackson_tree_to_object.htm)