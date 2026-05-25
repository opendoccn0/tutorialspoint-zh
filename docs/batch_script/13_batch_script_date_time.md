# 批处理脚本 - 日期和时间

* * *

DOS 脚本中的日期和时间有以下两个基本命令用于检索系统的日期和时间。

## 日期

该命令获取系统日期。

### 句法

```
DATE

```

### 例子

```
@echo off 
echo %DATE%

```

### 输出

当前日期将显示在命令提示符中。例如，

```
Mon 12/28/2015

```

## 时间

该命令设置或显示时间。

### 句法

```
TIME

```

### 例子

```
@echo off 
echo %TIME%

```

### 输出

将显示当前系统时间。例如，

```
22:06:52.87

```

以下是一些可用于获取不同格式的日期和时间的实现。

## 格式为年-月-日的日期

### 例子

```
@echo off 
echo/Today is: %year%-%month%-%day% 
goto :EOF 
setlocal ENABLEEXTENSIONS 
set t = 2&if "%date%z" LSS "A" set t = 1 

for /f "skip=1 tokens = 2-4 delims = (-)" %%a in ('echo/^|date') do ( 
   for /f "tokens = %t%-4 delims=.-/ " %%d in ('date/t') do ( 
      set %%a=%%d&set %%b=%%e&set %%c=%%f)) 
endlocal&set %1=%yy%&set %2=%mm%&set %3=%dd%&goto :EOF

```

### 输出

上述命令产生以下输出。

```
Today is: 2015-12-30

```