import React from 'react';
import { UsersIcon, AcademicCapIcon, CheckBadgeIcon, ClipboardDocumentListIcon } from '@heroicons/react/24/outline';

interface DashboardCardsProps {
  stats: {
    total_students: number;
    total_teachers: number;
    today_attendance_percentage: number;
    pending_tasks: number;
  };
}

const DashboardCards: React.FC<DashboardCardsProps> = ({ stats }) => {
  const cards = [
    {
      title: 'Total Students',
      value: stats.total_students,
      icon: UsersIcon,
      color: 'bg-blue-500',
      bgColor: 'bg-blue-50',
      textColor: 'text-blue-700',
    },
    {
      title: 'Total Teachers',
      value: stats.total_teachers,
      icon: AcademicCapIcon,
      color: 'bg-emerald-500',
      bgColor: 'bg-emerald-50',
      textColor: 'text-emerald-700',
    },
    {
      title: "Today's Attendance",
      value: `${stats.today_attendance_percentage}%`,
      icon: CheckBadgeIcon,
      color: 'bg-purple-500',
      bgColor: 'bg-purple-50',
      textColor: 'text-purple-700',
    },
    {
      title: 'Pending Tasks',
      value: stats.pending_tasks,
      icon: ClipboardDocumentListIcon,
      color: 'bg-orange-500',
      bgColor: 'bg-orange-50',
      textColor: 'text-orange-700',
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {cards.map((card) => {
        const Icon = card.icon; // Fix: JSX components must start with capital letter
        return (
          <div key={card.title} className={`${card.bgColor} rounded-lg p-6 shadow-sm border`}>
            <div className="flex items-center">
              <div className={`${card.color} p-3 rounded-lg`}>
                <Icon className="h-6 w-6 text-white" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">{card.title}</p>
                <p className={`text-2xl font-semibold ${card.textColor}`}>{card.value}</p>
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
};

export default DashboardCards;
