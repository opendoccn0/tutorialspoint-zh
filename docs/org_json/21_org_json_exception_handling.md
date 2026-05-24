# Org.Json - JSON异常处理

* * *

如果 JSON 无效，org.json 的实用程序类会抛出 JSONException。以下示例展示了如何处理 JSONException。

## 例子

```
import org.json.JSONException;
import org.json.XML;

public class JSONDemo {
   public static void main(String[] args) {
      try {
         //XML tag name should not have space.
         String xmlText = "<Other Details>null</Other Details>";
         System.out.println(xmlText);

         //Convert an XML to JSONObject
         System.out.println(XML.toJSONObject(xmlText));
      } 
      catch(JSONException e){   
         System.out.println(e.getMessage());
      }
   }
}

```

## 输出

```
<Other Details>null</Other Details>
Misshaped close tag at 34 [character 35 line 1]

```