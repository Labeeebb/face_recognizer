import React, { useEffect, useState } from 'react';
import { User } from '../../types/user';
import { fetchUsers, deleteUser } from '../../lib/api';
import LoadingSpinner from '../common/LoadingSpinner';
import Notification from '../ui/Notification';

const UserManagement: React.FC = () => {
    const [users, setUsers] = useState<User[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);
    const [notification, setNotification] = useState<string | null>(null);

    useEffect(() => {
        const loadUsers = async () => {
            try {
                const fetchedUsers = await fetchUsers();
                setUsers(fetchedUsers);
            } catch (err) {
                setError('Failed to load users');
            } finally {
                setLoading(false);
            }
        };

        loadUsers();
    }, []);

    const handleDelete = async (userId: string) => {
        try {
            await deleteUser(userId);
            setUsers(users.filter(user => user.id !== userId));
            setNotification('User deleted successfully');
        } catch (err) {
            setError('Failed to delete user');
        }
    };

    if (loading) {
        return <LoadingSpinner />;
    }

    return (
        <div>
            <h1>User Management</h1>
            {error && <Notification message={error} type="error" />}
            {notification && <Notification message={notification} type="success" />}
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {users.map(user => (
                        <tr key={user.id}>
                            <td>{user.id}</td>
                            <td>{user.name}</td>
                            <td>{user.email}</td>
                            <td>
                                <button onClick={() => handleDelete(user.id)}>Delete</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default UserManagement;