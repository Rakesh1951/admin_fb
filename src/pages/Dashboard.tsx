import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import DashboardCards from '../components/Dashboard/DashboardCards';
import AttendanceChart from '../components/Dashboard/AttendanceChart';
import SubjectPerformanceChart from '../components/Dashboard/SubjectPerformanceChart';
import LoadingSpinner from '../components/Common/LoadingSpinner';

interface DashboardStats {
  total_students: number;
  total_teachers: number;
  total_departments: number;
  total_subjects: number;
  today_attendance_percentage: number;
  pending_tasks: number;
  upcoming_classes: number;
}

interface AttendanceTrend {
  date: string;
  percentage: number;
}

interface SubjectPerformance {
  subject_name: string;
  attendance_percentage: number;
}

const Dashboard: React.FC = () => {
  const { token } = useAuth();
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [attendanceTrend, setAttendanceTrend] = useState<AttendanceTrend[]>([]);
  const [subjectPerformance, setSubjectPerformance] = useState<SubjectPerformance[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const headers = {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        };

        // Fetch dashboard stats
        const statsResponse = await fetch('http://localhost:8000/api/dashboard/stats', { headers });
        if (statsResponse.ok) {
          const statsData = await statsResponse.json();
          setStats(statsData);
        }

        // Fetch attendance trend
        const trendResponse = await fetch('http://localhost:8000/api/reports/attendance-trend?days=7', { headers });
        if (trendResponse.ok) {
          const trendData = await trendResponse.json();
          setAttendanceTrend(trendData);
        }

        // Fetch subject performance
        const performanceResponse = await fetch('http://localhost:8000/api/reports/subject-performance', { headers });
        if (performanceResponse.ok) {
          const performanceData = await performanceResponse.json();
          setSubjectPerformance(performanceData.slice(0, 8)); // Limit to 8 subjects
        }
      } catch (error) {
        console.error('Error fetching dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, [token]);

  if (loading) {
    return <LoadingSpinner />;
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-gray-900">Dashboard Overview</h1>
        <p className="mt-1 text-sm text-gray-600">
          Welcome to your college administration dashboard
        </p>
      </div>

      {stats && <DashboardCards stats={stats} />}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {attendanceTrend.length > 0 && <AttendanceChart data={attendanceTrend} />}
        {subjectPerformance.length > 0 && <SubjectPerformanceChart data={subjectPerformance} />}
      </div>

      <div className="bg-white rounded-lg shadow-sm border p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Announcements</h3>
        <div className="space-y-3">
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm text-gray-900">New semester registration is now open</p>
              <p className="text-xs text-gray-500">2 hours ago</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-green-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm text-gray-900">Faculty meeting scheduled for tomorrow</p>
              <p className="text-xs text-gray-500">1 day ago</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-orange-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm text-gray-900">System maintenance scheduled for weekend</p>
              <p className="text-xs text-gray-500">3 days ago</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;