# org.json - Cookie

* * *

Cookie 类提供静态方法将 Web 浏览器的 cookie 文本转换为 JSONObject，反之亦然。

示例中涵盖了以下方法。

*   **toJSONObject(String)** - 将 cookie 文本转换为 JSONObject 对象。

*   **toString(JSONObject)** - 将 JSONObject 转换为 cookie 文本。

## 例子

```
import org.json.Cookie;
import org.json.JSONObject;

public class JSONDemo {
   public static void main(String[] args) {
      String cookie = "username = Mark Den; expires = Thu, 15 Jun 2020 12:00:00 UTC; path = /";

      //Case 1: Converts Cookie String to JSONObject
      JSONObject jsonObject = Cookie.toJSONObject(cookie);
      System.out.println(jsonObject);

      //Case 2: Converts JSONObject to Cookie String
      System.out.println(Cookie.toString(jsonObject));        
   }
}

```

## 输出

```
{"path":"/","expires":"Thu, 15 Jun 2020 12:00:00 UTC","name":"username","value":"Mark Den"}
username=Mark Den;expires=Thu, 15 Jun 2020 12:00:00 UTC;path=/

```