# Apache NiFi - 日志记录

Apache NiFi 使用 logback 库来处理其日志记录。NiFi的`conf`目录中有一个文件`logback.xml`，用于配置NiFi中的日志记录。日志生成在NiFi的`logs`文件夹中，日志文件如下所述。

### nifi-app.log

这是nifi的主要日志文件，它记录apache NiFi应用程序的所有活动，从NAR文件加载到NiFi组件遇到的运行时错误或公告。以下是`nifi-app.log`文件在`logback.xml`文件中的默认附加程序。

```xml
<appender name="APP_FILE"
class="ch.qos.logback.core.rolling.RollingFileAppender">
   <file>${org.apache.nifi.bootstrap.config.log.dir}/nifi-app.log</file>
   <rollingPolicy
      class="ch.qos.logback.core.rolling.SizeAndTimeBasedRollingPolicy">
      <fileNamePattern>
         ${org.apache.nifi.bootstrap.config.log.dir}/
	      nifi-app_%d{yyyy-MM-dd_HH}.%i.log
      </fileNamePattern>
      <maxFileSize>100MB</maxFileSize>
      <maxHistory>30</maxHistory>
   </rollingPolicy>
   <immediateFlush>true</immediateFlush>
   <encoder class="ch.qos.logback.classic.encoder.PatternLayoutEncoder">
      <pattern>%date %level [%thread] %logger{40} %msg%n</pattern>
   </encoder>
</appender>
```

Appender名称是`APP_FILE`，类是`RollingFileAppender`，这意味着logger正在使用回滚策略。默认情况下，最大文件大小为 100 MB，可以更改为所需的大小。`APP_FILE` 的最大保留量为 30 个日志文件，可以根据用户要求进行更改。

### nifi用户日志

该日志包含 Web 安全、Web API 配置、用户授权等用户事件。下面是 `logback.xml` 文件中 `nifi-user.log` 的附加程序。

```xml
<appender name="USER_FILE"
   class="ch.qos.logback.core.rolling.RollingFileAppender">
   <file>${org.apache.nifi.bootstrap.config.log.dir}/nifi-user.log</file>
   <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
      <fileNamePattern>
         ${org.apache.nifi.bootstrap.config.log.dir}/
	      nifi-user_%d.log
      </fileNamePattern>
      <maxHistory>30</maxHistory>
   </rollingPolicy>
   <encoder class="ch.qos.logback.classic.encoder.PatternLayoutEncoder">
      <pattern>%date %level [%thread] %logger{40} %msg%n</pattern>
   </encoder>
</appender>
```

附加程序名称是 `USER_FILE`。它遵循展期政策。`USER_FILE` 的最大保留期限为 30 个日志文件。以下是 `nifi-user.log` 中 `USER_FILE` 附加程序的默认记录器。

```xml
<logger name="org.apache.nifi.web.security" level="INFO" additivity="false">
   <appender-ref ref="USER_FILE"/>
</logger>
<logger name="org.apache.nifi.web.api.config" level="INFO" additivity="false">
   <appender-ref ref="USER_FILE"/>
</logger>
<logger name="org.apache.nifi.authorization" level="INFO" additivity="false">
   <appender-ref ref="USER_FILE"/>
</logger>
<logger name="org.apache.nifi.cluster.authorization" level="INFO" additivity="false">
   <appender-ref ref="USER_FILE"/>
</logger>
<logger name="org.apache.nifi.web.filter.RequestLogger" level="INFO" additivity="false">
   <appender-ref ref="USER_FILE"/>
</logger>
```

### nifi-bootstrap.log

该日志包含bootstrap日志、apache NiFi的标准输出（所有写在代码中的`system.out`主要用于调试）和标准错误（所有写在代码中的`system.err`）。下面是 `logback.xml` 中 `nifi-bootstrap.log` 的默认附加程序。

```xml
<appender name="BOOTSTRAP_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
   <file>${org.apache.nifi.bootstrap.config.log.dir}/nifi-bootstrap.log</file>
   <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
      <fileNamePattern>
         ${org.apache.nifi.bootstrap.config.log.dir}/nifi-bootstrap_%d.log
      </fileNamePattern>
      <maxHistory>5</maxHistory>
   </rollingPolicy>
   <encoder class="ch.qos.logback.classic.encoder.PatternLayoutEncoder">
      <pattern>%date %level [%thread] %logger{40} %msg%n</pattern>
   </encoder>
</appender>
```

`nifi-bootstrap.log` 文件的appender名称为`BOOTSTRAP_FILE`，也遵循回滚策略。`BOOTSTRAP_FILE` 附加程序的最大保留量是 5 个日志文件。以下是 `nifi-bootstrap.log` 文件的默认记录器。

```xml
<logger name="org.apache.nifi.bootstrap" level="INFO" additivity="false">
   <appender-ref ref="BOOTSTRAP_FILE" />
</logger>
<logger name="org.apache.nifi.bootstrap.Command" level="INFO" additivity="false">
   <appender-ref ref="CONSOLE" />
   <appender-ref ref="BOOTSTRAP_FILE" />
</logger>
<logger name="org.apache.nifi.StdOut" level="INFO" additivity="false">
   <appender-ref ref="BOOTSTRAP_FILE" />
</logger>
<logger name="org.apache.nifi.StdErr" level="ERROR" additivity="false">
   <appender-ref ref="BOOTSTRAP_FILE" />
</logger>
```