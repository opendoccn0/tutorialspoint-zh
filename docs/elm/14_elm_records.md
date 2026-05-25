# 榆树 - 记录

* * *

Elm 中的记录数据结构可用于将数据表示为键值对。记录可用于组织相关数据，以便轻松访问和更新数据。Elm 记录类似于 JavaScript 中的对象。记录中的数据元素称为字段。

## 定义记录

使用以下语法定义记录 -

### 句法

```
record_name = {fieldname1 = value1, fieldname2 = value2....fieldnameN = valueN}

```

一条记录可以存储多种类型的数据。记录中的字段名称必须符合命名 Elm 标识符的一般规则。

### 访问记录值

使用以下语法访问记录中的各个字段。

### 句法

```
record_name.fieldname

```

或者

```
.fieldname record_name

```

### 插图

在 Elm REPL 中尝试以下操作 -

```
> company = {name="TutorialsPoint",rating=4.5}
{ name = "TutorialsPoint", rating = 4.5 } : { name : String, rating : Float }
> company.name
"TutorialsPoint" : String
> .rating company
4.5 : Float

```

## 将记录与列表一起使用

记录可以存储在列表中。记录的所有字段值应属于同一类型。

### 句法

```
list_name = [ {field_name1 = value1},{field_name1 = value2}]

```

或者

```
list_name = [record_name1, record_name2, record_name3....record_nameN]

```

### 插图

在 Elm REPL 中尝试以下操作 -

```
> [{name = "Mohtashim"},{name = "kannan"}]
[{ name = "Mohtashim" },{ name = "kannan" }] : List { name : String }
> record1 = {name = "FirstRecord"}
{ name = "FirstRecord" } : { name : String }
> record2 = {name = "SecondRecord"}
{ name = "SecondRecord" } : { name : String }
> recordList = [record1,record2]
[{ name = "FirstRecord" },{ name = "SecondRecord" }] : List { name : String }

```

## 更新记录

Elm 中的记录是不可变的。更新记录时，将返回具有更新值的新记录。更新记录时，该字段可以保存不同类型的值。

### 句法

```
{record_name | field_name1 = new_value1, field_name2 = new_value2,field_name3 = new_value3....field_nameN = new_valueN}

```

### 插图

在 Elm REPL 中尝试以下操作 -

```
> record1 = {name="FirstRecord"}
{ name = "FirstRecord" } : { name : String }
> record1_updated = {record1 | name = "FirstRecordUpdate"}
{ name = "FirstRecordUpdate" } : { name : String }
> record1
{ name = "FirstRecord" } : { name : String }
> record1 == record1_updated
False : Bool

```

### 插图

以下示例更新记录的多个字段。在 Elm REPL 中尝试以下操作 -

```
> record3 = {a = 1,b = 2,c = 3,d = 4,e = 5}
{ a = 1, b = 2, c = 3, d = 4, e = 5 }
: { a : number, b : number1, c : number2, d : number3, e : number4 }
> record4 = {record3 | d=400 ,e=500}
{ a = 1, b = 2, c = 3, d = 400, e = 500 }
: { a : number2, b : number3, c : number4, d : number, e : number1 }
>

```

## 类型别名

类型别名定义记录的模式。换句话说，类型别名定义了记录可以存储哪些字段以及这些字段可以存储的值的类型。因此，程序员在赋值时不会犯错过任何特定属性的错误。

### 句法

```
type alias alias_name = {field_name1:data_type,field_name2:data_type,....field_nameN:data_type}

```

### 插图

在 Elm REPL 中执行以下命令 -

```
> type alias Developer = { name:String,location:String,age:Int}
> dev1 = Developer "kannan" "Mumbai" 20
{ name = "kannan", location = "Mumbai", age = 20 } : Repl.Developer
> dev2 = Developer "mohtashim" "hyderabad" 20
{ name = "mohtashim", location = "hyderabad", age = 20 } : Repl.Developer
>

```

现在，如果您忘记输入位置和年龄，该语句将返回一个函数，该函数具有位置和年龄字段的输入参数。

```
> dev3 = Developer "Bhagavati"
<function> : String -> Int -> Repl.Developer
We can invoke the function as shown below and pass to it the values for location and age fields.
> dev3 "Pune" 25
{ name = "Bhagavati", location = "Pune", age = 25 } : Repl.Developer

```