# 帕斯卡 - 日期和时间

您编写的大多数软件都需要实现某种形式的日期函数来返回当前日期和时间。日期是日常生活的一部分，因此不假思索地使用它们变得很容易。Pascal 还提供了强大的日期算术工具，使操作日期变得容易。然而，对于不同的编译器，这些函数的实际名称和工作方式是不同的。

## 获取当前日期和时间

Pascal 的 `TimeToString` 函数以冒号 (`:`) 分隔的形式提供当前时间。以下示例显示如何获取当前时间 -

[*现场演示*](http://tpcg.io/d8Xg2R)

```pascal
program TimeDemo;
uses sysutils;

begin
   writeln ('Current time : ',TimeToStr(Time));
end.
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Current time : 18:33:08
```

`Date`函数以`TDateTime`格式返回当前日期。`TDateTime` 是一个双精度值，需要进行一些解码和格式化。以下程序演示了如何在程序中使用它来显示当前日期 -

```pascal
Program DateDemo;
uses sysutils;
var
   YY,MM,DD : Word;

begin
   writeln ('Date : ',Date);
   DeCodeDate (Date,YY,MM,DD);
   writeln (format ('Today is (DD/MM/YY): %d/%d/%d ',[dd,mm,yy]));
end.
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Date: 4.111300000000000E+004
Today is (DD/MM/YY):23/7/2012
```

`Now` 函数返回当前日期和时间 -

[*现场演示*](http://tpcg.io/1U06fe)

```pascal
Program DatenTimeDemo;
uses sysutils;
begin
   writeln ('Date and Time at the time of writing : ',DateTimeToStr(Now));
end.
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Date and Time at the time of writing : 23/7/2012 18:51:
```

Free Pascal 提供了一个名为`TTimeStamp`的简单时间戳结构，其格式如下 -

```pascal
type TTimeStamp = record
   Time: Integer;
   Date: Integer;
end;
```

## 各种日期和时间函数

Free Pascal 提供以下日期和时间函数 -

| 序号 | 函数名称和描述 |
| :--- | :--- |
| 1 | `function DateTimeToFileDate(DateTime: TDateTime):LongInt;` 将 `DateTime` 类型转换为文件日期。 |
| 2 | `function DateTimeToStr( DateTime: TDateTime):string;` 构造 `DateTime` 的字符串表示形式 |
| 3 | `function DateTimeToStr(DateTime: TDateTime; const FormatSettings: TFormatSettings):string;` 构造 `DateTime` 的字符串表示形式 |
| 4 | `procedure DateTimeToString(out Result: string;const FormatStr: string;const DateTime: TDateTime);` 构造 `DateTime` 的字符串表示形式 |
| 5 | `procedure DateTimeToString(out Result: string; const FormatStr: string; const DateTime: TDateTime; const FormatSettings: TFormatSettings);` 构造 `DateTime` 的字符串表示形式 |
| 6 | `procedure DateTimeToSystemTime(DateTime: TDateTime; out SystemTime: TSystemTime);` 将日期时间转换为系统时间 |
| 7 | `function DateTimeToTimeStamp( DateTime: TDateTime):TTimeStamp;` 将日期时间转换为时间戳 |
| 8 | `function DateToStr(Date: TDateTime):string;` 构造日期的字符串表示形式 |
| 9 | `function DateToStr(Date: TDateTime; const FormatSettings: TFormatSettings):string;` 构造日期的字符串表示形式 |
| 10 | `function Date:TDateTime;` 获取当前日期 |
| 11 | `function DayOfWeek(DateTime: TDateTime):Integer;` 获取星期几 |
| 12 | `procedure DecodeDate(Date: TDateTime; out Year: Word; out Month: Word; out Day: Word);` 将 `DateTime` 解码为年月日 |
| 13 | `procedure DecodeTime(Time: TDateTime; out Hour: Word; out Minute: Word; out Second: Word; out MilliSecond: Word);` 将 `DateTime` 解码为小时、分钟和秒 |
| 14 | `function EncodeDate(Year: Word; Month: Word; Day: Word):TDateTime;` 将年、日、月编码为 `DateTime` |
| 15 | `function EncodeTime(Hour: Word; Minute: Word; Second: Word; MilliSecond: Word):TDateTime;` 将小时、分钟和秒编码为 `DateTime` |
| 16 | `function FormatDateTime(const FormatStr: string; DateTime: TDateTime):string;` 返回日期时间的字符串表示形式 |
| 17 | `function FormatDateTime(const FormatStr: string; DateTime: TDateTime; const FormatSettings: TFormatSettings):string;` 返回日期时间的字符串表示形式 |
| 18 | `function IncMonth(const DateTime: TDateTime; NumberOfMonths: Integer = 1):TDateTime;` 月份加 1 |
| 19 | `function IsLeapYear(Year: Word):Boolean;` 判断年份是否为闰年 |
| 20 | `function MSecsToTimeStamp(MSecs: Comp):TTimeStamp;` 将毫秒数转换为时间戳 |
| 21 | `function Now:TDateTime;` 获取当前日期和时间 |
| 22 | `function StrToDateTime(const S:string):TDateTime;` 将字符串转换为日期时间 |
| 23 | `function StrToDateTime(const s: ShortString; const FormatSettings: TFormatSettings):TDateTime;` 将字符串转换为日期时间 |
| 24 | `function StrToDateTime(const s: AnsiString; const FormatSettings: TFormatSettings):TDateTime;` 将字符串转换为日期时间 |
| 25 | `function StrToDate(const S: ShortString):TDateTime;` 将字符串转换为日期 |
| 26 | `function StrToDate(const S: Ansistring):TDateTime;` 将字符串转换为日期 |
| 27 | `function StrToDate(const S: ShortString; Separator: Char):TDateTime;` 将字符串转换为日期 |
| 28 | `function StrToDate(const S: AnsiString; Separator: Char):TDateTime;` 将字符串转换为日期 |
| 29 | `function StrToDate(const S: ShortString; const useformat: string; Separator: Char):TDateTime;` 将字符串转换为日期 |
| 30 | `function StrToDate(const S: AnsiString; const useformat: string; Separator: Char):TDateTime;` 将字符串转换为日期 |
| 31 | `function StrToDate(const S: PChar; Len: Integer; const useformat: string; Separator: Char = #0):TDateTime;` 将字符串转换为日期 |
| 32 | `function StrToTime(const S: Shortstring):TDateTime;` 将字符串转换为时间 |
| 33 | `function StrToTime(const S: Ansistring):TDateTime;` 将字符串转换为时间 |
| 34 | `function StrToTime(const S: ShortString; Separator: Char):TDateTime;` 将字符串转换为时间 |
| 35 | `function StrToTime(const S: AnsiString; Separator: Char):TDateTime;` 将字符串转换为时间 |
| 36 | `function StrToTime(const S: string; FormatSettings: TFormatSettings):TDateTime;` 将字符串转换为时间 |
| 37 | `function StrToTime(const S: PChar; Len: Integer; Separator: Char = #0):TDateTime;` 将字符串转换为时间 |
| 38 | `function SystemTimeToDateTime(const SystemTime: TSystemTime):TDateTime;` 将系统时间转换为日期时间 |
| 39 | `function TimeStampToDateTime(const TimeStamp: TTimeStamp):TDateTime;` 将时间戳转换为日期时间 |
| 40 | `function TimeStampToMSecs(const TimeStamp: TTimeStamp):comp;` 将时间戳转换为毫秒数 |
| 41 | `function TimeToStr(Time: TDateTime):string;` 返回时间的字符串表示形式 |
| 42 | `function TimeToStr(Time: TDateTime; const FormatSettings: TFormatSettings):string;` 返回时间的字符串表示形式 |
| 43 | `function Time:TDateTime;` 获取当前时间 |

以下示例说明了上述一些功能的使用 -

[*现场演示*](http://tpcg.io/0LPZWD)

```pascal
Program DatenTimeDemo;
uses sysutils;
var
year, month, day, hr, min, sec, ms: Word;

begin
   writeln ('Date and Time at the time of writing : ',DateTimeToStr(Now));
   writeln('Today is ',LongDayNames[DayOfWeek(Date)]);
   writeln;
   writeln('Details of Date: ');

   DecodeDate(Date,year,month,day);
   writeln (Format ('Day: %d',[day]));
   writeln (Format ('Month: %d',[month]));
   writeln (Format ('Year: %d',[year]));
   writeln;
   writeln('Details of Time: ');

   DecodeTime(Time,hr, min, sec, ms);
   writeln (format('Hour: %d:',[hr]));
   writeln (format('Minutes: %d:',[min]));
   writeln (format('Seconds: %d:',[sec]));
   writeln (format('Milliseconds: %d:',[hr]));
end.
```

当上面的代码被编译并执行时，它产生了以下结果：

```
Date and Time at the time of writing : 7/24/2012 8:26:
Today is Tuesday
Details of Date:
Day:24
Month:7
Year: 2012
Details of Time:
Hour: 8
Minutes: 26
Seconds: 21
Milliseconds: 8
```