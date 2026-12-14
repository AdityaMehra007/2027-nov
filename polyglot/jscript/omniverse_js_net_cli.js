import System;

var argv: String[] = System.Environment.GetCommandLineArgs();
var settled: long = argv.Length > 1 ? Int64.Parse(argv[1]) : 75000;
var newSettled: long = argv.Length > 2 ? Int64.Parse(argv[2]) : 25000;
var pipeline: long = argv.Length > 3 ? Int64.Parse(argv[3]) : 280000;
var payoutUsd: long = argv.Length > 4 ? Int64.Parse(argv[4]) : 12000;
var thresholdUsd: long = argv.Length > 5 ? Int64.Parse(argv[5]) : 2500;
var approved: boolean = (argv.Length > 6 && argv[6] == "1");

if (settled < 0 || newSettled < 0 || pipeline < 0 || payoutUsd < 0 || thresholdUsd <= 0) {
    Console.Error.WriteLine("Invalid financial input");
    Environment.Exit(1);
}

var totalSettled: long = settled + newSettled;
var hitlRequired: boolean = payoutUsd > thresholdUsd;
var transferAllowed: boolean = (!hitlRequired) || approved;
var isolated: boolean = totalSettled != (totalSettled + pipeline);
var status: String = transferAllowed ? "APPROVED_EXECUTION" : "GATED_PENDING_APPROVAL";

Console.WriteLine(
    '{"language":"JScript.NET","settled_cash_inr":' + totalSettled +
    ',"pipeline_value_inr":' + pipeline +
    ',"hitl_required":' + (hitlRequired ? "true" : "false") +
    ',"transfer_allowed":' + (transferAllowed ? "true" : "false") +
    ',"settled_vs_pipeline_isolated":' + (isolated ? "true" : "false") +
    ',"status":"' + status + '"}'
);
