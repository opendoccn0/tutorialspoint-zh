# ES6 - 函数

## 函数

函数是可读、可维护和可重用代码的构建块。函数是使用 `function` 关键字定义的。以下是定义标准函数的语法。

```javascript
function function_name() { 
   // function body 
} 
```

要强制执行该函数，必须调用该函数。这称为函数调用。以下是调用函数的语法。

```javascript
function_name()
```

### 示例：简单的函数定义

```javascript
//define a  function 
function test() { 
   console.log("function called") 
} 
//call the the function 
test()
```

该示例定义了一个函数 `test()`。一对分隔符 ( `{ }` ) 定义函数体。也称为**函数作用域**。必须调用函数来强制其执行。

成功执行上述代码后将显示以下输出。

```javascript
function called
```

## 功能分类

函数可以分为**返回函数**和**参数化**函数。

### 返回函数

函数还可以将值与控制一起返回给调用者。此类函数称为返回函数。

以下是返回函数的语法。

```javascript
function function_name() { 
   //statements 
   return value; 
}
```

- 返回函数必须以 `return` 语句结束。
- 一个函数最多可以返回一个值。换句话说，每个函数只能有一个 `return` 语句。
- `return` 语句应该是函数中的最后一条语句。

以下代码片段是返回函数的示例 -

```javascript
function retStr() { 
   return "hello world!!!" 
}  
var val = retStr() 
console.log(val) 
```

上面的示例定义了一个返回字符串“hello world!!!”的函数。给来电者。成功执行上述代码后将显示以下输出。

```javascript
hello world!!! 
```

### 参数化函数

参数是一种将值传递给函数的机制。参数构成函数签名的一部分。参数值在函数调用期间传递给函数。除非明确指定，否则传递给函数的值的数量必须与定义的参数的数量相匹配。

以下是定义参数化函数的语法。

```javascript
function func_name( param1,param2 ,…..paramN) {   
   ...... 
   ...... 
}
```

**示例 - 参数化函数**

该示例定义了一个函数 `add`，它接受两个参数 `n1` 和 `n2` 并打印它们的总和。参数值在调用函数时传递给函数。

```javascript
function add( n1,n2) { 
   var sum = n1 + n2 
   console.log("The sum of the values entered "+sum) 
} 
add(12,13) 
```

成功执行上述代码后将显示以下输出。

```javascript
The sum of the values entered 25
```

### 默认功能参数

在 ES6 中，如果没有值传递给函数或者函数未定义，则函数允许使用默认值初始化参数。下面的代码也说明了这一点。

```javascript
function add(a, b = 1) { 
   return a+b; 
} 
console.log(add(4))
```

上面的函数默认将 `b` 的值设置为 1。除非已显式传递值，否则该函数将始终认为参数 `b` 的值为 1。成功执行上述代码后将显示以下输出。

```javascript

```

如果函数显式传递值，则参数的默认值将被覆盖。

```javascript
function add(a, b = 1) { 
   return a + b; 
} 
console.log(add(4,2))
```

上面的代码将参数 `b` 的值显式设置为 2，从而覆盖其默认值。成功执行上述代码后将显示以下输出。

```javascript

```

为了更好地理解，让我们考虑下面的例子。

### 实施例1

以下示例显示了一个函数，该函数接受两个参数并返回它们的总和。第二个参数的默认值为 10。这意味着，如果没有值传递给第二个参数，则其值为 10。

```javascript
<script>
   function addTwoNumbers(first,second = 10){
      console.log('first parameter is :',first)
      console.log('second parameter is :',second)
      return first+second;
   }

   console.log("case 1 sum:",addTwoNumbers(20)) // no value
   console.log("case 2 sum:",addTwoNumbers(2,3))
   console.log("case 3 sum:",addTwoNumbers())
   console.log("case 4 sum",addTwoNumbers(1,null))//null passed
   console.log("case 5 sum",addTwoNumbers(3,undefined))
</script>
```

上述代码的输出如下 -

```javascript
first parameter is : 20
second parameter is : 10
case 1 sum: 30
first parameter is : 2
second parameter is : 3
case 2 sum: 5
first parameter is : undefined
second parameter is : 10
case 3 sum: NaN
first parameter is : 1
second parameter is : null
case 4 sum 1
first parameter is : 3
second parameter is : 10
case 5 sum 13
```

### 实施例2

```javascript
<script>
   let DEFAULT_VAL = 30
      function addTwoNumbers(first,second = DEFAULT_VAL){
         console.log('first parameter is :',first)
         console.log('second parameter is :',second)
         return first+second;
      }
      console.log("case 1 sum",addTwoNumbers(1))
      console.log("case 2 sum",addTwoNumbers(3,undefined))
</script>
```

上述代码的输出如下所示 -

```javascript
first parameter is : 1
second parameter is : 30
case 1 sum 31
first parameter is : 3
second parameter is : 30
case 2 sum 33
```

## 其余参数

剩余参数类似于 Java 中的变量参数。剩余参数不限制可以传递给函数的值的数量。但是，传递的值必须全部属于同一类型。换句话说，剩余参数充当相同类型的多个参数的占位符。

要声明剩余参数，参数名称应以三个句点为前缀，称为扩展运算符。下面的例子说明了同样的情况。

```javascript
function fun1(...params) { 
   console.log(params.length); 
}  
fun1();  
fun1(5); 
fun1(5, 6, 7); 
```

成功执行上述代码后将显示以下输出。

```javascript

```

**注意**- 剩余参数应该是函数参数列表中的最后一个。

## 匿名函数

未绑定到标识符（函数名）的函数称为匿名函数。这些函数在运行时动态声明。匿名函数可以接受输入并返回输出，就像标准函数一样。匿名函数在初始创建后通常无法访问。

可以为变量分配匿名函数。这样的表达式称为**函数表达式**。

以下是匿名函数的语法。

```javascript
var res = function( [arguments] ) { ... } 
```

**示例 - 匿名函数**

```javascript
var f = function(){ return "hello"} 
console.log(f()) 
```

成功执行上述代码后将显示以下输出。

```javascript
hello 
```

**示例 - 匿名参数化函数**

```javascript
var func = function(x,y){ return x*y }; 
function product() { 
   var result; 
   result = func(10,20); 
   console.log("The product : "+result) 
} 
product()
```

成功执行上述代码后将显示以下输出。

```javascript
The product : 200 
```

## 函数构造器

函数语句并不是定义新函数的唯一方法；您可以使用 `Function()` 构造函数和 `new` 运算符动态定义函数。

以下是使用 `Function()` 构造函数和 `new` 运算符创建函数的语法。

```javascript
var variablename = new Function(Arg1, Arg2..., "Function Body"); 
```

`Function()` 构造函数需要任意数量的字符串参数。最后一个参数是函数的主体——它可以包含任意 JavaScript 语句，彼此之间用分号分隔。

`Function()` 构造函数不会传递任何为其创建的函数指定名称的参数。

**示例 - 函数构造函数**

```javascript
var func = new Function("x", "y", "return x*y;"); 
function product() { 
   var result; 
   result = func(10,20); 
   console.log("The product : "+result)
} 
product()
```

在上面的示例中，`Function()` 构造函数用于定义匿名函数。该函数接受两个参数并返回它们的乘积。

成功执行上述代码后将显示以下输出。

```javascript
The product : 200
```

## 递归和 JavaScript 函数

递归是一种通过让函数重复调用自身直到得出结果来迭代操作的技术。当您需要在循环内使用不同参数重复调用同一函数时，最好应用递归。

**示例 - 递归**

```javascript
function factorial(num) { 
   if(num <= 0) { 
      return 1; 
   } else { 
      return (num * factorial(num-1)  ) 
   } 
} 
console.log(factorial(6)) 
```

在上面的例子中，函数调用自身。成功执行上述代码后将显示以下输出。

```javascript

```

**示例 - 匿名递归函数**

```javascript
(function() { 
   var msg = "Hello World" 
   console.log(msg)
})()
```

该函数使用一对括号 `()` 调用自身。成功执行上述代码后将显示以下输出。

```javascript
Hello World 
```

## 拉姆达函数

Lambda 指的是编程中的匿名函数。Lambda 函数是一种表示匿名函数的简洁机制。这些函数也称为**箭头函数**。

### Lambda 函数 - 剖析

Lambda 函数由 3 个部分组成 -

- **参数**- 函数可以选择具有参数。
- 粗箭头表示法**/lambda 表示法**(`=>`)：也称为“go to”运算符。
- **语句**- 代表函数的指令集。

**提示**- 按照惯例，鼓励使用单个字母参数来实现紧凑而精确的函数声明。

### 拉姆达表达式

它是一个指向单行代码的匿名函数表达式。以下是相同的语法。

```javascript
([param1, parma2,…param n] )=>statement;
```

**示例 - Lambda 表达式**

```javascript
var foo = (x)=>10+x 
console.log(foo(10)) 
```

该示例声明了一个 lambda 表达式函数。该函数返回 10 和传递的参数之和。

成功执行上述代码后将显示以下输出。

```javascript

```

### 拉姆达声明

它是指向代码块的匿名函数声明。当函数体跨越多行时使用此语法。以下是相同的语法。

```javascript
( [param1, parma2,…param n] )=> {       
   //code block 
}
```

**示例 - Lambda 语句**

```javascript
var msg = ()=> { 
   console.log("function invoked") 
} 
msg() 
```

返回函数的引用并将其存储在变量 `msg` 中。成功执行上述代码后将显示以下输出。

```javascript
function  invoked 
```

### 句法变化

单个参数的可选括号。

```javascript
var msg = x=> { 
   console.log(x) 
} 
msg(10)
```

单个语句的可选大括号。空括号表示没有参数。

```javascript
var disp = ()=>console.log("Hello World") 
disp();
```

## 函数表达式和函数声明

函数表达式和函数声明不是同义词。与函数表达式不同，函数声明由函数名称绑定。

两者之间的根本区别在于，函数声明在执行之前被解析。另一方面，只有当脚本引擎在执行过程中遇到函数表达式时才会对其进行解析。

当 JavaScript 解析器在主代码流中看到函数时，它会假定函数声明。当函数作为语句的一部分出现时，它就是函数表达式。

## 功能提升

与变量一样，函数也可以被提升。与变量不同，函数声明在提升时会提升函数定义，而不仅仅是提升函数名称。

以下代码片段说明了 JavaScript 中的函数提升。

```javascript
hoist_function();  
function hoist_function() { 
   console.log("foo"); 
} 
```

成功执行上述代码后将显示以下输出。

```javascript
foo 
```

但是，函数表达式无法提升。下面的代码片段说明了同样的情况。

```javascript
hoist_function(); // TypeError: hoist_function() is not a function  
var hoist_function() = function() { 
   console.log("bar"); 
};
```

## 立即调用函数表达式

立即调用函数表达式 (IIFE) 可用于避免块内的变量提升。它允许公众访问方法，同时保留函数内定义的变量的隐私。这种模式被称为自执行匿名函数。下面的两个例子更好地解释了这个概念。

### 示例 1：IIFE

```javascript
var main = function() { 
   var loop = function() { 
      for(var x = 0;x<5;x++) {
         console.log(x); 
      } 
   }(); 
   console.log("x can not be accessed outside the block scope x value is :"+x); 
} 
main();
```

### 示例 2：IIFE

```javascript
var main = function() { 
   (function() { 
      for(var x = 0;x<5;x++) { 
         console.log(x); 
      } 
   })(); 
   console.log("x can not be accessed outside the block scope x value is :"+x); 
} 
main();
```

这两个示例都将呈现以下输出。

```javascript

Uncaught ReferenceError: x is not define
```

# 生成器函数

当调用普通函数时，控制权取决于被调用的函数，直到它返回。通过 ES6 中的生成器，调用函数现在可以控制被调用函数的执行。生成器就像一个常规函数，除了 -

*   该函数可以随时将控制权交还给调用者。
*   当您调用生成器时，它不会立即运行。相反，您会返回一个迭代器。该函数在您调用迭代器的 `next` 方法时运行。

生成器通过在 `function` 关键字后添加星号来表示；否则，它们的语法与常规函数相同。

下面的例子说明了同样的情况。

```javascript
"use strict" 
function* rainbow() { 
   // the asterisk marks this as a generator 
   yield 'red'; 
   yield 'orange'; 
   yield 'yellow'; 
   yield 'green'; 
   yield 'blue'; 
   yield 'indigo'; 
   yield 'violet'; 
} 
for(let color of rainbow()) { 
   console.log(color); 
} 
```

生成器支持调用者和被调用函数之间的双向通信。这是通过使用 `yield` 关键字来完成的。

考虑以下示例 -

```javascript
function* ask() { 
   const name = yield "What is your name?"; 
   const sport = yield "What is your favorite sport?"; 
   return `${name}'s favorite sport is ${sport}`; 
}  
const it = ask(); 
console.log(it.next()); 
console.log(it.next('Ethan'));  
console.log(it.next('Cricket')); 
```

生成器函数的序列如下 -

*   发电机在暂停状态下启动；返回迭代器。
*   `it.next()` 产生“你叫什么名字”。发电机已暂停。这是通过 `yield` 关键字完成的。
*   调用 `it.next(“Ethan”)` 将值 Ethan 分配给变量名称并生成“What is your favorite sport?” 发电机再次暂停。
*   调用 `it.next(“Cricket”)` 将值 Cricket 赋给变量 `sport` 并执行后续的 `return` 语句。

因此，上述代码的输出将是 -

```javascript
{ 
   value: 'What is your name?', done: false 
} 
{ 
   value: 'What is your favorite sport?', done: false 
} 
{ 
   value: 'Ethan\'s favorite sport is Cricket', done: true 
}
```

**注意**- 生成器函数不能使用箭头函数表示。

# 箭头函数

ES 中引入的箭头函数有助于以简洁的方式在 JavaScript 中编写函数。现在让我们详细了解一下。

## ES5 和匿名函数

JavaScript 大量使用 `匿名函数`。匿名函数是没有附加名称的函数。`函数回调`期间使用匿名函数。以下示例说明了 ES5 中匿名函数的使用 -

```html
<script>
   setTimeout(function(){
      console.log('Learning at TutorialsPoint is fun!!')
   },1000)
</script>
```

上面的示例将匿名函数作为参数传递给预定义的 `setTimeout()` 函数。`setTimeout()`函数将在1秒后回调匿名函数。

1 秒后显示以下输出 -

```
Learning at TutorialsPoint is fun!!
```

## 箭头函数语法

ES6引入了箭头函数的概念来简化 `匿名函数` 的使用。箭头函数由 3 个部分组成，如下所示 -

*   **参数**- 箭头函数可以选择具有参数
*   **粗箭头符号 (=>)** - 也称为“转到”运算符
*   **语句**- 代表函数的指令集

**提示**- 按照惯例，鼓励使用单个字母参数来实现紧凑且精确的箭头函数声明。

### 句法

```javascript
//Arrow function that points to a single line of code
()=>some_expression
```

### 或者

```javascript
//Arrow function that points to a block of code
()=> { //some statements }
```

### 或者

```javascript
//Arrow function with parameters
(param1,param2)=>{//some statement}
```

### 示例：ES6 中的箭头函数

以下示例使用箭头函数定义了两个函数表达式 `add` 和 `isEven`

```html
<script>
   const add = (n1,n2) => n1+n2
   console.log(add(10,20))

   const isEven = (n1) => {
      if(n1%2 == 0)
         return true;
      else
         return false;
   }
   console.log(isEven(10))
</script>
```

上述代码的输出如下 -

```
true
```

## `Array.prototype.map()` 和箭头函数

在以下示例中，箭头函数作为参数传递给 `Array.prototype.map()` 函数。`map()` 函数对数组中的每个元素执行箭头函数。本例中的箭头函数显示数组中的每个元素及其索引。

```html
<script>
   const names = ['TutorialsPoint','Mohtashim','Bhargavi','Raja']
   names.map((element,index)=> {
      console.log('inside arrow function')
      console.log('index is '+index+' element value is :'+element)
   })
</script>
```

上述代码的输出如下 -

```
inside arrow function
index is 0 element value is :TutorialsPoint
inside arrow function
index is 1 element value is :Mohtashim
inside arrow function
index is 2 element value is :Bhargavi
inside arrow function
index is 3 element value is :Raja
```

### 示例：`window.setTimeout()` 和箭头函数

以下示例将箭头函数作为参数传递给预定义的 `setTimeout()` 函数。`setTimeout()`函数将在 1 秒后回调箭头函数。

```html
<script>
   setTimeout(()=>{
      console.log('Learning at TutorialsPoint is fun!!')
   },1000)
</script>
```

1 秒后显示以下输出 -

```
Learning at TutorialsPoint is fun!!
```

## 箭头函数和“this”

在箭头函数内部，如果我们使用 `this` 指针，它将指向封闭的词法范围。这意味着箭头函数在调用时不会创建新的 `this` 指针实例。箭头函数利用其封闭范围。为了理解这一点，让我们看一个例子。

```html
<script>
   //constructor function
   function Student(rollno,firstName,lastName) {
      this.rollno = rollno;
      this.firstName = firstName;
      this.lastName = lastName;
      this.fullNameUsingAnonymous = function(){
         setTimeout(function(){
            //creates a new instance of this ,hides outer scope of this
            console.log(this.firstName+ " "+this.lastName)
         },2000)
      }
      this.fullNameUsingArrow = function(){
         setTimeout(()=>{
            //uses this instance of outer scope
            console.log(this.firstName+ " "+this.lastName)
         },3000)
      }
   }
   const s1 = new Student(101,'Mohammad','Mohtashim')
   s1.fullNameUsingAnonymous();
   s1.fullNameUsingArrow();
</script>
```

当 `匿名函数` 与 `setTimeout()` 一起使用时，该函数将在 2000 毫秒后被调用。创建了一个新的 `this` 实例，它隐藏了 `Student` 函数的实例。因此， `this.firstName` 和 `this.lastName` 的值将是 `undefined`。该函数不使用词法范围或当前执行的上下文。这个问题可以通过使用箭头函数来解决。

上述代码的输出如下 -

```
undefined undefined
Mohammad Mohtashim
```