# RxJava-AsyncSubject

* * *

AsyncSubject 向观察者发出唯一的最后一个值，后跟完成事件或收到的错误。

## 类别声明

**以下是io.reactivex.subjects.AsyncSubject<T>**类的声明-

```
public final class  AsyncSubject<T>
extends Subject<T>

```

## 异步主题示例

使用您选择的任何编辑器（例如 C:\> RxJava）创建以下 Java 程序。

### ObservableTester.java

```
import io.reactivex.subjects. AsyncSubject;
public class ObservableTester  {
   public static void main(String[] args) {   
      final StringBuilder result1 = new StringBuilder();
      final StringBuilder result2 = new StringBuilder();         

      AsyncSubject<String> subject =  AsyncSubject.create(); 
      subject.subscribe(value -> result1.append(value) ); 
      subject.onNext("a"); 
      subject.onNext("b"); 
      subject.onNext("c"); 
      subject.subscribe(value -> result2.append(value)); 
      subject.onNext("d"); 
      subject.onComplete();

      //Output will be d being the last item emitted
      System.out.println(result1);
      //Output will be d being the last item emitted     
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
d
d

```