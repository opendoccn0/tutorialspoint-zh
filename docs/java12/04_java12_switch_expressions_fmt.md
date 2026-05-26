# Java 12 - 开关表达式

Java 12 向 `Switch` 语句引入了表达式，并将其作为预览功能发布。以下是使用表达式的新开关时引入的更改 -

*   没有失败。
*   无需使用 `break` 语句来防止失败。
*   单个案例可以有多个常量标签。
*   `default` 情况现在是强制性的。

考虑以下示例 -

*`ApiTester.java`*

```java
public class APITester {

    public static void main(String[] args) {
        System.out.println("Old Switch");
        System.out.println(getDayTypeOldStyle("Monday"));
        System.out.println(getDayTypeOldStyle("Saturday"));
        System.out.println(getDayTypeOldStyle(""));

        System.out.println("New Switch");
        System.out.println(getDayType("Monday"));
        System.out.println(getDayType("Saturday"));
        System.out.println(getDayType(""));
    }

    public static String getDayType(String day) {

        String result = switch (day) {
            case "Monday", "Tuesday", "Wednesday","Thursday", "Friday" -> "Weekday";
            case "Saturday", "Sunday" -> "Weekend";
            default -> {
                break "Invalid day.";
            }
        };
        return result;
    }

    public static String getDayTypeOldStyle(String day) {
        String result = null;

        switch (day) {
            case "Monday":
            case "Tuesday":
            case "Wednesday":
            case "Thursday":
            case "Friday":
                result = "Weekday";
                break;
            case "Saturday":
            case "Sunday":
                result = "Weekend";
                break;
            default:
                result =  "Invalid day.";
        }

        return result;
    }
}
```

## 编译并运行程序

```bash
$javac -Xlint:preview --enable-preview -source 12 APITester.java

$java --enable-preview APITester
```

## 输出

```
Old Switch
Weekday
Weekend
Invalid day.
New Switch
Weekday
Weekend
Invalid day.
```