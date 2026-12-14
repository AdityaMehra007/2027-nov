Imports System

Module OmniverseLedger
    Function Main(ByVal args() As String) As Integer
        Dim settled As Long = If(args.Length > 0, Long.Parse(args(0)), 75000L)
        Dim newSettled As Long = If(args.Length > 1, Long.Parse(args(1)), 25000L)
        Dim pipeline As Long = If(args.Length > 2, Long.Parse(args(2)), 280000L)
        Dim payoutUsd As Long = If(args.Length > 3, Long.Parse(args(3)), 12000L)
        Dim thresholdUsd As Long = If(args.Length > 4, Long.Parse(args(4)), 2500L)
        Dim approved As Boolean = (args.Length > 5 AndAlso args(5) = "1")

        If settled < 0 OrElse newSettled < 0 OrElse pipeline < 0 OrElse payoutUsd < 0 OrElse thresholdUsd <= 0 Then
            Console.Error.WriteLine("Invalid negative financial argument")
            Return 1
        End If

        Dim totalSettled As Long = settled + newSettled
        Dim hitlRequired As Boolean = payoutUsd > thresholdUsd
        Dim transferAllowed As Boolean = (Not hitlRequired) OrElse approved
        Dim isolated As Boolean = (totalSettled <> (totalSettled + pipeline))
        Dim status As String = If(transferAllowed, "APPROVED_EXECUTION", "GATED_PENDING_APPROVAL")

        Console.WriteLine(String.Format(
            "{{""language"":""VB.NET"",""settled_cash_inr"":{0},""pipeline_value_inr"":{1},""hitl_required"":{2},""transfer_allowed"":{3},""settled_vs_pipeline_isolated"":{4},""status"":""{5}""}}",
            totalSettled,
            pipeline,
            If(hitlRequired, "true", "false"),
            If(transferAllowed, "true", "false"),
            If(isolated, "true", "false"),
            status
        ))
        Return 0
    End Function
End Module
