# PhantomJS - 系统模块属性

* * *

在本章中，我们将讨论 PhantomJS 的各种系统模块属性。

## 参数

PhantomJS 的系统模块具有不同的属性，这些属性有助于传递参数、了解正在执行的文件等。

args 属性基本上返回在命令行传递的参数。您还可以传递您想要读取的页面 URL。如果要存储屏幕截图 pdf 文件或上传文件，可以将详细信息传递到命令行，并可以使用**args**属性读取。

让我们找到长度以及获取传递到命令行的每个参数的方法。

### 句法

其语法如下 -

```
var system = require('system'); 
system.args;

```

### 例子

请查看以下示例以了解此属性的工作原理。

```
var system = require('system');
console.log(system.args.length);

if (system.args.length>0) {
   console.log(JSON.stringify(system.args));
}
phantom.exit();

```

上述程序生成以下**输出**。

**命令**- phantomsjs args.js **http://localhost/tasks/request.html**

```
2
["args.js","http://localhost/tasks/request.html"]

```

第一个值是文件名，下一个值是传递的 URL。您可以在命令行中传递更多参数并使用**system.args**获取相同的参数。

## 环境

env**属性**返回系统的详细信息。

### 句法

其语法如下 -

```
var system = require('system'); 
system.env;

```

### 例子

```
var system = require('system'); 
console.log(JSON.stringify(system.env)); 
phantom.exit();

```

上述程序生成以下输出。

```
{"=::":"::\\","=C:":"C:\\phantomjs\\bin","=ExitCode":"00000000","ALLUSERSPROFILE":
"C:\\ProgramData","APPDATA":"C:\\Users\\UserName\\AppData\\Roaming","COMPUTERNAME":
"X","ComSpec":"C:\\Windows\\system32\\cmd.exe","CommonProgramFiles":
"C:\\Program Files (x86)\\Common Files","CommonProgramFiles(x86)":
"C:\\Program Files (x86)\\Common Files","CommonProgramW6432":
"C:\\Program Files\\Common Files","FP_NO_HOST_CHECK":"NO","HOMEDRIVE":"C:",
"HOMEPATH":"\\Users\\UserName","LOCALAPPDATA":
"C:\\Users\\UserName\\AppData\\Local","LOGONSERVER":"\\\\MicrosoftAccount",
"NUMBER_OF_PROCESSORS":"2","OS":"Windows_NT","PATHEXT":".COM;.EXE;.BAT;.CMD;.VBS ;
.VBE;.JS;.JSE;.WSF;.WSH;.MSC","PROCESSOR_ARCHITECTURE":"x86","PROCESSOR_ARCHITEW64 32":
"AMD64","PROCESSOR_IDENTIFIER":"Intel64 Family 6 Model 58Stepping9,GenuineIntel",
"PROCESSOR_LEVEL":"6","PROCESSOR_REVISION":"3a09","PROMPT":
"$P$G","PSModulePath":"C:\\Windows\\system32\\WindowsPowerShell\\v1.0\\
Modules\\" ,"PUBLIC":"C:\\Users\\Public","Path":
"C:\\Program Files\\Dell\\DW WLAN Card;
c:\\Program Files (x86)\\Intel\\iCLS Client\\;c:\\Program Files\\Intel\\iCLSClient\\;
C:\\Windows\\system32;C:\\Windows;C:\\Windows\\System32\ \Wbem;
C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\;
C:\\Program Files\\Intel\\Intel(R) Management Engine Components\\DAL;
C:\\Program Files\\Intel\\Intel(R) Management Engine Components\\IPT;
C:\\Program Files (x86)\\Intel\\Intel(R) Management Engine Components\\DAL;
C:\\Program Files (x86)\\Intel\\Intel(R) 
ManagementEngineComponents\\IPT;c:\\ProgramFiles\\WIDCOMM\\BluetoothSoftware\\;
c:\\ProgramFiles\\WIDCOMM\\BluetoothSoftware\\syswow64;
C:\\ProgramFiles(x86)\\WindowsLive\\Shared;C:\\ProgramFiles\\nodejs\\;
C:\\ProgramFiles\\Git\\cmd;C:\\ProgramFiles\\ OpenVPN\\bin;
C:\\ProgramFiles(x86)\\Skype\\Phone\\;C:\\Users\\UserName\\AppData\\Roaming
\\npm","ProgramData":
"C:\\ProgramData","ProgramFiles":"C:\\ProgramFiles(x86)", 
"ProgramFiles(x86)":"C:\\ProgramFiles(x86)","ProgramW6432":
"C:\\ProgramFiles","SESSIONNAME":"Console","SystemDrive":
"C:","SystemRoot":"C:\\Windows","TEMP":"C:\\Users\ \Username~1\\AppData\\Local\\Temp",
"TMP":"C:\\Users\\Username~1\\AppData\\Local\\Temp",
"USERDOMAIN":"USER","USERDOMAIN_ROAMINGPROFILE":"USER","USERNAME":"X Y","USERPROFILE":
"C:\\Users\\X Y","windir":"C:\\Windows"}

```

## 操作系统

它返回所使用的操作系统的详细信息。它返回一个包含体系结构、操作系统名称和版本的对象。

### 句法

其语法如下 -

```
var system = require('system');
system.os;

```

### 例子

```
var system = require('system');
console.log(JSON.stringify(system.os));
phantom.exit();

```

上述程序生成以下输出。

```
{"architecture":"32bit","name":"windows","version":"8.1"}

```

## PID

该属性返回进程 ID。

### 句法

其语法如下 -

```
var system = require('system');
system.pid;

```

### 例子

**让我们看一下pid**属性的示例。

```
var system = require('system');
console.log(system.pid);
phantom.exit();

```

上述程序生成以下输出。

```
2160

```

## 平台

该属性返回我们正在使用的平台。

### 句法

其语法如下 -

```
var system = require('system');
system.platform;

```

### 例子

```
var system = require('system');
console.log(system.platform);
phantom.exit();

```

上述程序生成以下输出。

```
Phantomjs

```