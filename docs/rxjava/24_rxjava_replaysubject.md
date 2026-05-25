# RxJava-ReplaySubject

* * *

ReplaySubject 向当前和晚期观察者重播事件/项目。

## 类别声明

**以下是io.reactivex.subjects.ReplaySubject<T>**类的声明-

```
public final class ReplaySubject<T>
extends Subject<T>

```

## 重播主题示例

使用您选择的任何编辑器（例如 C:\> RxJava）创建以下 Java 程序。

### ObservableTester.java

```
import io.reactivex.subjects.ReplaySubject;
public class ObservableTester  {
   public static void main(String[] args) {   
      final StringBuilder result1 = new StringBuilder();
      final StringBuilder result2 = new StringBuilder();         

      ReplaySubject<String> subject = ReplaySubject.create(); 
      subject.subscribe(value -> result1.append(value) ); 
      subject.onNext("a"); 
      subject.onNext("b"); 
      subject.onNext("c"); 
      subject.subscribe(value -> result2.append(value)); 
      subject.onNext("d"); 
      subject.onComplete();

      //Output will be abcd
      System.out.println(result1);
      //Output will be abcd being ReplaySubject
      //as ReplaySubject emits all the items
      System.out.println(result2);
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
abcd
abcd

```