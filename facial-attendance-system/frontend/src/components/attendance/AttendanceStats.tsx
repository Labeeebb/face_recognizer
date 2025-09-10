import React from 'react';

const AttendanceStats = () => {
    // Sample data for attendance statistics
    const stats = {
        totalAttendance: 120,
        totalAbsences: 30,
        attendanceRate: 80, // in percentage
    };

    return (
        <div className="attendance-stats">
            <h2>Attendance Statistics</h2>
            <div className="stat-item">
                <span>Total Attendance:</span>
                <span>{stats.totalAttendance}</span>
            </div>
            <div className="stat-item">
                <span>Total Absences:</span>
                <span>{stats.totalAbsences}</span>
            </div>
            <div className="stat-item">
                <span>Attendance Rate:</span>
                <span>{stats.attendanceRate}%</span>
            </div>
        </div>
    );
};

export default AttendanceStats;