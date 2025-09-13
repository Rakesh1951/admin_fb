import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface SubjectPerformanceChartProps {
  data: Array<{
    subject_name: string;
    attendance_percentage: number;
  }>;
}

const SubjectPerformanceChart: React.FC<SubjectPerformanceChartProps> = ({ data }) => {
  return (
    <div className="bg-white p-6 rounded-lg shadow-sm border">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Subject Performance (Attendance %)</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis 
            dataKey="subject_name" 
            angle={-45}
            textAnchor="end"
            height={80}
          />
          <YAxis domain={[0, 100]} />
          <Tooltip 
            formatter={(value: number) => [`${value}%`, 'Attendance']}
          />
          <Legend />
          <Bar 
            dataKey="attendance_percentage" 
            fill="#10B981"
            name="Attendance %"
            radius={[4, 4, 0, 0]}
          />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default SubjectPerformanceChart;
