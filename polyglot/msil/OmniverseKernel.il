.assembly extern mscorlib {}
.assembly OmniverseKernel {}
.module OmniverseKernel.exe

.class public auto ansi beforefieldinit OmniverseKernel
       extends [mscorlib]System.Object
{
  .method public static void Main(string[] args) cil managed
  {
    .entrypoint
    .maxstack 8
    .locals init (
      [0] int64 settled,
      [1] int64 newSettled,
      [2] int64 pipeline,
      [3] int64 payoutUsd,
      [4] int64 thresholdUsd,
      [5] int32 approved,
      [6] int64 totalSettled,
      [7] bool hitlRequired,
      [8] bool transferAllowed,
      [9] object[] fmtArgs
    )

    ldc.i4 75000
    conv.i8
    stloc.0
    ldc.i4 25000
    conv.i8
    stloc.1
    ldc.i4 280000
    conv.i8
    stloc.2
    ldc.i4 12000
    conv.i8
    stloc.3
    ldc.i4 2500
    conv.i8
    stloc.s 4
    ldc.i4.0
    stloc.s 5

    ldarg.0
    brfalse.s USE_DEFAULTS
    ldarg.0
    ldlen
    conv.i4
    ldc.i4.6
    blt.s USE_DEFAULTS

    ldarg.0
    ldc.i4.0
    ldelem.ref
    call int64 [mscorlib]System.Int64::Parse(string)
    stloc.0

    ldarg.0
    ldc.i4.1
    ldelem.ref
    call int64 [mscorlib]System.Int64::Parse(string)
    stloc.1

    ldarg.0
    ldc.i4.2
    ldelem.ref
    call int64 [mscorlib]System.Int64::Parse(string)
    stloc.2

    ldarg.0
    ldc.i4.3
    ldelem.ref
    call int64 [mscorlib]System.Int64::Parse(string)
    stloc.3

    ldarg.0
    ldc.i4.4
    ldelem.ref
    call int64 [mscorlib]System.Int64::Parse(string)
    stloc.s 4

    ldarg.0
    ldc.i4.5
    ldelem.ref
    call int32 [mscorlib]System.Int32::Parse(string)
    stloc.s 5

  USE_DEFAULTS:
    ldloc.0
    ldloc.1
    add
    stloc.s 6

    ldloc.3
    ldloc.s 4
    cgt
    stloc.s 7

    ldloc.s 7
    ldc.i4.0
    ceq
    ldloc.s 5
    ldc.i4.0
    cgt.un
    or
    stloc.s 8

    ldc.i4.4
    newarr [mscorlib]System.Object
    stloc.s 9

    ldloc.s 9
    ldc.i4.0
    ldloc.s 6
    box [mscorlib]System.Int64
    stelem.ref

    ldloc.s 9
    ldc.i4.1
    ldloc.2
    box [mscorlib]System.Int64
    stelem.ref

    ldloc.s 9
    ldc.i4.2
    ldloc.s 7
    brtrue.s HITL_TRUE
    ldstr "false"
    br.s HITL_END
  HITL_TRUE:
    ldstr "true"
  HITL_END:
    stelem.ref

    ldloc.s 9
    ldc.i4.3
    ldloc.s 8
    brtrue.s ALLOW_TRUE
    ldstr "false"
    br.s ALLOW_END
  ALLOW_TRUE:
    ldstr "true"
  ALLOW_END:
    stelem.ref

    ldstr "{{\"language\":\"MSIL\",\"settled_cash_inr\":{0},\"pipeline_value_inr\":{1},\"hitl_required\":{2},\"transfer_allowed\":{3},\"settled_vs_pipeline_isolated\":true}}"
    ldloc.s 9
    call string [mscorlib]System.String::Format(string, object[])
    call void [mscorlib]System.Console::WriteLine(string)
    ret
  }
}
