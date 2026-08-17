---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _query_cpu {doc}
Try to determine number of CPUs allotted in a docker container.

    This is based on discussion and copied from suggestions in
    https://bugs.python.org/issue36054.
    

## _query_cpu#if:Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").is_file()/with:open("/sys/fs/cgroup/cpu/cpu.cfs_quota_us", encoding="utf-8")/assign:cpu_quota {lead}
Not useful for AWS Batch based jobs as result is -1, but works on local linux systems

## _query_cpu#if:cpu_quota and cpu_quota != -1 and Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").is_file()/assign:avail_cpu {lead}
Divide quota by period and you should get num of allotted CPU to the container, rounded down if fractional.

## _query_cpu#if:cpu_quota and cpu_quota != -1 and Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").is_file()/elif:Path("/sys/fs/cgroup/cpu/cpu.shares").is_file()/assign:avail_cpu {lead}
For AWS, gives correct value * 1024.

## _cpu_count {doc}
Use sched_affinity if available for virtualized or containerized environments.

## Run {doc}
Helper class to use as main for pylint with 'run(*sys.argv[1:])'.

## Run.__init__#if:"--version" in args {lead}
Immediately exit if user asks for version

## Run.__init__#try {lead}
Pre-process certain options and remove them from args list

## Run.__init__#if:self._rcfile is None {lead}
Determine configuration file

## Run.__init__#call:linter.load_default_plugins {lead}
register standard checkers

## Run.__init__#call:linter.load_plugin_modules {lead}
load command line plugins

## Run.__init__#if:exit/if:linter.config.exit_zero/elif:linter.any_fail_on_issues()/call:sys.exit {lead}
We need to make sure we return a failing exit code in this case.
So we use self.linter.msg_status if that is non-zero, otherwise we just return 1.

## Run.__init__#if:exit/if:linter.config.exit_zero/elif:score_value is not None/if:score_value >= linter.config.fail_under/else/call:sys.exit {lead}
We need to make sure we return a failing exit code in this case.
So we use self.linter.msg_status if that is non-zero, otherwise we just return 1.
