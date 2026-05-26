# F# - 地图

在 F# 中，映射是一种特殊类型的集合，它将值与键关联起来。地图的创建方式与集的创建方式类似。

## 创建地图

地图是通过使用 `Map.empty` 创建空地图并使用 `Add` 函数添加项目来创建的。以下示例演示了这一点 -

### 例子

[*现场演示*](http://tpcg.io/ZODg9S)

```
(* Create an empty Map *)
let students =
   Map.empty. (* Creating an empty Map *)
      Add("Zara Ali", "1501").
      Add("Rishita Gupta", "1502").
      Add("Robin Sahoo", "1503").
      Add("Gillian Megan", "1504");;
printfn "Map - students: %A" students

(* Convert a list to Map *)
let capitals =
   [ "Argentina", "Buenos Aires";
      "France ", "Paris";
      "Chili", "Santiago";
      "Malaysia", " Kuala Lumpur";
      "Switzerland", "Bern" ]
   |> Map.ofList;;
printfn "Map capitals : %A" capitals
```

当您编译并执行该程序时，它会产生以下输出 -

```
Map - students: map
[("Gillian Megan", "1504"); ("Rishita Gupta", "1502"); ("Robin Sahoo", "1503
");
("Zara Ali", "1501")]
Map capitals : map
[("Argentina", "Buenos Aires"); ("Chili", "Santiago"); ("France ", "Paris");
("Malaysia", " Kuala Lumpur"); ("Switzerland", "Bern")]
```

您可以使用键访问地图中的各个元素。

### 例子

[*现场演示*](http://tpcg.io/homxvz)

```
(* Create an empty Map *)
let students =
   Map.empty. (* Creating an empty Map *)
      Add("Zara Ali", "1501").
      Add("Rishita Gupta", "1502").
      Add("Robin Sahoo", "1503").
      Add("Gillian Megan", "1504");;
printfn "Map - students: %A" students

(*Accessing an element using key *)
printfn "%A" students.["Zara Ali"]
```

当您编译并执行该程序时，它会产生以下输出 -

```
Map - students: map
[("Gillian Megan", "1504"); ("Rishita Gupta", "1502"); ("Robin Sahoo", "1503
");
("Zara Ali", "1501")]
"1501"
```

## 地图基本操作

### 添加模块名称

下表显示了地图上的基本操作 -

| 成员 | 描述 |
| --- | --- |
| `Add` | 返回一个新映射，并将绑定添加到给定映射。 |
| `ContainsKey` | 测试元素是否在地图的域中。 |
| `Count` | 地图中的绑定数量。 |
| `IsEmpty` | 如果映射中没有绑定，则返回 `true`。 |
| `Item` | 在地图中查找元素。如果映射中不存在绑定，则引发 `KeyNotFoundException`。 |
| `Remove` | 从映射域中删除一个元素。如果该元素不存在，则不会引发异常。 |
| `TryFind` | 在映射中查找一个元素，如果该元素位于映射的域中，则返回 `Some` 值，否则返回 `None`。 |

以下示例演示了上述一些功能的用法 -

### 例子

[*现场演示*](http://tpcg.io/xGwkoV)

```
(* Create an empty Map *)
let students =
   Map.empty. (* Creating an empty Map *)
      Add("Zara Ali", "1501").
      Add("Rishita Gupta", "1502").
      Add("Robin Sahoo", "1503").
      Add("Gillian Megan", "1504").
      Add("Shraddha Dubey", "1505").
      Add("Novonil Sarker", "1506").
      Add("Joan Paul", "1507");;
printfn "Map - students: %A" students
printfn "Map - number of students: %d" students.Count

(* finding the registration number of a student*)
let found = students.TryFind "Rishita Gupta"
match found with
| Some x -> printfn "Found %s." x
| None -> printfn "Did not find the specified value."
```

当您编译并执行该程序时，它会产生以下输出 -

```
Map - students: map
[("Gillian Megan", "1504"); ("Joan Paul", "1507"); ("Novonil Sarker", "1506"
);
("Rishita Gupta", "1502"); ("Robin Sahoo", "1503");
("Shraddha Dubey", "1505"); ("Zara Ali", "1501")]
Map - number of students: 7
Found 1502.
```