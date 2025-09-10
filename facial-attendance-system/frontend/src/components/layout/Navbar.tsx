import React from 'react';
import Link from 'next/link';

const Navbar = () => {
    return (
        <nav className="bg-gray-800 p-4">
            <div className="container mx-auto flex justify-between items-center">
                <div className="text-white text-lg font-bold">
                    <Link href="/">Attendance System</Link>
                </div>
                <div className="space-x-4">
                    <Link href="/dashboard" className="text-gray-300 hover:text-white">Dashboard</Link>
                    <Link href="/admin" className="text-gray-300 hover:text-white">Admin</Link>
                    <Link href="/auth/login" className="text-gray-300 hover:text-white">Login</Link>
                    <Link href="/auth/register" className="text-gray-300 hover:text-white">Register</Link>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;