---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _get_pdata_path#assign:underscored_name {lead}
We strip all characters that can't be used in a filename
Also strip '/' and '\\' because we want to create a single file, not sub-directories

## load_results#try/except:Exception/return {lead}
There's an issue with the cache but we just continue as if it isn't there
