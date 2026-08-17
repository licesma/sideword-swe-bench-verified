---
style: plain
---

## <module> {doc}

Use llvmlite to create executable functions from SymPy expressions

This module requires llvmlite (https://github.com/numba/llvmlite).


## LLVMJitPrinter {doc}
Convert expressions to LLVM IR

## LLVMJitPrinter.ext_fn {trail}
keep track of wrappers to external functions

## LLVMJitPrinter._print_Symbol#if:not val~1/assign:val {lead}
look up parameter with name s

## LLVMJitPrinter._print_Function {lead}
TODO - assumes all called functions take one double precision argument.
       Should have a list of math library functions to validate this.

## LLVMJitCallbackPrinter {lead}
Used when parameters are passed by array.  Often used in callbacks to
handle a variable number of parameters.

## exe_engines {lead}
ensure lifetime of the execution engine persists (else call to compiled
  function will seg fault)

## link_names {lead}
ensure names for generated functions are unique

## LLVMJitCode.param_dict {trail}
map symbol name to LLVM function argument

## LLVMJitCode._create_args {doc}
Create types for function arguments

## LLVMJitCode._create_function_base {doc}
Create function with name and type signature

## LLVMJitCode._create_param_dict {doc}
Mapping of symbolic values to function arguments

## LLVMJitCode._create_function {doc}
Create function body and return LLVM IR

## LLVMJitCode._wrap_return#param:self {post}
Return a single double if there is one return value,
 else return a tuple of doubles.

## LLVMJitCode._wrap_return#if:self.signature.ret_type == ctypes.c_double {lead}
Don't wrap return value in this case

## LLVMJitCode._wrap_return#assign:void_ptr {lead}
Use this instead of a real PyObject*

## LLVMJitCode._wrap_return#assign:wrap_type {lead}
Create a wrapped double: PyObject* PyFloat_FromDouble(double v)

## LLVMJitCode._wrap_return#if:len(vals) == 1/assign:final_val {post}
Create a tuple: PyObject* PyTuple_Pack(Py_ssize_t n, ...)

## LLVMJitCode._wrap_return#if:len(vals) == 1/else/assign:tuple_arg_types {lead}
This should be Py_ssize_t

## LLVMJitCode._convert_expr#try/if:len(expr) == 2 {lead}
Match CSE return data structure.

## LLVMJitCodeCallback._create_function {doc}
Create function body and return LLVM IR

## LLVMJitCodeCallback._create_function#if:self.signature.ret_arg/call:builder.ret/arg:ll.Constant(ll.IntType(32), 0)/arg:ll.IntType(32)/arg:32 {trail}
return success

## CodeSignature.input_arg {lead}
Input argument array element index

## CodeSignature.ret_arg {lead}
For the case output value is referenced through a parameter rather
than the return value

## _llvm_jit_code {doc}
Create a native code function from a SymPy expression

## llvm_callable#if:signature.ret_type == ctypes.py_object {lead}
PYFUNCTYPE holds the GIL which is needed to prevent a segfault when
calling PyFloat_FromDouble on Python 3.10. Probably it is better to use
ctypes.c_double when returning a float rather than using ctypes.py_object
and returning a PyFloat from inside the jitted function (i.e. let ctypes
handle the conversion from double to PyFloat).
