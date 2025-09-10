import React from 'react';
import AttendanceMarker from '../../../components/attendance/AttendanceMarker';
import GeolocationCheck from '../../../components/attendance/GeolocationCheck';

const AttendancePage = () => {
    return (
        <div className="attendance-page">
            <h1 className="text-2xl font-bold">Mark Attendance</h1>
            <GeolocationCheck />
            <AttendanceMarker />
        </div>
    );
};

export default AttendancePage;