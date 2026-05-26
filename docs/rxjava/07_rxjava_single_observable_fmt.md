# RxJava - 单个可观察的

Single 类表示单值响应。单个可观察对象只能发出单个成功值或错误。它不会发出 `onComplete` 事件。

## 类别声明

以下是`io.reactivex.Single<T>`类的声明：

```java
public abstract class Single<T>
   extends Object
      implements SingleSource<T>
```

## 协议

以下是 Single Observable 运行的顺序协议：

```
onSubscribe (onSuccess | onError)?
```

## 单个示例

使用您选择的任何编辑器（例如 `C:\> RxJava`）创建以下 Java 程序。

### `ObservableTester.java`

```java
import java.util.concurrent.TimeUnit;

import io.reactivex.Single;
import io.reactivex.disposables.Disposable;
import io.reactivex.observers.DisposableSingleObserver;
import io.reactivex.schedulers.Schedulers;

public class ObservableTester  {
   public static void main(String[] args)  throws InterruptedException {
      //Create the observable
      Single<String> testSingle = Single.just("Hello World");

      //Create an observer
      Disposable disposable = testSingle
         .delay(2, TimeUnit.SECONDS, Schedulers.io())
         .subscribeWith(
         new DisposableSingleObserver<String>() {

         @Override
         public void onError(Throwable e) { 
            e.printStackTrace();
         }

         @Override
         public void onSuccess(String value) {
            System.out.println(value);
         }
      }); 
      Thread.sleep(3000);
      //start observing
      disposable.dispose();
   }
}
```

## 验证结果

使用`javac`编译器编译该类，如下所示：

```shell
C:\RxJava>javac ObservableTester.java
```

现在按如下方式运行 `ObservableTester`：

```shell
C:\RxJava>java ObservableTester
```

它应该产生以下输出：

```
Hello World
```