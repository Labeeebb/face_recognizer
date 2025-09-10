import React from 'react';

interface NotificationProps {
    message: string;
    type: 'success' | 'error' | 'info' | 'warning';
    onClose: () => void;
}

const Notification: React.FC<NotificationProps> = ({ message, type, onClose }) => {
    const getNotificationClass = () => {
        switch (type) {
            case 'success':
                return 'bg-green-500 text-white';
            case 'error':
                return 'bg-red-500 text-white';
            case 'info':
                return 'bg-blue-500 text-white';
            case 'warning':
                return 'bg-yellow-500 text-black';
            default:
                return '';
        }
    };

    return (
        <div className={`p-4 rounded ${getNotificationClass()} flex justify-between items-center`}>
            <span>{message}</span>
            <button onClick={onClose} className="ml-4 text-lg font-bold">
                &times;
            </button>
        </div>
    );
};

export default Notification;