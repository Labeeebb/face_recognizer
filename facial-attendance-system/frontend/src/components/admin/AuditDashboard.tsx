import React, { useEffect, useState } from 'react';
import { fetchAuditLogs } from '../../lib/api';
import { AuditLog } from '../../types/audit';

const AuditDashboard: React.FC = () => {
    const [logs, setLogs] = useState<AuditLog[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const getAuditLogs = async () => {
            try {
                const data = await fetchAuditLogs();
                setLogs(data);
            } catch (err) {
                setError('Failed to fetch audit logs');
            } finally {
                setLoading(false);
            }
        };

        getAuditLogs();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div>
            <h1>Audit Dashboard</h1>
            <table>
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>User</th>
                        <th>Action</th>
                        <th>Details</th>
                    </tr>
                </thead>
                <tbody>
                    {logs.map((log) => (
                        <tr key={log.id}>
                            <td>{new Date(log.date).toLocaleString()}</td>
                            <td>{log.user}</td>
                            <td>{log.action}</td>
                            <td>{log.details}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default AuditDashboard;