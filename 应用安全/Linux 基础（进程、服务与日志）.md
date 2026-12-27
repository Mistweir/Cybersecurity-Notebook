**Linux 基础（进程、服务与日志）**

·

`ps`    // 进程状态（process status）

    ps aux  //显示所有用户、所有终端、包括没有终端的进程
    输出重点看：
    `USER`  //进程属于谁
    `PID`  //进程编号
    `COMMAND`  //启动该进程的命令

`echo $$`    // 显示当前 shell 的进程号

`top`    // 动态显示进程列表，默认每隔几秒刷新一次(table of processes)

    `PID`  //进程编号
    `USER`  //属于谁
    `%CPU`  //CPU 占用
    `%MEM`  //内存占用
    `COMMAND`  //进程命令
    按`q`退出。不要按k，那是kill的入口。

```
kdamond.0 是内核线程，通常属于内核的数据访问监控机制
Xorg  是Kali的图形显示服务
```

`sleep 秒数`    // 暂停多少秒。回显中，前者是作业编号，后者是这个 sleep 的PID

`job`    // 列出当前终端的后台作业

`kill`    // 默认发送 SIGTERM(terminate signal,终止信号)，正常请求终止

    `kill %数字`  //结束编号为某个数字的作业，数字是作业编号
    （千万不要写成kill 数字,这是在针对系统进程）

`systemctl status systemd-journald --no-pager`    // 查看服务状态

    服务通常是由系统管理器`systetmd`管理的后台程序
    systemctl 即 system control
    systemd-journald 即 系统服务日志，通常一直在运行
    --no-pager 即 不分页显示，避免输出停在 pager 中
    ·
    输出里重点看：
    Loaded:是否已加载
    Active:是否 active(running)
    Main PID:主进程 PID

`journalctl`    // 查看 systemd 日志的命令

    journalctl -u systemd-journald -n 20 --no-pager
    -u(unit)  //指定服务单元
    -n(number of line) 数字  //只显示最后几行（这里的-n与grep -n的line number含义不同）



附：

为什么结果里有`grep ssh`这一行？

因为执行`ps aux | grep ssh`时，系统会创建两个进程，其中一个就是它本身。如果不想要它出现，可以用`ps aux | '[s]sh'`，`[s]sh`能匹配`ssh`，但命令行内不是`ssh`，于是不会匹配到自己。
