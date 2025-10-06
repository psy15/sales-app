import React from "react";
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis } from "recharts";
import type { Metrics } from "../types";

export default function RadarChartView({ metrics }:{ metrics: Metrics }) {
  const data = [
    { subject: "Talk Balance (sales%)", A: metrics.sales_pct },
    { subject: "Questions (per turn)", A: (metrics.question_rate_sales ?? 0) * 100 },
    { subject: "Monologue (inv)", A: Math.max(0, 100 - Math.min(100, metrics.longest_monologue_sales)) }
  ];
  return (
    <div style={{width: 480, height: 320}}>
      <RadarChart cx={240} cy={160} outerRadius={120} width={480} height={320} data={data}>
        <PolarGrid />
        <PolarAngleAxis dataKey="subject" />
        <PolarRadiusAxis angle={30} domain={[0, 100]} />
        <Radar name="Metrics" dataKey="A" stroke="#8884d8" fill="#8884d8" fillOpacity={0.4} />
      </RadarChart>
    </div>
  );
}
