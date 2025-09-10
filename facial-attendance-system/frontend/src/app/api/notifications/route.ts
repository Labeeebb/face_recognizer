import { NextApiRequest, NextApiResponse } from 'next';
import { getNotifications, createNotification } from '../../../lib/notifications';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
    if (req.method === 'GET') {
        try {
            const notifications = await getNotifications();
            res.status(200).json(notifications);
        } catch (error) {
            res.status(500).json({ message: 'Error fetching notifications' });
        }
    } else if (req.method === 'POST') {
        try {
            const notification = await createNotification(req.body);
            res.status(201).json(notification);
        } catch (error) {
            res.status(500).json({ message: 'Error creating notification' });
        }
    } else {
        res.setHeader('Allow', ['GET', 'POST']);
        res.status(405).end(`Method ${req.method} Not Allowed`);
    }
}