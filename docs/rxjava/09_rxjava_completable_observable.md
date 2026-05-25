# RxJava - 完整的可观察的

* * *

Completable 类代表延迟响应。Completable observable 可以指示成功完成或错误。

## 类别声明

**以下是io.reactivex.Completable**类的声明-

```
public abstract class Completable
extends Object
implements CompletableSource

```

## 协议

以下是 Completable Observable 运行的顺序协议 -

```
onSubscribe (onError | onComplete)?

```

## 可完成的例子

使用您选择的任何编辑器（例如 C:\> RxJava）创建以下 Java 程序。

### ObservableTester.java

```
import java.util.concurrent.TimeUnit;

import io.reactivex.Completable;
import io.reactivex.disposables.Disposable;
import io.reactivex.observers.DisposableCompletableObserver;
import io.reactivex.schedulers.Schedulers;

public class ObservableTester {
   public static void main(String[] args) throws InterruptedException {

      //Create an observer
      Disposable disposable = Completable.complete()
         .delay(2, TimeUnit.SECONDS, Schedulers.io())
         .subscribeWith(new DisposableCompletableObserver() {
         @Override
         public void onError(Throwable e) { 
            e.printStackTrace();
         }
         @Override
         public void onStart() {
            System.out.println("Started!");
         }
         @Override
         public void onComplete() {
            System.out.println("Done!");
         }
      }); 
      Thread.sleep(3000);
      //start observing
      disposable.dispose();
   }
}

```

### 验证结果

**使用javac**编译器编译该类，如下所示 -

```
C:\RxJava>javac ObservableTester.java

```

现在按如下方式运行 ObservableTester -

```
C:\RxJava>java ObservableTester

```

它应该产生以下输出 -

```
Started!
Done!

```