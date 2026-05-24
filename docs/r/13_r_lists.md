# R - 列表

* * *

列表是 R 对象，其中包含不同类型的元素，例如数字、字符串、向量和其中的另一个列表。列表还可以包含矩阵或函数作为其元素。列表是使用**list()**函数创建的。

## 创建列表

以下是创建包含字符串、数字、向量和逻辑值的列表的示例。

[*现场演示*](http://tpcg.io/Vfm45u) *```
# Create a list containing strings, numbers, vectors and a logical
# values.
list_data <- list("Red", "Green", c(21,32,11), TRUE, 51.23, 119.1)
print(list_data)

```

当我们执行上面的代码时，它会产生以下结果 -

```
[[1]]
[1] "Red"

[[2]]
[1] "Green"

[[3]]
[1] 21 32 11

[[4]]
[1] TRUE

[[5]]
[1] 51.23

[[6]]
[1] 119.1

```

## 命名列表元素

列表元素可以被赋予名称，并且可以使用这些名称来访问它们。

[*现场演示*](http://tpcg.io/PlyiUw) *```
# Create a list containing a vector, a matrix and a list.
list_data <- list(c("Jan","Feb","Mar"), matrix(c(3,9,5,1,-2,8), nrow = 2),
   list("green",12.3))

# Give names to the elements in the list.
names(list_data) <- c("1st Quarter", "A_Matrix", "A Inner list")

# Show the list.
print(list_data)

```

当我们执行上面的代码时，它会产生以下结果 -

```
$`1st_Quarter`
[1] "Jan" "Feb" "Mar"

$A_Matrix
     [,1] [,2] [,3]
[1,]    3    5   -2
[2,]    9    1    8

$A_Inner_list
$A_Inner_list[[1]]
[1] "green"

$A_Inner_list[[2]]
[1] 12.3

```

## 访问列表元素

可以通过列表中元素的索引来访问列表的元素。如果是命名列表，也可以使用名称进行访问。

我们继续使用上面示例中的列表 -

[*现场演示*](http://tpcg.io/2JMmWL) *```
# Create a list containing a vector, a matrix and a list.
list_data <- list(c("Jan","Feb","Mar"), matrix(c(3,9,5,1,-2,8), nrow = 2),
   list("green",12.3))

# Give names to the elements in the list.
names(list_data) <- c("1st Quarter", "A_Matrix", "A Inner list")

# Access the first element of the list.
print(list_data[1])

# Access the thrid element. As it is also a list, all its elements will be printed.
print(list_data[3])

# Access the list element using the name of the element.
print(list_data$A_Matrix)

```

当我们执行上面的代码时，它会产生以下结果 -

```
$`1st_Quarter`
[1] "Jan" "Feb" "Mar"

$A_Inner_list
$A_Inner_list[[1]]
[1] "green"

$A_Inner_list[[2]]
[1] 12.3

     [,1] [,2] [,3]
[1,]    3    5   -2
[2,]    9    1    8

```

## 操作列表元素

我们可以添加、删除和更新列表元素，如下所示。我们只能在列表末尾添加和删除元素。但我们可以更新任何元素。

[*现场演示*](http://tpcg.io/Weegyj) *```
# Create a list containing a vector, a matrix and a list.
list_data <- list(c("Jan","Feb","Mar"), matrix(c(3,9,5,1,-2,8), nrow = 2),
   list("green",12.3))

# Give names to the elements in the list.
names(list_data) <- c("1st Quarter", "A_Matrix", "A Inner list")

# Add element at the end of the list.
list_data[4] <- "New element"
print(list_data[4])

# Remove the last element.
list_data[4] <- NULL

# Print the 4th Element.
print(list_data[4])

# Update the 3rd Element.
list_data[3] <- "updated element"
print(list_data[3])

```

当我们执行上面的代码时，它会产生以下结果 -

```
[[1]]
[1] "New element"

$<NA>
NULL

$`A Inner list`
[1] "updated element"

```

## 合并列表

通过将所有列表放入一个 list() 函数中，可以将多个列表合并为一个列表。

[*现场演示*](http://tpcg.io/NMMVz7) *```
# Create two lists.
list1 <- list(1,2,3)
list2 <- list("Sun","Mon","Tue")

# Merge the two lists.
merged.list <- c(list1,list2)

# Print the merged list.
print(merged.list)

```

当我们执行上面的代码时，它会产生以下结果 -

```
[[1]]
[1] 1

[[2]]
[1] 2

[[3]]
[1] 3

[[4]]
[1] "Sun"

[[5]]
[1] "Mon"

[[6]]
[1] "Tue"

```

## 将列表转换为向量

列表可以转换为向量，以便向量的元素可用于进一步操作。向量上的所有算术运算都可以在列表转换为向量后应用。为了进行此转换，我们使用**unlist()**函数。它将列表作为输入并生成一个向量。

[*现场演示*](http://tpcg.io/e9OQU5) *```
# Create lists.
list1 <- list(1:5)
print(list1)

list2 <-list(10:14)
print(list2)

# Convert the lists to vectors.
v1 <- unlist(list1)
v2 <- unlist(list2)

print(v1)
print(v2)

# Now add the vectors
result <- v1+v2
print(result)

```

当我们执行上面的代码时，它会产生以下结果 -

```
[[1]]
[1] 1 2 3 4 5

[[1]]
[1] 10 11 12 13 14

[1] 1 2 3 4 5
[1] 10 11 12 13 14
[1] 11 13 15 17 19

```******