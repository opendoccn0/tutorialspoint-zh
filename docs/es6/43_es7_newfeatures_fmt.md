# ES7 - 新特性

本章提供有关 ES7 新特性的知识。

## 求幂运算符

ES7 引入了一种新的数学运算符，称为幂运算符。该运算符类似于使用 `Math.pow()` 方法。求幂运算符由双星号 `**` 表示。该运算符只能与数值一起使用。使用幂运算符的语法如下 -

### 句法

求幂运算符的语法如下 -

```
base_value ** exponent_value
```

### 例子

以下示例使用 `Math.pow()` 方法和指数运算符计算数字的指数。

```
<script>
   let base = 2
   let exponent = 3
   console.log('using Math.pow()',Math.pow(base,exponent))
   console.log('using exponentiation operator',base**exponent)
</script>
```

上述代码片段的输出如下所示 -

```
using Math.pow() 8
using exponentiation operator 8
```

## 数组包含

ES7 中引入的 `Array.includes()` 方法有助于检查数组中的元素是否可用。在 ES7 之前，`Array` 类的 `indexof()` 方法可用于验证数组中是否存在某个值。如果找到数据，`indexof()` 返回数组中第一次出现的元素的索引，如果数据不存在，则返回 `-1`。

`Array.includes()` 方法接受一个参数，检查作为参数传递的值是否存在于数组中。如果找到该值，则此方法返回 `true`；如果该值不存在，则返回 `false`。使用 `Array.includes()` 方法的语法如下 -

### 句法

```
Array.includes(value)
```

或者

```
Array.includes(value,start_index)
```

第二种语法检查指定索引中是否存在该值。

### 例子

以下示例声明一个数组标记并使用 `Array.includes()` 方法来验证数组中是否存在值。

```
<script>
   let marks = [50,60,70,80]
   //check if 50 is included in array
   if(marks.includes(50)){
      console.log('found element in array')
   }else{
      console.log('could not find element')
   }

   // check if 50 is found from index 1
   if(marks.includes(50,1)){ //search from index 1
      console.log('found element in array')
   }else{
      console.log('could not find element')
   }

   //check Not a Number(NaN) in an array
   console.log([NaN].includes(NaN))

   //create an object array
   let user1 = {name:'kannan'},
   user2 = {name:'varun'},
   user3={name:'prijin'}
   let users = [user1,user2]

   //check object is available in array
   console.log(users.includes(user1))
   console.log(users.includes(user3))
</script>
```

上述代码的输出如下 -

```
found element in array
could not find element
true
true
false
```