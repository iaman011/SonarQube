# -> go to :
 ```
    C:\Users\iaman\Downloads\sonarqube-25.7.0.110598\sonarqube-25.7.0.110598\bin\windows-x86-64
```

# -> then open command prompt here by typing cmd in the addrees bar

# -> type StartSonar in the cmd

# -> must check your java --version is 21 if not
# -> to set the java 21 
```
    set JAVA_HOME="C:\Program Files\Java\jdk-21"
set PATH=%JAVA_HOME%\bin;%PATH%
```

# -> Then, process is up

# -> open: 
```
    http://localhost:9000/projects/create
```

# to run the file on vs code open the existing file location and type cmd in address bar then type 
# -> sonar-scanner

# 19:42:34.401 INFO  EXECUTION SUCCESS

# check ->
``` 
   http://localhost:9000/dashboard?id=devops1&codeScope=overall
```



