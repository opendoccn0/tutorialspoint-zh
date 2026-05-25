# Makefile - 示例

* * *

这是编译 hello 程序的 Makefile 的示例。该程序由三个文件*main.cpp*、*Factorial.cpp*和*hello.cpp*组成。

```
# Define required macros here
SHELL = /bin/sh

OBJS =  main.o factorial.o hello.o
CFLAG = -Wall -g
CC = gcc
INCLUDE =
LIBS = -lm

hello:${OBJ}
   ${CC} ${CFLAGS} ${INCLUDES} -o $@ ${OBJS} ${LIBS}

clean:
   -rm -f *.o core *.core

.cpp.o:
   ${CC} ${CFLAGS} ${INCLUDES} -c $<

```

现在您可以使用**make构建您的程序****hello**。如果您发出命令**make clean**，那么它将删除当前目录中可用的所有目标文件和核心文件。