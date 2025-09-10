import { useRouter } from 'next/router';
import { useEffect, useState } from 'react';
import { getUserById, updateUser } from '../../../../lib/api';
import UserForm from '../../../../components/admin/UserForm';

const EditUserPage = () => {
    const router = useRouter();
    const { id } = router.query;
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        if (id) {
            const fetchUser = async () => {
                try {
                    const fetchedUser = await getUserById(id);
                    setUser(fetchedUser);
                } catch (err) {
                    setError('Failed to fetch user data');
                } finally {
                    setLoading(false);
                }
            };
            fetchUser();
        }
    }, [id]);

    const handleUpdate = async (updatedUser) => {
        try {
            await updateUser(id, updatedUser);
            router.push('/admin/users');
        } catch (err) {
            setError('Failed to update user');
        }
    };

    if (loading) return <div>Loading...</div>;
    if (error) return <div>{error}</div>;

    return (
        <div>
            <h1>Edit User</h1>
            {user && <UserForm user={user} onSubmit={handleUpdate} />}
        </div>
    );
};

export default EditUserPage;