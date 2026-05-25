# MySQLi - 有用的函数

* * *

以下是所有重要 MySQLi 函数的列表。每个功能都已通过适当的示例进行了解释。

*   [mysqli::$affected_rows](/mysqli/mysqli_affected_rows.htm) - 它用于获取有关先前 MySQL 操作中受影响的行数的信息

*   [mysqli::autocommit](/mysqli/mysqli_autocommit.htm) - 用于打开或关闭自动提交数据库修改操作

*   [mysqli::begin_transaction](/mysqli/mysqli_begin_transaction.htm) - 它用于启动事务

*   [mysqli::change_user](/mysqli/mysqli_change_user.htm) - 用于更改指定数据库连接的用户

*   [mysqli::character_set_name](/mysqli/mysqli_character_set_name.htm) - 它返回数据库连接的默认字符集。

*   [mysqli::$client_info](/mysqli/mysqli_client_info.htm) - 用于获取 MySQL 客户端信息。

*   [mysqli::$client_version](/mysqli/mysqli_client_version.htm) - 它以字符串形式返回 MySQL 客户端版本。

*   [mysqli::close](/mysqli/mysqli_close.htm) - 它关闭以前打开的数据库连接。

*   [mysqli::commit](/mysqli/mysqli_commit.htm) - 它提交当前事务。

*   [mysqli::$connect_errno](/mysqli/mysqli_connect_errno.htm) - 它返回上次连接调用的错误代码。

*   [mysqli::connect_error](/mysqli/mysqli_connect_error.htm) - 它返回最后一个连接错误的字符串描述。

*   [mysqli::__construct](/mysqli/mysqli_construct.htm) - 它用于打开到 MySQL 服务器的新连接

*   [mysqli::debug](/mysqli/mysqli_debug.htm) - 它用于执行调试操作

*   [mysqli::dump_debug_info](/mysqli/mysqli_dump_debug_info.htm) - 用于将调试信息转储到日志中

*   [mysqli::$errno](/mysqli/mysqli_errno.htm) - 它返回最近函数调用的错误代码

*   [mysqli::$error_list](/mysqli/mysqli_error_list.htm) - 它返回最后执行的命令的错误列表

*   [mysqli::$error](/mysqli/mysqli_error.htm) - 它返回最后一个错误的字符串描述

*   [mysqli::$field_count](/mysqli/mysqli_field_count.htm) - 它返回最近查询的列数

*   [mysqli::get_charset](/mysqli/mysqli_error_get_charset.htm) - 它返回一个字符集对象

*   [mysqli::get_client_info](/mysqli/mysqli_get_client_info.htm) - 用于获取 MySQL 客户端信息

*   [mysqli::mysqli_get_client_stats](/mysqli/mysqli_get_client_stats.htm) - 它返回客户端每个进程的统计信息

*   [mysqli::mysqli_get_client_version](/mysqli/mysqli_get_client_version.htm) - 它以整数形式返回 MySQL 客户端版本

*   [mysqli::get_connection_stats](/mysqli/mysqli_get_connection_stats.htm) - 它返回有关客户端连接的统计信息

*   [mysqli::$host_info](/mysqli/mysqli_host_info.htm) - 它返回一个表示所使用的连接类型的字符串

*   [mysqli::$protocol_version](/mysqli/mysqli_protocol_version.htm) - 它返回所使用的 MySQL 协议的版本

*   [mysqli::$server_info](/mysqli/mysqli_server_info.htm) - 它返回 MySQL 服务器的版本

*   [mysqli::$server_version](/mysqli/mysqli_server_version.htm) - 它以整数形式返回 MySQL 服务器的版本

*   [mysqli::get_warnings](/mysqli/mysqli_get_warnings.htm) - 用于获取 SHOW WARNINGS 的结果

*   [mysqli::$info](/mysqli/mysqli_info.htm) - 它检索有关最近执行的查询的信息

*   [mysqli::$insert_id](/mysqli/mysqli_insert_id.htm) - 它返回最新查询中使用的自动生成的 ID

*   [mysqli::kill](/mysqli/mysqli_kill.htm) - 它要求服务器终止 MySQL 线程

*   [mysqli::more_results](/mysqli/mysqli_more_results.htm) - 用于检查多查询是否有更多查询结果

*   [mysqli::multi_query](/mysqli/mysqli_multi_query.htm) - 它对数据库执行查询

*   [mysqli::next_result](/mysqli/mysqli_next_result.htm) - 它从 multi_query 准备下一个结果

*   [mysqli::options](/mysqli/mysqli_options.htm) - 它用于设置选项

*   [mysqli::ping](/mysqli/mysqli_ping.htm) - 用于 ping 服务器

*   [mysqli::poll](/mysqli/mysqli_poll.htm) - 它用于轮询连接

*   [mysqli::prepare](/mysqli/mysqli_prepare.htm) - 它用于准备要执行的 SQL 语句。

*   [mysqli::query](/mysqli/mysqli_query.htm) - 用于对数据库执行查询。

*   [mysqli::real_connect](/mysqli/mysqli_real_connect.htm) - 它打开到 mysql 服务器的连接。

*   [mysqli::real_escape_string](/mysqli/mysqli_real_escape_string.htm) - 它转义字符串中的特殊字符以在 SQL 语句中使用

*   [mysqli::real_query](/mysqli/mysqli_real_query.htm) - 用于执行 SQL 查询。

*   [mysqli::real_async_query](/mysqli/mysqli_real_async_query.htm) - 用于从异步查询获取结果

*   [mysqli::refresh](/mysqli/mysqli_refresh.htm) - 它用于刷新 SQL 语句以供执行。

*   [mysqli::release_savepoint](/mysqli/mysqli_release_savepoint.htm) - 它从当前事务的保存点集中删除指定的保存点

*   [mysqli::rollback](/mysqli/mysqli_rollback.htm) - 回滚当前事务

*   [mysqli::rpl_query_type](/mysqli/mysqli_rpl_query_type.htm) - 它返回 RPL 查询类型

*   [mysqli::select_db](/mysqli/mysqli_select_db.htm) - 用于选择数据库查询的默认数据库

*   [mysqli::send_query](/mysqli/mysqli_send_query.htm) - 用于发送查询并返回

*   [mysqli::set_charset](/mysqli/mysqli_set_charset.htm) - 设置默认客户端字符集

*   [mysqli::set_local_infile_default](/mysqli/mysqli_set_local_infile_default.htm) - 用于取消设置用于加载本地 infile 命令的用户定义处理程序

*   [mysqli::set_local_infile_handler](/mysqli/mysqli_set_local_infile_handler.htm) - 用于设置 LOAD DATA LOCAL INFILE 命令的回调函数

*   [mysqli::$sqlstate](/mysqli/mysqli_sqlstate.htm) - 它返回先前 MySQL 操作的 SQLSTATE 错误。

*   [mysqli::ssl_set](/mysqli/mysqli_ssl_set.htm) - 用于使用 SSL 建立安全连接

*   [mysqli::stat](/mysqli/mysqli_stat.htm) - 用于设置 LOAD DATA LOCAL INFILE 命令的回调函数

*   [mysqli::stmt_init](/mysqli/mysqli_stmt_init.htm) - 用于初始化语句并返回一个与 mysqli_stmt_prepare 一起使用的对象。

*   [mysqli::mysqli::$thread_id](/mysqli/mysqli_thread_id.htm) - 它返回当前连接的线程 ID

*   [mysqli::thread_safe](/mysqli/mysqli_thread_safe.htm) - 它返回是否给出线程安全。

*   [mysqli::use_result](/mysqli/mysqli_use_result.htm) - 用于启动结果集检索

*   [mysqli::$warning_count](/mysqli/mysqli_warning_count.htm) - 它返回给定链接的最后一个查询的警告数量