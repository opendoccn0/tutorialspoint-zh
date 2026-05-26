# RxJava - 组合运算符

以下是用于从多个 Observable 创建单个 Observable 的运算符。

| 序号 | 运算符及描述 |
| :--- | :--- |
| 1 | **和/然后/当**：使用模式和计划中介组合项目集。 |
| 2 | **结合最新**：通过指定的函数组合每个 Observable 发出的最新项并发出结果项。 |
| 3 | **加入**：如果在第二个 Observable 发出的项目的时间范围内发出，则合并两个 Observable 发出的项目。 |
| 4 | **合并**：组合 Observables 发出的项目。 |
| 5 | **从...开始**：在开始从源 Observable 发出项目之前发出指定的项目序列。 |
| 6 | **转变**：发出 Observables 发出的最新项目。 |
| 7 | **压缩**：根据功能组合 Observables 的项目并发出结果项目。 |

## 组合运算符示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### ObservableTester.java

```java
import io.reactivex.Observable;
//Using combineLatest operator to combine Observables
public class ObservableTester {
   public static void main(String[] args) {    
      Integer[] numbers = { 1, 2, 3, 4, 5, 6};
      String[] letters = {"a", "b", "c", "d", "e", "f", "g"};
      final StringBuilder result = new StringBuilder();
      Observable<String> observable1 = Observable.fromArray(letters);
      Observable<Integer> observable2 = Observable.fromArray(numbers);
      Observable.combineLatest(observable1, observable2, (a,b) -> a + b)
         .subscribe( letter -> result.append(letter));
      System.out.println(result);
   }
}
```

### 验证结果

使用 `javac` 编译器编译该类，如下所示 -

```shell
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行 `ObservableTester` -

```shell
C:\RxJava>java ObservableTester
```

它应该产生以下输出 -

```text
g1g2g3g4g5g6
```