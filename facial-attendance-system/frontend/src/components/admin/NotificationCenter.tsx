import React, { useEffect, useState } from 'react';
import { Notification } from '../ui/Notification';
import { useNotifications } from '../../hooks/useNotifications';

const NotificationCenter = () => {
    const { notifications, fetchNotifications } = useNotifications();
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadNotifications = async () => {
            await fetchNotifications();
            setLoading(false);
        };

        loadNotifications();
    }, [fetchNotifications]);

    if (loading) {
        return <div>Loading notifications...</div>;
    }

    return (
        <div className="notification-center">
            <h2>Notification Center</h2>
            {notifications.length === 0 ? (
                <p>No notifications available.</p>
            ) : (
                notifications.map((notification) => (
                    <Notification key={notification.id} notification={notification} />
                ))
            )}
        </div>
    );
};

export default NotificationCenter;