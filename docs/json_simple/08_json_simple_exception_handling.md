# JSON.simple - 异常处理

* * *

如果 JSON 无效，JSONParser.parse() 会抛出 ParseException。以下示例展示了如何处理 ParseException。

## 例子

```
import org.json.simple.parser.JSONParser;
import org.json.simple.parser.ParseException;

class JsonDemo {
   public static void main(String[] args) {
      JSONParser parser = new JSONParser();
      String text = "[[null, 123.45, \"a\tb c\"]}, true";

      try{
         Object obj = parser.parse(text);         
         System.out.println(obj);
      }catch(ParseException pe) {
         System.out.println("position: " + pe.getPosition());
         System.out.println(pe);
      }
   }
}

```

## 输出

```
position: 24
Unexpected token RIGHT BRACE(}) at position 24.

```