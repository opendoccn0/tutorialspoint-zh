# Guava - 对象类

`Objects` 类提供了适用于所有对象的辅助函数，例如 `equals`、`hashCode` 等。

## 类别声明

以下是 `com.google.common.base.Objects` 类的声明：

```java
@GwtCompatible
public final class Objects
   extends Object
```

## 类方法

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `static boolean equals(Object a, Object b)` 确定两个可能为 `null` 的对象是否相等。 |
| 2 | `static <T> T firstNonNull(T first, T second)` 已弃用。请改用 `MoreObjects.firstNonNull(T, T)`。此方法计划于 2016 年 6 月删除。 |
| 3 | `static int hashCode(Object... objects)` 为多个值生成哈希码。 |
| 4 | `static Objects.ToStringHelper toStringHelper(Class<?> clazz)` 已弃用。请改用 `MoreObjects.toStringHelper(Class)`。此方法计划于 2016 年 6 月删除。 |
| 5 | `static Objects.ToStringHelper toStringHelper(Object self)` 已弃用。请改用 `MoreObjects.toStringHelper(Object)`。此方法计划于 2016 年 6 月删除。 |
| 6 | `static Objects.ToStringHelper toStringHelper(String className)` 已弃用。请改用 `MoreObjects.toStringHelper(String)`。此方法计划于 2016 年 6 月删除。 |

## 继承的方法

该类继承了以下类的方法：
* `java.lang.Object`

## 对象类示例

使用您选择的任何编辑器（例如 `C:/> Guava`）创建以下 Java 程序。

### GuavaTester.java

```java
import com.google.common.base.Objects;

public class GuavaTester {
   public static void main(String args[]) {
      Student s1 = new Student("Mahesh", "Parashar", 1, "VI");	
      Student s2 = new Student("Suresh", null, 3, null);	

      System.out.println(s1.equals(s2));
      System.out.println(s1.hashCode());	
      System.out.println(
         Objects.toStringHelper(s1)
         .add("Name",s1.getFirstName()+" " + s1.getLastName())
         .add("Class", s1.getClassName())
         .add("Roll No", s1.getRollNo())
         .toString());
   }
}

class Student {
   private String firstName;
   private String lastName;
   private int rollNo;
   private String className;

   public Student(String firstName, String lastName, int rollNo, String className) {
      this.firstName = firstName;
      this.lastName = lastName;
      this.rollNo = rollNo;
      this.className = className;		
   }

   @Override
   public boolean equals(Object object) {
      if(!(object instanceof Student) || object == null) {
         return false;
      }
      Student student = (Student)object;
      // no need to handle null here		
      // Objects.equal("test", "test") == true
      // Objects.equal("test", null) == false
      // Objects.equal(null, "test") == false
      // Objects.equal(null, null) == true		
      return Objects.equal(firstName, student.firstName)  // first name can be null
         && Objects.equal(lastName, student.lastName)     // last name can be null
         && Objects.equal(rollNo, student.rollNo)	
         && Objects.equal(className, student.className);  // class name can be null
   }

   @Override
   public int hashCode() {
      //no need to compute hashCode by self
      return Objects.hashCode(className,rollNo);
   }

   public String getFirstName() {
      return firstName;
   }

   public void setFirstName(String firstName) {
      this.firstName = firstName;
   }

   public String getLastName() {
      return lastName;
   }

   public void setLastName(String lastName) {
      this.lastName = lastName;
   }

   public int getRollNo() {
      return rollNo;
   }

   public void setRollNo(int rollNo) {
      this.rollNo = rollNo;
   }

   public String getClassName() {
      return className;
   }

   public void setClassName(String className) {
      this.className = className;
   }
}
```

### 验证结果

使用 `javac` 编译器编译该类，如下所示：

```shell
C:\Guava>javac GuavaTester.java
```

现在运行 `GuavaTester` 查看结果。

```shell
C:\Guava>java GuavaTester
```

查看结果：

```text
false

Student{Name=Mahesh Parashar, Class=VI, Roll No=1}
```