# RxJava - 过滤运算符

以下是用于有选择地从 Observable 发出项目的运算符。

| 序号 | 运算符及描述 |
| --- | --- |
| 1 | **debounce**：仅当发生超时时才发出项目，而不发出其他项目。 |
| 2 | **distinct**：只发出独特的项目。 |
| 3 | **elementAt**：只发出 Observable 发出的第 n 个索引处的项目。 |
| 4 | **filter**：仅发出那些通过给定谓词函数的项目。 |
| 5 | **first**：发出第一个项目或通过给定标准的第一个项目。 |
| 6 | **ignoreElements**：不要从 Observable 发出任何项目，但标记完成。 |
| 7 | **last**：发出 Observable 中的最后一个元素。 |
| 8 | **sample**：以给定的时间间隔发出最新的项目。 |
| 9 | **skip**：跳过 Observable 中的前 n 个项目。 |
| 10 | **skipLast**：跳过 Observable 中的最后 n 个项目。 |
| 11 | **take**：从 Observable 中获取前 n 个项目。 |
| 12 | **takeLast**：从 Observable 中获取最后 n 个项目。 |

## 过滤运算符示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### ObservableTester.java

```java
import io.reactivex.Observable;
//Using take operator to filter an Observable
public class ObservableTester {
   public static void main(String[] args) {
      String[] letters = {"a", "b", "c", "d", "e", "f", "g"};
      final StringBuilder result = new StringBuilder();
      Observable<String> observable = Observable.fromArray(letters);
      observable
         .take(2)
         .subscribe( letter -> result.append(letter));
      System.out.println(result);
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示：

```
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行`ObservableTester`：

```
C:\RxJava>java ObservableTester
```

它应该产生以下输出：

```
ab
```