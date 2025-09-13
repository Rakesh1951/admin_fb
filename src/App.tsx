import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './contexts/AuthContext';
import Layout from './components/Layout/Layout';
import Dashboard from './pages/Dashboard';
import Students from './pages/Students';

function App() {
  return (
    <AuthProvider>
      <Router>
        <Layout>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/students" element={<Students />} />
            <Route path="/teachers" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Teachers Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/departments" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Departments Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/subjects" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Subjects Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/timetable" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Timetable Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/attendance" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Attendance Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/tasks" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Tasks Management</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/reports" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Reports & Analytics</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
            <Route path="/settings" element={<div className="text-center py-12"><h2 className="text-2xl font-semibold text-gray-900">Settings</h2><p className="text-gray-600 mt-2">Coming soon...</p></div>} />
          </Routes>
        </Layout>
      </Router>
    </AuthProvider>
  );
}

export default App;