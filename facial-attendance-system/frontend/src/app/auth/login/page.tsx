import React, { useState } from 'react';
import LoginForm from '../../../components/auth/LoginForm';
import FacialCapture from '../../../components/auth/FacialCapture';

const LoginPage = () => {
    const [isCapturing, setIsCapturing] = useState(false);

    const handleCaptureStart = () => {
        setIsCapturing(true);
    };

    const handleCaptureEnd = () => {
        setIsCapturing(false);
    };

    return (
        <div className="flex flex-col items-center justify-center h-screen">
            <h1 className="text-2xl font-bold mb-4">Login</h1>
            {isCapturing ? (
                <FacialCapture onCaptureEnd={handleCaptureEnd} />
            ) : (
                <LoginForm onCaptureStart={handleCaptureStart} />
            )}
        </div>
    );
};

export default LoginPage;