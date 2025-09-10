import React, { createContext, useContext, useState, useEffect } from 'react';

interface Notification {
    id: string;
    message: string;
    type: 'success' | 'error' | 'info';
}

interface NotificationContextType {
    notifications: Notification[];
    addNotification: (notification: Notification) => void;
    removeNotification: (id: string) => void;
}

const NotificationContext = createContext<NotificationContextType | undefined>(undefined);

export const NotificationProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
    const [notifications, setNotifications] = useState<Notification[]>([]);

    const addNotification = (notification: Notification) => {
        setNotifications((prev) => [...prev, notification]);
    };

    const removeNotification = (id: string) => {
        setNotifications((prev) => prev.filter(notification => notification.id !== id));
    };

    useEffect(() => {
        const timer = setTimeout(() => {
            setNotifications((prev) => prev.slice(1));
        }, 5000); // Automatically remove notifications after 5 seconds

        return () => clearTimeout(timer);
    }, [notifications]);

    return (
        <NotificationContext.Provider value={{ notifications, addNotification, removeNotification }}>
            {children}
        </NotificationContext.Provider>
    );
};

export const useNotification = () => {
    const context = useContext(NotificationContext);
    if (context === undefined) {
        throw new Error('useNotification must be used within a NotificationProvider');
    }
    return context;
};