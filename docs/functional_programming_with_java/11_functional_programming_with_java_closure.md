# Java 函数式编程 - 闭包

* * *

闭包是一个函数，它是函数及其周围状态的组合。闭包函数通常可以访问外部函数的作用域。在下面给出的示例中，我们创建了一个函数 getWeekDay(String[] days)，它返回一个可以返回相当于工作日的文本的函数。这里 getWeekDay() 是一个闭包，它返回一个围绕调用函数范围的函数。

以下示例显示了闭包的工作原理。

```
import java.util.function.Function;

public class FunctionTester {
   public static void main(String[] args) {
      String[] weekDays = {"Monday", "Tuesday", "Wednesday", "Thursday",
         "Friday", "Saturday", "Sunday" };
      Function<Integer, String> getIndianWeekDay = getWeekDay(weekDays);
      System.out.println(getIndianWeekDay.apply(6));      
   }

   public static Function<Integer, String> getWeekDay(String[] weekDays){
      return index -> index >= 0 ? weekDays[index % 7] : null;
   }
}

```

### 输出

```
Sunday

```