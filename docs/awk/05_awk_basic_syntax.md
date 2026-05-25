# AWK - 基本语法

* * *

AWK 使用起来很简单。我们可以直接从命令行提供 AWK 命令，也可以以包含 AWK 命令的文本文件的形式提供 AWK 命令。

## AWK 命令行

我们可以在命令行的单引号内指定 AWK 命令，如下所示 -

```
awk [options] file ...

```

### 例子

考虑一个包含以下内容的文本文件**marks.txt -**

```
1) Amit     Physics    80
2) Rahul    Maths      90
3) Shyam    Biology    87
4) Kedar    English    85
5) Hari     History    89

```

让我们使用 AWK 显示文件的完整内容，如下所示 -

**例子**

```
[jerry]$ awk '{print}' marks.txt 

```

执行此代码时，您将得到以下结果 -

**输出**

```
1) Amit     Physics    80
2) Rahul    Maths      90
3) Shyam    Biology    87
4) Kedar    English    85
5) Hari     History    89

```

## AWK 程序文件

我们可以在脚本文件中提供 AWK 命令，如下所示 -

```
awk [options] -f file ....

```

首先，创建一个包含 AWK 命令的文本文件**command.awk**，如下所示 -

```
{print}

```

现在我们可以指示 AWK 从文本文件中读取命令并执行操作。在这里，我们获得了与上例所示相同的结果。

**例子**

```
[jerry]$ awk -f command.awk marks.txt

```

执行此代码时，您将得到以下结果 -

**输出**

```
1) Amit  Physics 80
2) Rahul Maths   90
3) Shyam Biology 87
4) Kedar English 85
5) Hari  History 89

```

## AWK 标准选项

AWK 支持以下可以从命令行提供的标准选项。

### -v 选项

该选项为变量赋值。它允许在程序执行之前进行赋值。以下示例描述了 -v 选项的用法。

**例子**

```
[jerry]$ awk -v name=Jerry 'BEGIN{printf "Name = %s\n", name}'

```

执行此代码时，您将得到以下结果 -

**输出**

```
Name = Jerry

```

### --dump-variables[=文件] 选项

它打印全局变量的排序列表及其最终值到文件。默认文件是**awkvars.out**。

**例子**

```
[jerry]$ awk --dump-variables ''
[jerry]$ cat awkvars.out 

```

执行上面的代码，你会得到以下结果 -

**输出**

```
ARGC: 1
ARGIND: 0
ARGV: array, 1 elements
BINMODE: 0
CONVFMT: "%.6g"
ERRNO: ""
FIELDWIDTHS: ""
FILENAME: ""
FNR: 0
FPAT: "[^[:space:]]+"
FS: " "
IGNORECASE: 0
LINT: 0
NF: 0
NR: 0
OFMT: "%.6g"
OFS: " "
ORS: "\n"
RLENGTH: 0
RS: "\n"
RSTART: 0
RT: ""
SUBSEP: "\034"
TEXTDOMAIN: "messages"

```

### --help 选项

此选项在标准输出上打印帮助消息。

**例子**

```
[jerry]$ awk --help

```

执行此代码时，您将得到以下结果 -

**输出**

```
Usage: awk [POSIX or GNU style options] -f progfile [--] file ...
Usage: awk [POSIX or GNU style options] [--] 'program' file ...
POSIX options : GNU long options: (standard)
   -f progfile                --file=progfile
   -F fs                      --field-separator=fs
   -v var=val                 --assign=var=val
Short options : GNU long options: (extensions)
   -b                         --characters-as-bytes
   -c                         --traditional
   -C                         --copyright
   -d[file]                   --dump-variables[=file]
   -e 'program-text'          --source='program-text'
   -E file                    --exec=file
   -g                         --gen-pot
   -h                         --help
   -L [fatal]                 --lint[=fatal]
   -n                         --non-decimal-data
   -N                         --use-lc-numeric
   -O                         --optimize
   -p[file]                   --profile[=file]
   -P                         --posix
   -r                         --re-interval
   -S                         --sandbox
   -t                         --lint-old
   -V                         --version

```

### --lint[=致命] 选项

此选项可以检查不可移植或可疑的结构。当提供参数**fatal**时，它将警告消息视为错误。以下示例演示了这一点 -

**例子**

```
[jerry]$ awk --lint '' /bin/ls

```

执行此代码时，您将得到以下结果 -

**输出**

```
awk: cmd. line:1: warning: empty program text on command line
awk: cmd. line:1: warning: source file does not end in newline
awk: warning: no program text at all!

```

### --posix 选项

此选项打开严格的 POSIX 兼容性，其中所有常见的和特定于 gawk 的扩展都被禁用。

### --profile[=文件] 选项

此选项会在文件中生成程序的精美打印版本。默认文件是**awkprof.out**。下面的简单例子说明了这一点 -

**例子**

```
[jerry]$ awk --profile 'BEGIN{printf"---|Header|--\n"} {print} 
END{printf"---|Footer|---\n"}' marks.txt > /dev/null 
[jerry]$ cat awkprof.out

```

执行此代码时，您将得到以下结果 -

**输出**

```
# gawk profile, created Sun Oct 26 19:50:48 2014

   # BEGIN block(s)

   BEGIN {
      printf "---|Header|--\n"
   }

   # Rule(s) {
      print $0
   }

   # END block(s)

   END {
      printf "---|Footer|---\n"
   }

```

### --traditional 选项

此选项禁用所有特定于 gawk 的扩展。

### --version 选项

该选项显示 AWK 程序的版本信息。

**例子**

```
[jerry]$ awk --version

```

执行此代码时，会产生以下结果 -

**输出**

```
GNU Awk 4.0.1
Copyright (C) 1989, 1991-2012 Free Software Foundation.

```