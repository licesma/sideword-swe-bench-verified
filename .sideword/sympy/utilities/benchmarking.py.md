---
style: plain
---

## <module> {doc}
benchmarking through py.test

## units {lead}
from IPython.Magic.magic_timeit

## Directory {lead}
like py.test Directory but scan for 'bench_<smth>.py'

## Module {lead}
like py.test Module but scane for 'bench_<smth>' and 'timeit_<smth>'

## Timer {lead}
Function level benchmarking driver

## Timer.timer {lead}
copy of timeit.Timer.__init__
similarity index 95%

## Timer.src {trail}
Save for traceback display

## Timer.__init__#call:exec_ {lead}
exec code in globals(), ns      -- original timeit code

## Timer.__init__#call:exec_/arg:code {trail}
-- we use caller-provided globals instead

## Function.execute#assign:src~1 {lead}
get func source without first 'def func(...):' line

## Function.execute#if:target.func_doc is not None {lead}
extract benchmark title

## Function.execute#assign:timer {lead}
XXX we ignore args

## Function.execute#if:self.name.startswith('timeit_')/assign:repeat {lead}
from IPython.Magic.magic_timeit

## Function.execute#if:self.name.startswith('timeit_')/for:i in range(1, 10)/if:t <= 0.02/assign:number {lead}
we are not close enough to that 0.2s

## Function.execute#if:self.name.startswith('timeit_')/for:i in range(1, 10)/if:t <= 0.02/else/assign:number~1 {lead}
since we are very close to be > 0.2s we'd better adjust number
so that timing time is not too high

## Function.execute#if:self.name.startswith('timeit_')/else {lead}
'bench_<smth>'

## BenchSession.print_bench_results#assign:results {lead}
benchname, time, benchtitle

## BenchSession.print_bench_results#for:item, outcome in self._memo/if:isinstance(item, Item)/if:best is None/assign:tstr {lead}
skipped or failed benchmarks

## BenchSession.print_bench_results#for:item, outcome in self._memo/if:isinstance(item, Item)/if:best is None/else/if:best > 0.0 {lead}
from IPython.Magic.magic_timeit

## BenchSession.print_bench_results#assign:wm {lead}
dot/unit align second column
FIXME simpler? this is crappy -- shame on me...

## BenchSession.print_bench_results#for:s in results~1/assign:un {lead}
unit n

## BenchSession.print_bench_results#for:s in results~2/assign:txt {lead}
let's put the number into the right place

## BenchSession.print_bench_results#for:i in range(2) {lead}
align all columns besides the last one

## BenchSession.print_bench_results#for:s in results~3 {lead}
show results

## main#import:py.__.test {lead}
hook our Directory/Module/Function as defaults

## main#assign:config {lead}
hook BenchSession as py.test session
