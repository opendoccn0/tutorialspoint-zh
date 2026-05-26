# RxJava - 数学运算符

以下是对 Observable 发出的整个项目进行操作的运算符。

| 序号 | 运算符及描述 |
| :--- | :--- |
| 1 | `平均`评估所有项目的平均值并发出结果。 |
| 2 | `concat`不交错地从多个 Observable 发出所有项目。 |
| 3 | `count`计算所有项目并发出结果。 |
| 4 | `max`评估所有项目中的最大值并发出结果。 |
| 5 | `min`评估所有项目中的最小值项目并发出结果。 |
| 6 | `reduce`对每个项目应用一个函数并返回结果。 |
| 7 | `sum`评估所有项目的总和并发出结果。 |

## 数学运算符示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### ObservableTester.java

```java
import io.reactivex.Observable;
//Using concat operator to operate on multiple Observables
public class ObservableTester  {
   public static void main(String[] args)  throws InterruptedException {    
      Integer[] numbers = { 1, 2, 3, 4, 5, 6};
      String[] letters = {"a", "b", "c", "d", "e", "f", "g"};
      final StringBuilder result = new StringBuilder();
      Observable<String> observable1 = Observable.fromArray(letters);
      Observable<Integer> observable2 = Observable.fromArray(numbers);
      Observable.concat(observable1, observable2)
         .subscribe( letter -> result.append(letter));
      System.out.println(result);
   }
}
```

### 验证结果

使用 `javac` 编译器编译该类，如下所示：

```
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行 `ObservableTester`：

```
C:\RxJava>java ObservableTester
```

它应该产生以下输出：

```
abcdefg123456
```