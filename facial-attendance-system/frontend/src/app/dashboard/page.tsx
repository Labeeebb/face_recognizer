import React from 'react';
import AttendanceMarker from '../../components/attendance/AttendanceMarker';
import AttendanceHistory from '../../components/attendance/AttendanceHistory';
import Profile from '../../components/layout/Profile';
import LeaveApplication from '../../components/attendance/LeaveApplication';

const DashboardPage = () => {
    return (
        <div className="dashboard">
            <h1 className="text-2xl font-bold">Dashboard</h1>
            <AttendanceMarker />
            <AttendanceHistory />
            <Profile />
            <LeaveApplication />
        </div>
    );
};

export default DashboardPage;