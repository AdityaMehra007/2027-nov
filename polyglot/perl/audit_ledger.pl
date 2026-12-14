#!/usr/bin/env perl
use strict;
use warnings;

my $settled       = defined $ARGV[0] ? 0 + $ARGV[0] : 75000;
my $new_settled   = defined $ARGV[1] ? 0 + $ARGV[1] : 25000;
my $pipeline      = defined $ARGV[2] ? 0 + $ARGV[2] : 280000;
my $payout_usd    = defined $ARGV[3] ? 0 + $ARGV[3] : 12000;
my $threshold_usd = defined $ARGV[4] ? 0 + $ARGV[4] : 2500;
my $approved      = (defined $ARGV[5] && $ARGV[5] eq '1') ? 1 : 0;

die "Negative financial value\n" if ($settled < 0 || $new_settled < 0 || $pipeline < 0 || $payout_usd < 0 || $threshold_usd <= 0);

my $total_settled    = $settled + $new_settled;
my $hitl_required    = ($payout_usd > $threshold_usd) ? 1 : 0;
my $transfer_allowed = (!$hitl_required || $approved) ? 1 : 0;
my $isolated         = ($total_settled != ($total_settled + $pipeline)) ? 1 : 0;
my $status           = $transfer_allowed ? "APPROVED_EXECUTION" : "GATED_PENDING_APPROVAL";

printf '{"language":"Perl","settled_cash_inr":%d,"pipeline_value_inr":%d,"hitl_required":%s,"transfer_allowed":%s,"settled_vs_pipeline_isolated":%s,"status":"%s"}'."\n",
    $total_settled,
    $pipeline,
    ($hitl_required ? "true" : "false"),
    ($transfer_allowed ? "true" : "false"),
    ($isolated ? "true" : "false"),
    $status;
