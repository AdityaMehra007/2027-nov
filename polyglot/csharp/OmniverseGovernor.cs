using System;

namespace OmniversePolyglot
{
    public static class OmniverseGovernor
    {
        public static int Main(string[] args)
        {
            long settled = args.Length > 0 ? long.Parse(args[0]) : 75000L;
            long newSettled = args.Length > 1 ? long.Parse(args[1]) : 25000L;
            long pipeline = args.Length > 2 ? long.Parse(args[2]) : 280000L;
            long payoutUsd = args.Length > 3 ? long.Parse(args[3]) : 12000L;
            long thresholdUsd = args.Length > 4 ? long.Parse(args[4]) : 2500L;
            bool approved = args.Length > 5 && args[5] == "1";

            if (settled < 0 || newSettled < 0 || pipeline < 0 || payoutUsd < 0 || thresholdUsd <= 0)
            {
                Console.Error.WriteLine("Invalid negative financial argument");
                return 1;
            }

            long totalSettled = settled + newSettled;
            bool hitlRequired = payoutUsd > thresholdUsd;
            bool transferAllowed = (!hitlRequired) || approved;
            bool isolated = totalSettled != (totalSettled + pipeline);
            string status = transferAllowed ? "APPROVED_EXECUTION" : "GATED_PENDING_APPROVAL";

            Console.WriteLine(string.Format(
                "{{\"language\":\"C#\",\"settled_cash_inr\":{0},\"pipeline_value_inr\":{1},\"hitl_required\":{2},\"transfer_allowed\":{3},\"settled_vs_pipeline_isolated\":{4},\"status\":\"{5}\"}}",
                totalSettled,
                pipeline,
                hitlRequired ? "true" : "false",
                transferAllowed ? "true" : "false",
                isolated ? "true" : "false",
                status
            ));
            return 0;
        }
    }
}
