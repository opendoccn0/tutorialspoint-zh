# C++ 库 - <功能>

## 介绍

函数对象是专门设计用于与函数类似的语法的对象。`std::function` 的实例可以存储、复制和调用任何 `Callable` 目标——函数、lambda 表达式、绑定表达式或其他函数对象，以及指向成员函数的指针和指向数据成员的指针。

## 宣言

以下是 `std::function` 的声明。

```cpp
template<class >
class function; 
```

### C++11

```cpp
template< class R, class... Args >
class function<R(Args...)>
```

## 参数

*   `R` - 结果类型。
*   `argument_type` - `T` 如果 `sizeof...(Args)==1` 并且 `T` 是 `Args` 中的第一个也是唯一的类型。

## 例子

在下面的 `std::function` 示例中。

[*现场演示*](http://tpcg.io/v4RHap)

```cpp
#include <functional>
#include <iostream>

struct Foo {
   Foo(int num) : num_(num) {}
   void print_add(int i) const { std::cout << num_+i << '\n'; }
   int num_;
};

void print_num(int i) {
   std::cout << i << '\n';
}

struct PrintNum {
   void operator()(int i) const {
      std::cout << i << '\n';
   }
};

int main() {
   std::function<void(int)> f_display = print_num;
   f_display(-9);

   std::function<void()> f_display_42 = []() { print_num(42); };
   f_display_42();

   std::function<void()> f_display_31337 = std::bind(print_num, 31337);
   f_display_31337();

   std::function<void(const Foo&, int)> f_add_display = &Foo::print_add;
   const Foo foo(314159);
   f_add_display(foo, 1);

   std::function<int(Foo const&)> f_num = &Foo::num_;
   std::cout << "num_: " << f_num(foo) << '\n';

   using std::placeholders::_1;
   std::function<void(int)> f_add_display2= std::bind( &Foo::print_add, foo, _1 );
   f_add_display2(2);

   std::function<void(int)> f_add_display3= std::bind( &Foo::print_add, &foo, _1 );
   f_add_display3(3);

   std::function<void(int)> f_display_obj = PrintNum();
   f_display_obj(18);
}
```

示例输出应该是这样的 -

```
num_: 314159
```

### 会员功能

| 先生。 | 会员功能 | 定义 |
| :--- | :--- | :--- |
| 1 | [（构造函数）](/cpp_standard_library/cpp_functional_constructor.htm) | 它用于构造一个新的 `std::function` 实例 |
| 2 | [（析构函数）](/cpp_standard_library/cpp_functional_destructor.htm) | 它用于销毁 `std::function` 实例 |
| 3 | [运算符=](/cpp_standard_library/cpp_functional_operator.htm) | 它用于分配新目标 |
| 4 | [交换](/cpp_standard_library/cpp_functional_swap.htm) | 它用于交换内容 |
| 5 | [分配](/cpp_standard_library/cpp_functional_assign.htm) | 它用于分配新目标 |
| 6 | [布尔运算符](/cpp_standard_library/cpp_functional_operator_bool.htm) | 它用于检查是否包含有效目标 |
| 7 | [操作员（）](/cpp_standard_library/cpp_functional_operator_brackets.htm) | 它用于调用目标 |

### 非成员函数

| 先生。 | 非成员函数 | 定义 |
| :--- | :--- | :--- |
| 1 | [标准::交换](/cpp_standard_library/cpp_functional_swap_non_member.htm) | 它专门用于 `std::swap` 算法 |
| 2 | [运算符== 运算符!=](/cpp_standard_library/cpp_functional_operator_non_member.htm) | 它将 `std::function` 与 `nullptr` 进行比较 |

### 操作员类别

| 先生。 | 操作员类别 | 定义 |
| :--- | :--- | :--- |
| 1 | [位与](/cpp_standard_library/cpp_functional_bit_and.htm) | 它是一个按位与函数对象类 |
| 2 | [位或](/cpp_standard_library/cpp_functional_bit_or.htm) | 它是一个按位或函数对象类 |
| 3 | [位异或](/cpp_standard_library/cpp_functional_bit_xor.htm) | 它是按位异或函数对象类 |
| 3 | [划分](/cpp_standard_library/cpp_functional_divides.htm) | 它是一个除法函数对象类 |
| 4 | [等于](/cpp_standard_library/cpp_functional_equal_to.htm) | 它是一个用于相等比较的函数对象类 |
| 5 | [更大](/cpp_standard_library/cpp_functional_greater.htm) | 它是用于大于不等式比较的函数对象类 |
| 6 | [大于等于](/cpp_standard_library/cpp_functional_greater_equal.htm) | 它是一个用于大于或等于比较的函数对象类 |
| 7 | [较少的](/cpp_standard_library/cpp_functional_less.htm) | 它是一个用于小于不等式比较的函数对象类 |
| 8 | [小于等于](/cpp_standard_library/cpp_functional_less_equal.htm) | 它是一个用于小于或等于比较的函数对象类 |
| 9 | [逻辑与](/cpp_standard_library/cpp_functional_logical_and.htm) | 它是一个逻辑与函数对象类 |
| 10 | [逻辑非](/cpp_standard_library/cpp_functional_logical_not.htm) | 它是一个逻辑 NOT 函数对象类 |
| 11 | [逻辑或](/cpp_standard_library/cpp_functional_logical_or.htm) | 它是一个逻辑或函数对象类 |
| 12 | [减](/cpp_standard_library/cpp_functional_minuss.htm) | 它是一个减法函数对象类 |
| 13 | [模数](/cpp_standard_library/cpp_functional_modulus.htm) | 它是一个模函数对象类 |
| 14 | [乘以](/cpp_standard_library/cpp_functional_multiplies.htm) | 它是一个乘法函数对象类 |
| 15 | [否定](/cpp_standard_library/cpp_functional_negate.htm) | 它是一个负函数对象类 |
| 16 | [不等于](/cpp_standard_library/cpp_functional_not_equal_to.htm) | 它是一个用于非相等比较的函数对象类 |
| 17 号 | [加](/cpp_standard_library/cpp_functional_plus.htm) | 它是一个加法函数对象类 |