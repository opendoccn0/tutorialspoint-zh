# C++ 库 - `<异常>`

## 介绍

它是一个标准的异常类。标准库组件抛出的所有对象均派生自此类。因此，所有标准异常都可以通过引用捕获该类型来捕获。

## 宣言

以下是 `std::exception` 的声明。

```cpp
class exception;
```

## 例子

在下面的 `std::Exception` 示例中。

```cpp
#include <thread>
#include <vector>
#include <iostream>
#include <atomic>

std::atomic_flag lock = ATOMIC_FLAG_INIT;

void f(int n) {
   for (int cnt = 0; cnt < 100; ++cnt) {
      while (lock.test_and_set(std::memory_order_acquire))
         ;
      std::cout << "Output from thread " << n << '\n';
      lock.clear(std::memory_order_release);
   }
}

int main() {
   std::vector<std::thread> v;
   for (int n = 0; n < 10; ++n) {
      v.emplace_back(f, n);
   }
   for (auto& t : v) {
      t.join();
   }
}
```

### 派生类型

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [坏分配](/cpp_standard_library/cpp_exception_bad_alloc.htm) | 分配内存失败时抛出此异常 |
| 2 | [坏演员](/cpp_standard_library/cpp_exception_bad_cast.htm) | 动态转换失败时抛出此异常 |
| 3 | [坏异常](/cpp_standard_library/cpp_exception_bad_exception.htm) | 这是意外处理程序引发的异常 |
| 4 | [错误函数调用](/cpp_standard_library/cpp_exception_bad_function_call.htm) | 错误调用引发此异常 |
| 5 | [坏类型ID](/cpp_standard_library/cpp_exception_bad_typeid.htm) | 空指针的 `typeid` 引发此异常 |
| 6 | [坏_弱_指针](/cpp_standard_library/cpp_exception_bad_weak_ptr.htm) | 这是一个糟糕的弱指针 |
| 7 | [`ios_base::失败`](/cpp_standard_library/cpp_exception_ios_base.htm) | 它是流异常的基类 |
| 8 | [逻辑错误](/cpp_standard_library/cpp_exception_logic_error.htm) | 这是一个逻辑错误异常 |
| 9 | [运行时错误](/cpp_standard_library/cpp_exception_runtime_error.htm) | 这是一个运行时错误异常 |

### 派生类型（通过 `logic_error`）

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [域错误](/cpp_standard_library/cpp_exception_domain_error.htm) | 这是一个域错误异常 |
| 2 | [未来错误](/cpp_standard_library/cpp_exception_future_error.htm) | 这是未来的错误异常 |
| 3 | [无效的论点](/cpp_standard_library/cpp_exception_invalid_argument.htm) | 这是一个无效参数异常 |
| 4 | [长度错误](/cpp_standard_library/cpp_exception_length_error.htm) | 这是一个长度错误异常 |
| 5 | [超出范围](/cpp_standard_library/cpp_exception_out_of_range.htm) | 这是一个超出范围的异常 |

### 派生类型（通过 `runtime_error`）

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [溢出错误](/cpp_standard_library/cpp_exception_overflow_error.htm) | 这是一个溢出错误异常 |
| 2 | [范围错误](/cpp_standard_library/cpp_exception_range_error.htm) | 这是一个范围错误异常 |
| 3 | [系统错误](/cpp_standard_library/cpp_exception_system_error.htm) | 这是系统错误异常 |
| 4 | [下溢错误](/cpp_standard_library/cpp_exception_underflow_error.htm) | 这是一个下溢错误异常 |

### 派生类型（通过 `bad_alloc`）

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [坏数组新长度](/cpp_standard_library/cpp_exception_bad_array_new_length.htm) | 这是数组长度错误的例外情况 |

### 派生类型（通过 `system_error`，自 C++11 起）

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [`ios_base::失败`](/cpp_standard_library/cpp_exception_ios_base.htm) | 它是流异常的基类 |

### 会员功能

| 先生。 | 派生类型 | 定义 |
| --- | --- | --- |
| 1 | [（构造函数）](/cpp_standard_library/cpp_exception_constructor.htm) | 这是构造函数异常 |
| 2 | [运算符=](/cpp_standard_library/cpp_exception_operator.htm) | 这是一个复制异常 |
| 3 | [什么](/cpp_standard_library/cpp_exception_what.htm) | 用于获取标识异常的字符串 |
| 4 | [（析构函数）](/cpp_standard_library/cpp_exception_destructor.htm) | 这是一个破坏异常 |