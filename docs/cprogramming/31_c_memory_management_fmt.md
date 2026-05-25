# C-内存管理

本章介绍 C 语言中的动态内存管理。C 编程语言提供了多种内存分配和管理函数。这些函数可以在`<stdlib.h>`头文件中找到。

| 序号 | 功能说明 |
| :--- | :--- |
| 1 | `void *calloc(int num, int size);` 此函数分配一个由`num`个元素组成的数组，每个元素的大小（以字节为单位）将为`size`。 |
| 2 | `void free(void *address);` 该函数释放`address`指定的一块内存块。 |
| 3 | `void *malloc(size_t size);` 该函数分配一个`size`个字节的数组并保持它们未初始化。 |
| 4 | `void *realloc(void *address, int newsize);` 此函数重新分配内存，将其扩展到`newsize`。 |

## 动态分配内存

在编程时，如果您知道数组的大小，那么就很容易将其定义为数组。例如，要存储任何人的姓名，最多可以包含 100 个字符，因此您可以定义如下：

```c
char name[100];
```

但现在让我们考虑一种情况，您不知道需要存储的文本的长度，例如，您想存储有关某个主题的详细描述。这里我们需要定义一个指向字符的指针，而不定义需要多少内存，然后根据需要，我们可以分配内存，如下例所示：

[现场演示](http://tpcg.io/osfk0O)

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {
   char name[100];
   char *description;

   strcpy(name, "Zara Ali");

   /* allocate memory dynamically */
   description = malloc( 200 * sizeof(char) );

   if( description == NULL ) {
      fprintf(stderr, "Error - unable to allocate required memory\n");
   } else {
      strcpy( description, "Zara ali a DPS student in class 10th");
   }

   printf("Name = %s\n", name );
   printf("Description: %s\n", description );
}
```

当上面的代码被编译并执行时，它会产生以下结果。

```
Name = Zara Ali
Description: Zara ali a DPS student in class 10th
```

可以使用`calloc()`编写相同的程序；唯一的问题是您需要将`malloc`替换为`calloc`，如下所示：

```c
calloc(200, sizeof(char));
```

因此，您可以完全控制，并且可以在分配内存时传递任何大小值，这与数组不同，数组一旦定义了大小，就无法更改它。

## 调整大小和释放内存

当您的程序退出时，操作系统会自动释放您的程序分配的所有内存，但作为一个好习惯，当您不再需要内存时，您应该通过调用函数`free()`来释放该内存。

或者，您可以通过调用函数`realloc()`来增加或减少已分配内存块的大小。让我们再次检查上面的程序并使用`realloc()`和`free()`函数：

[现场演示](http://tpcg.io/mQPTlp)

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {
   char name[100];
   char *description;

   strcpy(name, "Zara Ali");

   /* allocate memory dynamically */
   description = malloc( 30 * sizeof(char) );

   if( description == NULL ) {
      fprintf(stderr, "Error - unable to allocate required memory\n");
   } else {
      strcpy( description, "Zara ali a DPS student.");
   }

   /* suppose you want to store bigger description */
   description = realloc( description, 100 * sizeof(char) );

   if( description == NULL ) {
      fprintf(stderr, "Error - unable to allocate required memory\n");
   } else {
      strcat( description, "She is in class 10th");
   }

   printf("Name = %s\n", name );
   printf("Description: %s\n", description );

   /* release memory using free() function */
   free(description);
}
```

当上面的代码被编译并执行时，它会产生以下结果。

```
Name = Zara Ali
Description: Zara ali a DPS student.She is in class 10th
```

您可以尝试上面的示例，而无需重新分配额外的内存，`strcat()`函数将由于描述中缺少可用内存而给出错误。