# RxJava - 窗口化

* * *

窗口运算符的工作方式与缓冲区运算符类似，但它允许将 `Observable` 发出的项目收集到另一个 observable（而不是集合）中，并发出这些 `Observable`（而不是集合）。在下面的示例中，我们创建了一个 `Observable` 来发出 9 个项目，并使用窗口运算符，3 个 `Observable` 将一起发出。

## 窗口化示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### `ObservableTester.java`

```java
import io.reactivex.Observable;
import io.reactivex.Observer;
import io.reactivex.disposables.Disposable;
import io.reactivex.schedulers.Schedulers;

import java.util.concurrent.TimeUnit;

public class ObservableTester {
   public static void main(String[] args) throws InterruptedException {
      Observable<Integer> observable = Observable.just(1, 2, 3, 4,
         5, 6, 7, 8, 9);

      observable.subscribeOn(Schedulers.io())
         .delay(2, TimeUnit.SECONDS, Schedulers.io())
         .window(3)
         .subscribe(new Observer<Observable<Integer>>() {
            @Override
            public void onSubscribe(Disposable d) {
               System.out.println("Subscribed");
            }
            @Override
            public void onNext(Observable<Integer> integers) {
               System.out.println("onNext: ");
               integers.subscribe(value -> System.out.println(value));
            }
            @Override
            public void onError(Throwable e) {
               System.out.println("Error");
            }

            @Override
            public void onComplete() {
               System.out.println("Done! ");
            }
         });
      Thread.sleep(3000);
   }
}
```

### 验证结果

使用 `javac` 编译器编译该类，如下所示 -

```
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行 `ObservableTester` -

```
C:\RxJava>java ObservableTester
```

它应该产生以下输出 -

```
Subscribed
onNext:
1
2
3
onNext:
4
5
6
onNext:
7
8
9
Done!
```