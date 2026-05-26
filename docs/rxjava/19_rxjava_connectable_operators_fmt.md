# RxJava - 可连接运算符

以下是对订阅有更精确控制的运算符。

| 序号 | 运算符及描述 |
|---|---|
| 1 | **连接**指示可连接的 `Observable` 向其订阅者发出项目。 |
| 2 | **发布**将 `Observable` 转换为可连接的 `Observable`。 |
| 3 | **参考计数**将可连接的 `Observable` 转换为普通的 `Observable`。 |
| 4 | **重播**确保每个订阅者都能看到相同的发射项目序列，即使在 `Observable` 已经开始发射项目并且订阅者稍后订阅之后也是如此。 |

## 可连接操作器示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### `ObservableTester.java`

```java
import io.reactivex.Observable;
import io.reactivex.observables.ConnectableObservable;
//Using connect operator on a ConnectableObservable
public class ObservableTester {
   public static void main(String[] args) {
      String[] letters = {"a", "b", "c", "d", "e", "f", "g"};
      final StringBuilder result = new StringBuilder();
      ConnectableObservable<String> connectable = Observable.fromArray(letters).publish();      
      connectable.subscribe(letter -> result.append(letter));
      System.out.println(result.length());
      connectable.connect();
      System.out.println(result.length());
      System.out.println(result);
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示：

```
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行 `ObservableTester`：

```
C:\RxJava>java ObservableTester
```

它应该产生以下输出：

```
abcdefg
```