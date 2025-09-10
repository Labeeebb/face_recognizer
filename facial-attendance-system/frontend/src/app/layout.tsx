import React from 'react';
import { AuthProvider } from '../context/AuthContext';
import { NotificationProvider } from '../context/NotificationContext';
import { ThemeProvider } from '../context/ThemeContext';
import Navbar from '../components/layout/Navbar';
import Sidebar from '../components/layout/Sidebar';
import Footer from '../components/layout/Footer';
import '../globals.css';

const Layout = ({ children }) => {
    return (
        <AuthProvider>
            <NotificationProvider>
                <ThemeProvider>
                    <div className="flex flex-col min-h-screen">
                        <Navbar />
                        <div className="flex flex-1">
                            <Sidebar />
                            <main className="flex-1 p-4">
                                {children}
                            </main>
                        </div>
                        <Footer />
                    </div>
                </ThemeProvider>
            </NotificationProvider>
        </AuthProvider>
    );
};

export default Layout;