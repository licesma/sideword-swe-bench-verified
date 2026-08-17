---
style: plain
---

## <module> {doc}
 log machine-parseable test session result information in a plain
text file.


## pytest_configure#if:resultlog and not hasattr(config, "slaveinput") {lead}
prevent opening resultlog on slave nodes (xdist)

## pytest_configure#if:resultlog and not hasattr(config, "slaveinput")/assign:logfile/arg:resultlog {trail}
line buffered

## ResultLog.logfile {trail}
preferably line buffered
