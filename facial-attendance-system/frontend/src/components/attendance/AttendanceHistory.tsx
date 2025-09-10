import React, { useEffect, useState } from 'react';
import { fetchAttendanceHistory } from '../../lib/api';
import { AttendanceRecord } from '../../types/attendance';

const AttendanceHistory: React.FC = () => {
    const [attendanceRecords, setAttendanceRecords] = useState<AttendanceRecord[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const loadAttendanceHistory = async () => {
            try {
                const records = await fetchAttendanceHistory();
                setAttendanceRecords(records);
            } catch (err) {
                setError('Failed to load attendance history.');
            } finally {
                setLoading(false);
            }
        };

        loadAttendanceHistory();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div>
            <h2>Attendance History</h2>
            <table>
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Status</th>
                        <th>Remarks</th>
                    </tr>
                </thead>
                <tbody>
                    {attendanceRecords.map((record) => (
                        <tr key={record.id}>
                            <td>{record.date}</td>
                            <td>{record.status}</td>
                            <td>{record.remarks}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default AttendanceHistory;