# PL/SQL - DBMS 输出

* * *

在本章中，我们将讨论 PL/SQL 中的 DBMS 输出。DBMS_OUTPUT是一个内置包，使您能够显示输出、调试信息以及从 PL/SQL 块、子程序、包和触发器发送消息**。**我们已经在整个教程中使用了这个包。

让我们看一个小代码片段，它将显示数据库中的所有用户表。在您的数据库中尝试列出所有表名称 -

```
BEGIN 
   dbms_output.put_line  (user || ' Tables in the database:'); 
   FOR t IN (SELECT table_name FROM user_tables) 
   LOOP 
      dbms_output.put_line(t.table_name); 
   END LOOP; 
END; 
/ 

```

## DBMS_OUTPUT 子程序

DBMS_OUTPUT 包有以下子程序 -

| 序列号 | 子计划和目的 |
| 1 | **DBMS_OUTPUT.DISABLE;**禁用消息输出。 |
| 2 | **DBMS_OUTPUT.ENABLE(buffer_size IN INTEGER DEFAULT 20000);**启用消息输出。**buffer_size**的 NULL 值表示无限的缓冲区大小。 |  |
| 3 | **DBMS_OUTPUT.GET_LINE（行 OUT VARCHAR2，状态 OUT INTEGER）；**检索单行缓冲信息。 |
| 4 | **DBMS_OUTPUT.GET_LINES（行 OUT CHARARR，numlines IN OUT INTEGER）；**从缓冲区中检索行数组。 |
| 5 | **DBMS_OUTPUT.NEW_LINE;**放置行尾标记。 |
| 6 | **DBMS_OUTPUT.PUT(VARCHAR2 中的项目);**将部分行放入缓冲区中。 |
| 7 | **DBMS_OUTPUT.PUT_LINE(VARCHAR2 中的项目);**在缓冲区中放置一行。 |

### 例子

```
DECLARE 
   lines dbms_output.chararr; 
   num_lines number; 
BEGIN 
   -- enable the buffer with default size 20000 
   dbms_output.enable; 

   dbms_output.put_line('Hello Reader!'); 
   dbms_output.put_line('Hope you have enjoyed the tutorials!'); 
   dbms_output.put_line('Have a great time exploring pl/sql!'); 

   num_lines := 3; 

   dbms_output.get_lines(lines, num_lines); 

   FOR i IN 1..num_lines LOOP 
      dbms_output.put_line(lines(i)); 
   END LOOP; 
END; 
/  

```

当上面的代码在 SQL 提示符下执行时，会产生以下结果 -

```
Hello Reader! 
Hope you have enjoyed the tutorials! 
Have a great time exploring pl/sql!  

PL/SQL procedure successfully completed.

```