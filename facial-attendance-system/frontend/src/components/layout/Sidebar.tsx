import React from 'react';
import { useRouter } from 'next/router';

const Sidebar = () => {
    const router = useRouter();

    const menuItems = [
        { name: 'Dashboard', path: '/dashboard' },
        { name: 'Attendance', path: '/dashboard/attendance' },
        { name: 'Profile', path: '/dashboard/profile' },
        { name: 'Leave', path: '/dashboard/leave' },
        { name: 'Admin', path: '/admin' },
    ];

    return (
        <div className="sidebar">
            <h2 className="sidebar-title">Menu</h2>
            <ul className="sidebar-menu">
                {menuItems.map((item) => (
                    <li key={item.name} className={router.pathname === item.path ? 'active' : ''}>
                        <a href={item.path}>{item.name}</a>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Sidebar;