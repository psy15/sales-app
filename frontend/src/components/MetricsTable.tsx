import React from "react";
import type { Metrics } from "../types";

export default function MetricsTable({ metrics }: { metrics: Metrics }) {
  return (
    <table style={{width:"100%", borderCollapse:"collapse"}}>
      <tbody>
        <tr><td>Sales words</td><td>{metrics.sales_words}</td></tr>
        <tr><td>Prospect words</td><td>{metrics.prospect_words}</td></tr>
        <tr><td>Sales %</td><td>{metrics.sales_pct}%</td></tr>
        <tr><td>Longest sales monologue</td><td>{metrics.longest_monologue_sales} words</td></tr>
        <tr><td>Sales turns</td><td>{metrics.num_turns_sales}</td></tr>
        <tr><td>Prospect turns</td><td>{metrics.num_turns_prospect}</td></tr>
        <tr><td>Sales question rate</td><td>{(metrics.question_rate_sales ?? 0).toFixed(2)}</td></tr>
      </tbody>
    </table>
  );
}
