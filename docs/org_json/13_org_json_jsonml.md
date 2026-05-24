# org.json - JSONML

* * *

JSONML 类提供静态方法将 XML 文本转换为 JSONArray，反之亦然。

示例中涵盖了以下方法。

*   **toJSONArray(String)** - 将 XML 转换为 JSONArray 对象。

*   **toJSONObject(String)** - 将 XML 转换为 JSONObject 对象。

*   **toString(JSONArray)** - 从 JSONArray 对象给出 XML。

*   **toString(JSONObject)** - 从 JSONObject 对象给出 XML。

## 例子

```
import org.json.JSONArray;
import org.json.JSONML;
import org.json.JSONObject;

public class JSONDemo {
   public static void main(String[] args) {
      JSONArray list = new JSONArray();
      list.put("name");
      list.put("Robert");     

      System.out.println("XML from a JSONArray: ");
      String xml = JSONML.toString(list);
      System.out.println(xml);

      System.out.println("JSONArray from a XML: ");
      list = JSONML.toJSONArray(xml);
      System.out.println(list);

      System.out.println("JSONObject from a XML: ");
      JSONObject object = JSONML.toJSONObject(xml);
      System.out.println(object);

      System.out.println("XML from a JSONObject: ");
      xml = JSONML.toString(object);
      System.out.println(xml);
   }
}

```

## 输出

```
XML from a JSONArray: 
<name>Robert</name>
JSONArray from a XML: 
["name","Robert"]
JSONObject from a XML: 
{"childNodes":["Robert"],"tagName":"name"}
XML from a JSONObject: 
<name>Robert</name>

```