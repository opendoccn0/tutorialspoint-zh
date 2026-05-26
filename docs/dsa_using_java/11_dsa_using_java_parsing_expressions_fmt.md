# 使用 Java 的 DSA - 解析表达式

像 `2*(3*4)` 这样的普通算术表达式对于人类来说更容易解析，但对于算法来说解析这样的表达式是相当困难的。为了缓解这一困难，可以通过使用两步方法的算法来解析算术表达式。

*   将提供的算术表达式转换为后缀表示法。
*   评估后缀表示法。

## 中缀表示法

正常算术表达式遵循中缀表示法，其中运算符位于操作数之间。例如 `A+B`，这里 `A` 是第一个操作数，`B` 是第二个操作数，`+` 是作用于两个操作数的运算符。

## 后缀表示法

后缀表示法与普通算术表达式或中缀表示法的不同之处在于运算符位于操作数之后。例如，考虑以下示例

| 先生编号 | 中缀表示法 | 后缀表示法 |
| :--- | :--- | :--- |
| 1 | `A+B` | `AB+` |
| 2 | `(A+B)*C` | `AB+C*` |
| 3 | `A*(B+C)` | `ABC+*` |
| 4 | `A/B+C/D` | `AB/CD/+` |
| 5 | `(A+B)*(C+D)` | `AB+CD+*` |
| 6 | `((A+B)*C)-D` | `AB+C*D-` |

## 中缀到后缀转换

在研究如何将中缀转换为后缀表示法之前，我们需要考虑以下中缀表达式求值的基础知识。

*   中缀表达式的计算从左到右开始。
*   请记住优先级，例如 `*` 的优先级高于 `+`。例如
    *   `2+3*4 = 2+12`。
    *   `2+3*4 = 14`。
*   使用括号覆盖优先级，例如
    *   `(2+3)*4 = 5*4`。
    *   `(2+3)*4=20`。

现在让我们手动将一个简单的中缀表达式 `A+B*C` 转换为后缀表达式。

| 步 | 字符读取 | 到目前为止已解析的中缀表达 | 后缀表达式发展至今 | 评论 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `A` | `A` | `A` |  |
| 2 | `+` | `A+` | `A` |  |
| 3 | `B` | `A+B` | `AB` |  |
| 4 | `*` | `A+B*` | `AB` | `+` 无法复制，因为 `*` 具有更高的优先级。 |
| 5 | `C` | `A+B*C` | `ABC` |  |
| 6 |  | `A+B*C` | `ABC*` | 复制 `*` 作为两个操作数 `B` 和 `C` |
| 7 |  | `A+B*C` | `ABC*+` | 复制 `+` 作为两个操作数 `BC` 和 `A` |

现在让我们使用堆栈将上面的中缀表达式 `A+B*C` 转换为后缀表达式。

| 步 | 字符读取 | 到目前为止已解析的中缀表达 | 后缀表达式发展至今 | 堆栈内容 | 评论 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `A` | `A` | `A` |  |  |
| 2 | `+` | `A+` | `A` | `+` | 将 `+` 运算符压入堆栈。 |
| 3 | `B` | `A+B` | `AB` | `+` |  |
| 4 | `*` | `A+B*` | `AB` | `+*` | 运算符 `*` 的优先级高于 `+`。将 `*` 运算符推入堆栈。否则会弹出`+`。 |
| 5 | `C` | `A+B*C` | `ABC` | `+*` |  |
| 6 |  | `A+B*C` | `ABC*` | `+` | 没有更多的操作数，弹出 `*` 运算符。 |
| 7 |  | `A+B*C` | `ABC*+` |  | 弹出 `+` 运算符。 |

现在让我们看另一个例子，通过使用堆栈将中缀表达式 `A*(B+C)` 转换为后缀表达式。

| 步 | 字符读取 | 到目前为止已解析的中缀表达 | 后缀表达式发展至今 | 堆栈内容 | 评论 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `A` | `A` | `A` |  |  |
| 2 | `*` | `A*` | `A` | `*` | 将 `*` 运算符推入堆栈。 |
| 3 | `(` | `A*(` | `A` | `*(` | 将 `(` 推入堆栈。 |
| 4 | `B` | `A*(B` | `AB` | `*(` |  |
| 5 | `+` | `A*(B+` | `AB` | `*(+` | 将 `+` 压入堆栈。 |
| 6 | `C` | `A*(B+C` | `ABC` | `*(+` |  |
| 7 | `)` | `A*(B+C)` | `ABC+` | `*(` | 弹出 `+` 运算符。 |
| 8 |  | `A*(B+C)` | `ABC+` | `*` | 弹出 `(` 运算符。 |
| 9 |  | `A*(B+C)` | `ABC+*` |  | 弹出其余的运算符。 |

## 演示程序

现在我们将演示如何使用堆栈将中缀表达式转换为后缀表达式，然后计算后缀表达式。

`Stack.java`

```java
package com.tutorialspoint.expression;

public class Stack {
   private int size;
   private int[] intArray;
   private int top;

   //Constructor
   public Stack(int size){
      this.size = size;
      intArray = new int[size];
      top = -1;
   }

   //push item on the top of the stack
   public void push(int data) {
      if(!isFull()){
         //increment top by 1 and insert data
         intArray[++top] = data;
      }else{
         System.out.println("Cannot add data. Stack is full.");
      }
   }

   //pop item from the top of the stack
   public int pop() {
      //retrieve data and decrement the top by 1
      return intArray[top--];
   }

   //view the data at top of the stack
   public int peek() {
      //retrieve data from the top
      return intArray[top];
   }

   //return true if stack is full
   public boolean isFull(){
      return (top == size-1);
   }

   //return true if stack is empty
   public boolean isEmpty(){
      return (top == -1);
   }
}
```

`InfixToPostfix.java`

```java
package com.tutorialspoint.expression;

public class InfixToPostfix {
   private Stack stack;
   private String input = "";
   private String output = "";

   public InfixToPostfix(String input){
      this.input = input;
      stack = new Stack(input.length());
   }

   public String translate(){
      for(int i=0;i<input.length();i++){
         char ch = input.charAt(i);
            switch(ch){
               case '+':
               case '-':
                  gotOperator(ch, 1);
                  break;
               case '*':
               case '/':
                  gotOperator(ch, 2);
                  break;
               case '(':
                  stack.push(ch);
                  break;
               case ')':
                  gotParenthesis(ch);
                  break;
               default:
                  output = output+ch;
                  break;
          }
      }

      while(!stack.isEmpty()){
         output = output + (char)stack.pop();
      }

      return output;
   }

   //got operator from input
   public void gotOperator(char operator, int precedence){
      while(!stack.isEmpty()){
         char prevOperator = (char)stack.pop();
         if(prevOperator == '('){
            stack.push(prevOperator);
            break;
         }else{
            int precedence1;
            if(prevOperator == '+' || prevOperator == '-'){
               precedence1 = 1;
            }else{
               precedence1 = 2;
            }

            if(precedence1 < precedence){
               stack.push(Character.getNumericValue(prevOperator));
               break;
            }else{
               output = output + prevOperator;
            }
         }
      }
      stack.push(operator);
   }

   //got operator from input
   public void gotParenthesis(char parenthesis){
      while(!stack.isEmpty()){
         char ch = (char)stack.pop();
         if(ch == '('){
            break;
         }else{
            output = output + ch;
         }
      }
   }
}
```

`PostFixParser.java`

```java
package com.tutorialspoint.expression;

public class PostFixParser {
   private Stack stack;
   private String input;

   public PostFixParser(String postfixExpression){
      input = postfixExpression;
      stack = new Stack(input.length());
   }

   public int evaluate(){
      char ch;
      int firstOperand;
      int secondOperand;
      int tempResult;

      for(int i=0;i<input.length();i++){
         ch = input.charAt(i);

         if(ch >= '0' && ch <= '9'){
            stack.push(Character.getNumericValue(ch));
         }else{
            firstOperand = stack.pop();
            secondOperand = stack.pop();
            switch(ch){
               case '+':
                  tempResult = firstOperand + secondOperand;
                  break;
               case '-':
                  tempResult = firstOperand - secondOperand;
                  break;
               case '*':
                  tempResult = firstOperand * secondOperand;
                  break;
               case '/':
                  tempResult = firstOperand / secondOperand;
                  break;
               default:
                  tempResult = 0;
            }
            stack.push(tempResult);
         }
      }
      return stack.pop();
   }
}
```

`PostFixDemo.java`

```java
package com.tutorialspoint.expression;

public class PostFixDemo {
   public static void main(String args[]){
      String input = "1*(2+3)";
      InfixToPostfix translator = new InfixToPostfix(input);
      String output = translator.translate();
      System.out.println("Infix expression is: " + input);
      System.out.println("Postfix expression is: " + output);

      PostFixParser parser = new PostFixParser(output);
      System.out.println("Result is: " + parser.evaluate());
   }
}
```

如果我们编译并运行上面的程序，那么它将产生以下结果 -

```
Infix expression is: 1*(2+3)
Postfix expression is: 123+*
Result is: 5
```