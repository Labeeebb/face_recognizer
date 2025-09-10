import { useContext } from 'react';
import { AuthContext } from '../../context/AuthContext';
import { useRouter } from 'next/router';

const ProtectedRoute = ({ children }) => {
    const { isAuthenticated, loading } = useContext(AuthContext);
    const router = useRouter();

    if (loading) {
        return <div>Loading...</div>; // Optionally, you can show a loading spinner here
    }

    if (!isAuthenticated) {
        router.push('/auth/login'); // Redirect to login if not authenticated
        return null; // Prevent rendering of children
    }

    return children; // Render children if authenticated
};

export default ProtectedRoute;