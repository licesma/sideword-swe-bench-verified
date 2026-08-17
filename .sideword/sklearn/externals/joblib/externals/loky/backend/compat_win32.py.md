---
style: plain
---

## <module>#if:sys.platform == "win32"/if:sys.version_info[:2] >= (3, 4)~1 {lead~1}
Avoid import error by code introspection tools such as test runners
trying to import this module while running on non-Windows systems.

## <module>#if:sys.platform == "win32"/if:sys.version_info[:2] >= (3, 4)~1 {lead~2}
Compat Popen

## <module>#if:sys.platform == "win32"/if:sys.version_info[:2] < (3, 3) {lead}
wait compat

## <module>#if:sys.platform == "win32"/if:sys.version_info[:2] >= (3, 4)~2 {lead}
Compat _winapi

## _winapi.CloseHandle#if:isinstance(h, numbers.Integral)/assign:h {lead}
Cast long to int for 64-bit Python 2.7 under Windows
